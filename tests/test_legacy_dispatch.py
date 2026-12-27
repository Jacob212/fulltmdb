import inspect
import json
from importlib import import_module
from pathlib import Path

import pytest
from requests import Response

from fulltmdb import Accounts, Setup, base, discover, movies, trending
from fulltmdb.v4 import lists

SIGNATURES = json.loads(Path(__file__).with_name("legacy.json").read_text())


@pytest.fixture
def seen(monkeypatch):
    calls = []

    def send(method, url, **kwargs):
        calls.append((method, url, kwargs))
        response = Response()
        response.status_code = 200
        response._content = b'{"ok":true}'
        response._content_consumed = True
        return response

    monkeypatch.setenv("TMDB_READ_ACCESS_TOKEN", "app")
    monkeypatch.setattr(base, "request", send)
    monkeypatch.setattr(base, "_cache", None)
    monkeypatch.setattr(base, "use_json", True)
    return calls


@pytest.mark.parametrize("name", SIGNATURES)
def test_legacy_dispatch(name, seen):
    module, method = name.rsplit(".", 1)
    fn = getattr(import_module("fulltmdb." + module), method)
    values = {
        "access_token": "user",
        "session_id": "sid",
        "payload": {"items": []},
        "media_type": "movie",
        "time_window": "day",
        "favorite": False,
        "watchlist": True,
        "rating": 8.5,
    }
    args = [
        values.get(k, 5)
        for k, p in inspect.signature(fn).parameters.items()
        if p.default is inspect.Parameter.empty
        and p.kind is inspect.Parameter.POSITIONAL_OR_KEYWORD
    ]
    assert fn(*args) == {"ok": True}
    assert len(seen) == 1
    verb, url, opts = seen[0]
    assert url.startswith("https://api.themoviedb.org/" + name[1] + "/")
    assert opts["headers"]["authorization"] == (
        "Bearer user" if name.startswith("v4.lists.") else "Bearer app"
    )
    assert opts["timeout"] > 0
    if verb != "GET":
        assert opts["headers"]["Cache-Control"] == "no-store"


def test_legacy_wire(seen):
    Accounts.mark_as_favorite(42, "sid", "tv", 7, False)
    assert seen[-1][2]["json"] == {"media_type": "tv", "media_id": 7, "favorite": False}
    Accounts.details("a&b")
    assert seen[-1][1].endswith("/3/account")
    assert seen[-1][2]["params"] == {"session_id": "a&b"}
    lists.add_items("user", 12, '{"items":[]}')
    assert seen[-1][2]["json"] == {"items": []}
    trending.trending("tv", "day")
    assert seen[-1][1].endswith("/3/trending/tv/day")
    discover.tv(params={"vote_average.gte": 7})
    assert seen[-1][2]["params"] == {"vote_average.gte": 7}


def test_legacy_raw_cache(seen, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    Setup.set_cache(60)
    Setup.just_json(False)
    assert isinstance(movies.details(1), Response)
    assert movies.details(1).from_cache
    Setup.purge_cache()
    movies.details(1, True)
    assert len(seen) == 2
    for _ in range(2):
        Accounts.details("sid")
        movies.details(1, append_to_response="account_states")
    assert len(seen) == 6
    assert not list(tmp_path.iterdir())
    Setup.clear_cache()
    movies.details(1)
    assert len(seen) == 7


def test_raw_mode_skips_decoding(seen, monkeypatch):
    Setup.just_json(False)
    monkeypatch.setattr(
        Response, "json", lambda self: pytest.fail("decoded raw response")
    )
    assert isinstance(movies.popular(), Response)
