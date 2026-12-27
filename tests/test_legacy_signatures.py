"""Baseline from the published fulltmdb 0.3.0 wheel."""
import importlib
import inspect
import json
import pkgutil
from pathlib import Path


def signatures():
    result = {}
    for version in ("v3", "v4"):
        package = importlib.import_module(f"fulltmdb.{version}")
        for info in pkgutil.iter_modules(package.__path__):
            module = importlib.import_module(f"{package.__name__}.{info.name}")
            for name, fn in inspect.getmembers(module, inspect.isfunction):
                if not name.startswith("_"):
                    result[f"{version}.{info.name}.{name}"] = str(inspect.signature(fn))
    return result


def test_published_signatures():
    expected = json.loads(Path(__file__).with_name("legacy.json").read_text())
    actual = signatures()
    assert expected.items() <= actual.items()
