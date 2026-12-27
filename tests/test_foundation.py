import inspect
import json

import pytest

from tools import codegen


def test_snapshot():
    data = json.loads(codegen.SNAPSHOT.read_text())
    assert len(data) == 174
    assert [key for key, entry in data.items() if "excluded" in entry] == ["POST /"]
    assert codegen.render(data) == codegen.render(data) == codegen.OUTPUT.read_text()
    data["POST /3/account/{account_id}/favorite"]["body_fields"].append("unknown")
    with pytest.raises(ValueError, match="Stale override"):
        codegen.render(data)


def test_signature_follows_schema():
    data = json.loads(codegen.SNAPSHOT.read_text())
    data["GET /3/search/movie"]["parameters"].append(
        {"name": "new_filter", "in": "query", "schema": {"type": "boolean"}}
    )
    assert codegen.render(data).count("new_filter: bool | None = None") == 2


def test_legacy_imports_and_calls(monkeypatch):
    from fulltmdb import Movies, Setup, lists, movies, search
    from fulltmdb.v4 import auth
    from fulltmdb.v4 import lists as lists4

    assert movies is Movies
    assert callable(auth.create_request_token) and callable(lists4.list)
    assert str(inspect.signature(search.movies)) == "(disable_cache=False, **kwargs)"
    monkeypatch.setenv("TMDB_READ_ACCESS_TOKEN", "dummy")
    Setup.set_read_access_token("app")

    class Response:
        def json(self):
            return {"ok": True}

    def fake(method, url, **kwargs):
        assert method == "GET"
        assert url.endswith("/3/list/42")
        assert kwargs["headers"]["authorization"] == "Bearer app"
        return Response()

    monkeypatch.setattr("fulltmdb.base.request", fake)
    assert lists.details(42) == {"ok": True}
