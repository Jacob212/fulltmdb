import asyncio
import json

import httpx
import pytest

from fulltmdb import TMDB, AsyncTMDB, TMDBError


@pytest.fixture(params=["sync", "async"])
def call(request):
    def invoke(action, handler, **options):
        transport = httpx.MockTransport(handler)
        if request.param == "sync":
            with TMDB("app", transport=transport, **options) as client:
                return action(client)

        async def run():
            async with AsyncTMDB("app", transport=transport, **options) as client:
                return await action(client)

        return asyncio.run(run())

    return invoke


@pytest.mark.parametrize(
    "action, verb, path, query, body, token",
    [
        (
            lambda c: c.movies.details(550, language="de-DE"),
            "GET",
            "/3/movie/550",
            {"language": "de-DE"},
            None,
            "app",
        ),
        (
            lambda c: c.search.movies("A & B", include_adult=False, page=2),
            "GET",
            "/3/search/movie",
            {"query": "A & B", "include_adult": "false", "page": "2"},
            None,
            "app",
        ),
        (
            lambda c: c.accounts.mark_as_favorite(
                42, "a&b", media_type="movie", media_id=550, favorite=False
            ),
            "POST",
            "/3/account/42/favorite",
            {"session_id": "a&b"},
            {"media_type": "movie", "media_id": 550, "favorite": False},
            "app",
        ),
        (
            lambda c: c.v4.lists.clear_list(17, confirm=True),
            "GET",
            "/4/list/17/clear",
            {},
            None,
            "user",
        ),
    ],
)
def test_wire(call, action, verb, path, query, body, token):
    seen = []

    def handler(req):
        seen.append(req)
        assert req.method == verb
        assert req.url.scheme == "https" and req.url.host == "api.themoviedb.org"
        assert req.url.path == path
        assert dict(req.url.params) == query
        assert req.headers["authorization"] == f"Bearer {token}"
        if token == "user":
            assert req.headers["cache-control"] == "no-store"
        if body is not None:
            assert req.headers["content-type"] == "application/json"
            assert json.loads(req.content) == body
            assert json.loads(req.content)["favorite"] is False
        else:
            assert not req.content
        return httpx.Response(200, json={"extra": "preserved"})

    assert call(action, handler, user_token="user") == {"extra": "preserved"}
    assert len(seen) == 1


@pytest.mark.parametrize(
    "action, options, error",
    [
        (lambda c: c.v4.lists.clear_list(17), {"user_token": "u"}, TypeError),
        (
            lambda c: c.v4.lists.clear_list(17, confirm=False),
            {"user_token": "u"},
            ValueError,
        ),
        (
            lambda c: c.v4.lists.clear_list(17, confirm=1),
            {"user_token": "u"},
            ValueError,
        ),
        (lambda c: c.v4.lists.clear_list(17, confirm=True), {}, ValueError),
        (
            lambda c: c.accounts.mark_as_favorite(
                42, " ", media_type="movie", media_id=1, favorite=True
            ),
            {},
            ValueError,
        ),
        (
            lambda c: c.accounts.mark_as_favorite(
                42, "s", media_type="movie", media_id=1, favorite="False"
            ),
            {},
            ValueError,
        ),
        (lambda c: c.movies.details("../account"), {}, ValueError),
        (lambda c: c.search.movies(), {}, TypeError),
    ],
)
def test_invalid_calls_never_send(call, action, options, error):
    with pytest.raises(error):
        call(action, lambda req: pytest.fail("Unexpected HTTP"), **options)


@pytest.mark.parametrize(
    "status, content",
    [(429, b"limit"), (200, b"html"), (200, b'{"success": false}'), (503, b"down")],
)
def test_failure_never_replays_clear(call, status, content):
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(status, content=content)

    with pytest.raises(TMDBError) as exc:
        call(
            lambda c: c.v4.lists.clear_list(1, confirm=True),
            handler,
            user_token="private",
        )
    assert "private" not in str(exc.value)
    assert exc.value.status_code == status
    assert len(seen) == 1
