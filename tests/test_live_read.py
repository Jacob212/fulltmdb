"""Exercise the release check with network sockets disabled."""

import asyncio

import httpx
import pytest
import requests

from tools import live_read


def test_read_only_script(monkeypatch, capsys):
    monkeypatch.setenv("TMDB_READ_ACCESS_TOKEN", "test-app")
    monkeypatch.setenv("SESSION_ID", "test-session")
    monkeypatch.setenv("ACCOUNT_ID", "42")
    allowed = {
        "/3/authentication": {"success": True},
        "/3/movie/550": {"id": 550},
        "/3/tv/1399": {"id": 1399},
        "/3/configuration/languages": [{"iso_639_1": "en"}],
        "/3/movie/550/watch/providers": {"results": {}},
        "/3/discover/movie": {"results": [{"vote_average": 8}]},
        "/3/search/movie": {"results": [{}]},
        "/3/trending/movie/day": {"results": [{}]},
        "/4/list/1": {"id": 1},
        "/3/account/42": {"id": 42},
        "/3/account": {"id": 42},
    }

    def handle(request):
        assert request.method == "GET"
        assert request.url.host == "api.themoviedb.org"
        return httpx.Response(200, json=allowed[request.url.path])

    def legacy(method, url, **kwargs):
        response = handle(httpx.Request(method, url))
        result = requests.Response()
        result.status_code = 200
        result._content = response.content
        return result

    monkeypatch.setattr("fulltmdb.base.request", legacy)
    monkeypatch.setattr(httpx, "HTTPTransport", lambda: httpx.MockTransport(handle))
    monkeypatch.setattr(
        httpx, "AsyncHTTPTransport", lambda: httpx.MockTransport(handle)
    )
    asyncio.run(live_read.public_reads("test-app"))
    live_read.account_reads("test-app")
    output = capsys.readouterr().out
    assert output.count("PASS") == 13
    assert "test-session" not in output and "test-app" not in output


def test_missing_token_stops_before_network(monkeypatch):
    monkeypatch.delenv("TMDB_READ_ACCESS_TOKEN", raising=False)
    monkeypatch.setattr("sys.argv", ["live_read.py"])
    with pytest.raises(SystemExit, match="Missing GitHub Actions secret"):
        live_read.main()
