"""Exercise every generated signature, plus independent wire-level examples."""

import asyncio
import inspect
import json
import logging
from operator import attrgetter

import httpx
import pytest

from fulltmdb import TMDB, AsyncTMDB, AuthenticationError
from tools.codegen import RULES, SNAPSHOT

SNAP = json.loads(SNAPSHOT.read_text())


def arguments(method):
    kwargs = {}
    for name, param in inspect.signature(method).parameters.items():
        if param.default is not inspect.Parameter.empty:
            continue
        kwargs[name] = {int: 7, str: "text", float: 8.5, bool: True}.get(
            param.annotation, "movie"
        )
        if name == "time_window":
            kwargs[name] = "day"
        elif name == "confirm":
            kwargs[name] = True
        elif name == "items":
            kwargs[name] = [{"media_type": "movie", "media_id": 7, "comment": "yes"}]
    if method.__name__ == "update_list":
        kwargs["name"] = "updated"
    return kwargs


@pytest.mark.parametrize("key", RULES)
def test_every_operation_on_both_clients(key):
    rule = RULES[key]
    verb, route = key.split()
    name = rule["name"]
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json=[] if SNAP[key]["result"] == "array" else {})

    with TMDB(
        "app", session_id="sid", user_token="user", transport=httpx.MockTransport(handler)
    ) as client:
        method = attrgetter(name)(client)
        kwargs = arguments(method)
        sync_result = method(**kwargs)

    async def run():
        async with AsyncTMDB(
            "app", session_id="sid", user_token="user", transport=httpx.MockTransport(handler)
        ) as client:
            other = attrgetter(name)(client)
            assert inspect.signature(other) == inspect.signature(method)
            return await other(**kwargs)

    assert asyncio.run(run()) == sync_result
    assert len(calls) == 2
    for req in calls:
        assert req.method == verb
        assert req.url.path == rule.get("route", route).format(**kwargs)
        assert req.headers["Authorization"] == (
            "Bearer user"
            if rule["policy"] in ("user", "optional_user")
            else "Bearer app"
        )
        if "session" in rule["policy"]:
            assert req.url.params["session_id"] == "sid"
        if "body" in rule:
            assert json.loads(req.content) == {
                k: kwargs[k] for k in rule["body"] if k in kwargs
            }
        if rule["policy"] != "public":
            assert req.headers["cache-control"] == "no-store"


def test_wire_corrections_and_credentials(caplog):
    caplog.set_level(logging.INFO, logger="httpx")
    seen = []

    def handler(req):
        seen.append(req)
        return httpx.Response(200, json={})

    with TMDB("app", user_token="user", transport=httpx.MockTransport(handler)) as c:
        c.discover.movie(vote_average_gte=7.5, with_runtime_lte=120)
        c.seasons.details(1, 0)
        c.movies.rate_movie(11, guest_session_id="secret-guest", value=8.5)
        c.guests.rated_movies("secret-guest")
        c.v4.lists.update_items(
            8, items=[{"media_id": 42, "media_type": "tv", "comment": 'a"b'}]
        )
        c.v4.lists.delete_list(8, confirm=True)
        c.lists.clear_list(5, "private-session", confirm=True)
        c.authentication.create_session_login(
            username="user", password='p"ass', request_token="req"
        )
        with pytest.raises(AuthenticationError):
            c.tv.rate_tv(2, value=7)
        with pytest.raises(ValueError):
            c.v4.lists.delete_list(8, confirm=False)  # ty: ignore[invalid-argument-type]  # Deliberate misuse
        with pytest.raises(ValueError):
            c.movies.rate_movie(1, "session", value=1.25)
    assert len(seen) == 8
    assert dict(seen[0].url.params) == {
        "vote_average.gte": "7.5",
        "with_runtime.lte": "120",
    }
    assert seen[1].url.path == "/3/tv/1/season/0"
    assert dict(seen[2].url.params) == {"guest_session_id": "secret-guest"}
    assert json.loads(seen[2].content) == {"value": 8.5}
    assert seen[3].url.path == "/3/guest_session/secret-guest/rated/movies"
    assert seen[4].url.path == "/4/list/8/items"
    assert seen[5].url.path == "/4/list/8"
    assert dict(seen[6].url.params) == {
        "session_id": "private-session",
        "confirm": "true",
    }
    assert json.loads(seen[7].content)["password"] == 'p"ass'
    assert "secret-guest" not in caplog.text and "private-session" not in caplog.text
