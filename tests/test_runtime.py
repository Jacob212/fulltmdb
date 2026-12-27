import asyncio
import logging
from contextlib import ExitStack
from email.utils import formatdate

import httpx
import pytest

from fulltmdb import (
    TMDB,
    AsyncTMDB,
    AuthenticationError,
    RateLimitError,
    RequestTimeout,
    ResponseError,
    TransportError,
)
from fulltmdb._runtime import retry_after


@pytest.fixture(params=["sync", "async"])
def clients(request):
    """Run identical multi-request scenarios on one event loop per async test."""
    with ExitStack() as stack:
        runner = (
            stack.enter_context(asyncio.Runner()) if request.param == "async" else None
        )

        def create(handler, token="app", **kwargs):
            transport = httpx.MockTransport(handler)
            if runner:
                async_client = AsyncTMDB(token, transport=transport, **kwargs)
                stack.callback(lambda: runner.run(async_client.aclose()))
                return async_client, runner.run
            client = stack.enter_context(TMDB(token, transport=transport, **kwargs))
            return client, lambda value: value

        yield create


def test_cache_ttl_isolation_and_eviction(clients, monkeypatch):
    seen = []
    now = 5
    monkeypatch.setattr("fulltmdb._cache.monotonic", lambda: now)

    def handler(req):
        seen.append(req)
        return httpx.Response(200, json={"data": [len(seen)]})

    c, run = clients(handler, cache=True, cache_ttl=10, cache_size=2)
    other, other_run = clients(handler, token="second", cache=True)

    def get(id=1, **options):
        return run(c.movies.details(id, **options))["data"]

    get().append(999)
    assert get() == [1]
    assert other_run(other.movies.details(1))["data"] == [2]
    assert get(disable_cache=True) == [3]
    assert get() == [1]
    assert get(language="fr") == [4]
    assert get() == [1]
    assert get(2) == [5]
    assert get(language="fr") == [6]
    now = 15
    assert get(2) == [7]
    c.clear_cache()
    assert get(2) == [8]


@pytest.mark.parametrize("directive", ["private", "no-store", "no-cache", "max-age=0"])
def test_response_cache_restrictions(clients, directive):
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(200, headers={"cache-control": directive}, json={})

    c, run = clients(handler, cache=True)
    for _ in range(2):
        run(c.search.movies("Alien"))
    assert len(seen) == 2


def test_session_override_and_private_bypass(clients, caplog):
    caplog.set_level(logging.INFO, logger="httpx")
    seen = []

    def handler(req):
        seen.append(req)
        assert req.headers["cache-control"] == "no-store"
        return httpx.Response(200, json={"success": True})

    c, run = clients(
        handler, session_id="secret-default", user_token="secret-user", cache=True
    )
    for session in (None, "secret-override"):
        run(
            c.accounts.mark_as_favorite(
                42, session, media_type="tv", media_id=5, favorite=True
            )
        )
        run(c.v4.lists.clear_list(4, confirm=True))
        run(c.movies.details(1, append_to_response="account_states"))
    assert len(seen) == 6
    assert [r.url.params["session_id"] for r in seen[::3]] == [
        "secret-default",
        "secret-override",
    ]
    assert "secret-" not in caplog.text
    with pytest.raises(AuthenticationError):
        run(
            c.accounts.mark_as_favorite(
                42, "", media_type="tv", media_id=5, favorite=True
            )
        )
    assert len(seen) == 6


@pytest.mark.parametrize(
    "action",
    [
        lambda c: c.accounts.mark_as_favorite(
            42, "private", media_type="tv", media_id=5, favorite=True
        ),
        lambda c: c.v4.lists.clear_list(4, confirm=True),
        lambda c: c.movies.details(1, append_to_response="account_states"),
    ],
)
def test_private_timeout_never_replayed(clients, action):
    seen = []

    def handler(req):
        seen.append(req)
        raise httpx.ReadTimeout("private")

    c, run = clients(handler, user_token="u", max_retries=5)
    with pytest.raises(RequestTimeout) as err:
        run(action(c))
    assert "private" not in str(err.value)
    assert len(seen) == 1


def test_safe_retries_then_cache(clients, monkeypatch):
    monkeypatch.setattr("fulltmdb._runtime.random.uniform", lambda a, b: 0)
    seen = []

    def handler(req):
        seen.append(req)
        assert req.extensions["timeout"]["read"] == 7
        if len(seen) == 1:
            raise httpx.ConnectError("offline")
        if len(seen) == 2:
            return httpx.Response(429, headers={"Retry-After": "0"})
        return httpx.Response(200, json={"results": []})

    c, run = clients(handler, cache=True, timeout=httpx.Timeout(7))
    for _ in range(2):
        assert run(c.search.movies("Alien")) == {"results": []}
    assert len(seen) == 3


@pytest.mark.parametrize(
    "status,error",
    [
        (401, AuthenticationError),
        (403, AuthenticationError),
        (429, RateLimitError),
        (404, ResponseError),
        (503, ResponseError),
    ],
)
def test_error_metadata_and_no_error_cache(clients, status, error):
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(
            status,
            json={"status_code": 99, "status_message": "private"},
            headers={"Retry-After": "120"},
        )

    c, run = clients(handler, cache=True)
    for _ in range(2):
        with pytest.raises(error) as exc:
            run(c.movies.details(550))
        assert exc.value.tmdb_code == 99
        assert exc.value.status_code == status
        assert exc.value.retry_after == 120
        assert "private" not in str(exc.value)
    assert len(seen) == 2


def test_retry_limit(clients, monkeypatch):
    seen = []
    monkeypatch.setattr("fulltmdb._runtime.random.uniform", lambda a, b: 0)

    def handler(req):
        seen.append(req)
        raise httpx.ConnectError("offline")

    c, run = clients(handler, max_retries=1)
    with pytest.raises(TransportError):
        run(c.movies.details(1))
    assert len(seen) == 2


def test_retry_date(monkeypatch):
    monkeypatch.setattr("fulltmdb._runtime.time.time", lambda: 100)
    assert (
        retry_after(httpx.Response(429, headers={"Retry-After": formatdate(115)})) == 15
    )
    assert retry_after(httpx.Response(429, headers={"Retry-After": "bad"})) is None


def test_missing_credentials(clients):
    c, run = clients(lambda req: pytest.fail("unexpected HTTP"))
    with pytest.raises(AuthenticationError):
        run(
            c.accounts.mark_as_favorite(
                1, media_type="movie", media_id=2, favorite=True
            )
        )
    with pytest.raises(AuthenticationError):
        clients(None, token="bad\nheader")


def test_default_cache_off_and_empty_success(clients):
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(
            204 if len(seen) == 1 else 200, json={} if len(seen) > 1 else None
        )

    client, run = clients(handler)
    for _ in range(3):
        assert run(client.movies.details(1)) == {}
    assert len(seen) == 3


def test_disabled_retries(clients):
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(503)

    client, run = clients(handler, max_retries=0)
    with pytest.raises(ResponseError):
        run(client.movies.details(1))
    assert len(seen) == 1
