"""Build the four-operation pilot from reviewed OpenAPI inputs, entirely offline."""

import argparse
import hashlib
import json
import keyword
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from jinja2 import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "specs"
SNAPSHOT = SPECS / "operations.json"
OUTPUT = ROOT / "fulltmdb/_generated.py"
PILOT = tomllib.loads((SPECS / "pilot.toml").read_text())
TYPES = {"integer": "int", "string": "str", "boolean": "bool"}


def project(files):
    """Retain the route inventory and only the request metadata needed for the pilot."""
    pins = json.loads((SPECS / "lock.json").read_text())
    result = {}
    for version, path in zip(("3", "4"), files, strict=True):
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != pins[version]["sha256"]:
            raise ValueError(f"Unpinned spec {path}")
        doc = json.loads(raw)
        if doc["openapi"] != "3.1.0" or doc["info"]["version"] != version:
            raise ValueError(f"Unexpected specification {path}")
        for route, methods in doc["paths"].items():
            for verb, op in methods.items():
                if verb not in {
                    "get",
                    "post",
                    "delete",
                    "put",
                    "patch",
                    "head",
                    "options",
                    "trace",
                }:
                    continue
                key = f"{verb.upper()} {route}"
                if key in result:
                    raise ValueError(f"Duplicate operation {key}")
                entry = {"id": op["operationId"]}
                result[key] = entry
                if (
                    key == "POST /"
                    and op["operationId"] == "getting-started"
                    and "responses" not in op
                ):
                    entry["excluded"] = "Documentation placeholder without responses"
                if key not in PILOT:
                    continue
                if methods.get("parameters") or "responses" not in op:
                    raise ValueError(f"Review path parameters or responses for {key}")
                entry["parameters"] = [
                    {k: v for k, v in param.items() if k != "description"}
                    for param in op.get("parameters", [])
                ]
                if "requestBody" in op:
                    media = op["requestBody"]["content"]["application/json"]
                    if set(media["schema"]["properties"]) != {"RAW_BODY"}:
                        raise ValueError(f"Review changed body schema for {key}")
                    entry["body_fields"] = sorted(
                        media["examples"]["Request Example"]["value"]
                    )
    return json.dumps(result, indent=2, sort_keys=True) + "\n"


def operation(key, entry, rule):
    verb, path = key.split()
    group, name = rule["name"].split(".")
    policy = rule["policy"]
    body = rule.get("body", {})
    if entry["id"] != rule["id"] or sorted(body) != entry.get("body_fields", []):
        raise ValueError(f"Stale override for {key}")
    if policy not in {"session", "destructive", "public"}:
        raise ValueError(f"Unreviewed policy for {key}")
    if path.endswith("/clear") and policy != "destructive":
        raise ValueError("List clearing needs explicit confirmation")
    required, optional, query, ids = [], [], [], []
    for param in entry["parameters"]:
        field = param["name"]
        if not field.isidentifier() or keyword.iskeyword(field):
            raise ValueError(f"Map unsupported field {field}")
        kind = TYPES[param["schema"]["type"]]
        if param["in"] == "path":
            if kind != "int" or not param.get("required"):
                raise ValueError(f"Unsupported path parameter {field}")
            ids.append(field)
        elif param["in"] == "query":
            query.append(field)
        else:
            raise ValueError(f"Unsupported parameter {field}")
        if policy == "session" and field == "session_id":
            if kind != "str" or param.get("required"):
                raise ValueError("Review updated session parameter")
            continue
        if param.get("required"):
            required.append(f"{field}: {kind}")
        else:
            optional.append(f"{field}: {kind} | None = None")
    if re.findall(r"{(\w+)}", path) != ids or not re.fullmatch(
        r"[/a-z0-9_]+", re.sub(r"{\w+}", "", path)
    ):
        raise ValueError(f"Unexpected path {path}")
    if policy == "session" and "session_id" not in query:
        raise ValueError("Missing session parameter")
    extra = [f"{k}: {v}" for k, v in body.items()]
    if policy == "session":
        required.append("session_id: str | None = None")
    if policy == "public":
        if verb != "GET" or body:
            raise ValueError("Only reviewed public reads may be replayed")
        extra.append("disable_cache: bool = False")
    if policy == "destructive":
        extra.append("confirm: Literal[True]")
    args = required + (["*"] if optional or extra else []) + extra + optional
    return {
        "group": group,
        "name": name,
        "args": ", ".join(args),
        "query": query,
        "body": body,
        "ids": ids,
        "path": path,
        "verb": verb,
        "policy": policy,
        "key": key,
    }


def render(snapshot):
    ops = [operation(k, snapshot[k], r) for k, r in PILOT.items()]
    groups = {}
    for op in ops:
        methods = groups.setdefault(op["group"], {})
        if op["name"] in methods:
            raise ValueError("Duplicate generated method")
        methods[op["name"]] = op
    env = Environment(undefined=StrictUndefined)
    template = env.from_string(Path(__file__).with_name("client.py.j2").read_text())
    source = template.render(groups=groups)
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "ruff",
            "format",
            "--isolated",
            "--target-version=py311",
            "-",
        ],
        input=source,
        text=True,
        capture_output=True,
        check=True,
    ).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["snapshot", "generate", "check"])
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args()
    if args.action == "snapshot":
        data = project(args.files)
        render(json.loads(data))
        SNAPSHOT.write_text(data)
        return
    snapshot = json.loads(SNAPSHOT.read_text())
    source = render(snapshot)
    if args.action == "generate":
        OUTPUT.write_text(source)
    elif not OUTPUT.exists() or OUTPUT.read_text() != source:
        raise SystemExit("Stale client. Run python -m tools.codegen generate")
    print(
        f"{len(PILOT)} generated per client, {len(snapshot)} inventoried, "
        f"{sum('excluded' in op for op in snapshot.values())} excluded"
    )


if __name__ == "__main__":
    main()
