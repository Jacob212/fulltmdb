import json
from copy import deepcopy

import pytest

from tools import codegen, refresh


def test_classify_changes():
    old = {"GET /3/movie": {"parameters": [], "result": "object"}}
    new = deepcopy(old)
    extra = {"name": "region", "in": "query", "required": False}
    new["GET /3/movie"]["parameters"].append(extra)
    changes, blocked = refresh.compare(old, new)
    assert not blocked and "region" in changes[0]
    extra["required"] = True
    assert refresh.compare(old, new)[1]
    assert refresh.compare(new, old)[1]
    assert refresh.compare(old, {})[1]
    assert refresh.compare({}, old)[1]
    assert refresh.compare(old, old) == ([], False)


def test_missing_and_stale_routes_block_codegen():
    data = json.loads(codegen.SNAPSHOT.read_text())
    data.pop("GET /3/search/movie")
    with pytest.raises(ValueError, match="Unreviewed"):
        codegen.operations(data)
    data = json.loads(codegen.SNAPSHOT.read_text())
    data["PUT /4/list/{list_id}/items"]["parameters"].append({"name": "list_id"})
    with pytest.raises(ValueError, match="stale"):
        codegen.operations(data)


def test_blocked_refresh_preserves_snapshot(tmp_path, monkeypatch):
    lock = tmp_path / "lock.json"
    snapshot = tmp_path / "operations.json"
    lock.write_text('{"3":{},"4":{}}')
    snapshot.write_text('{"GET /3/movie":{"parameters":[]}}')
    monkeypatch.setattr(refresh, "LOCK", lock)
    monkeypatch.setattr(refresh, "SNAPSHOT", snapshot)
    for version in "34":
        (tmp_path / f"v{version}.json").write_text("fixture")
    monkeypatch.setattr(refresh, "project", lambda *_: "{}")
    assert refresh.refresh(tmp_path, apply=True)
    assert "Removed" in (tmp_path / "review.md").read_text()
    assert snapshot.read_text() == '{"GET /3/movie":{"parameters":[]}}'
    assert lock.read_text() == '{"3":{},"4":{}}'


def test_reject_unpinned_or_duplicate(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("<html>")
    with pytest.raises(ValueError, match="Unpinned"):
        codegen.project([bad, bad])
    with pytest.raises(ValueError, match="Duplicate"):
        json.loads('{"a": 1, "a": 2}', object_pairs_hook=codegen.unique)


def test_reference_matches_inventory():
    data = json.loads(codegen.SNAPSHOT.read_text())
    doc = codegen.reference(data)
    assert doc.count("### ") == len(codegen.RULES)
    assert "Excluded `POST /`" in doc
    assert "v4.lists.clear_list" in doc
