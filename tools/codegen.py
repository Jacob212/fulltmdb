"""Project pinned TMDB OpenAPI documents into deterministic offline clients."""

import argparse
import hashlib
import json
import keyword
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from jinja2 import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "specs"
SNAPSHOT = SPECS / "operations.json"
OUTPUT = ROOT / "fulltmdb/_generated.py"
RULES = json.loads((SPECS / "routes.json").read_text())
TYPES = {"integer": "int", "number": "float", "string": "str", "boolean": "bool"}
BODY_TYPES = {
    "str": "str",
    "int": "int",
    "bool": "bool",
    "float": "float",
    "media": 'Literal["movie", "tv"]',
    "items": "list[dict[str, Any]]",
}
VERBS = {"get", "post", "delete", "put", "patch", "head", "options", "trace"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def project(files, pins=None):
    """Keep request metadata and response shapes. Never store credential examples."""
    if pins is None:
        pins = json.loads((SPECS / "lock.json").read_text())
    result = {}
    for version, path in zip(("3", "4"), files, strict=True):
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != pins[version]["sha256"]:
            raise ValueError(f"Unpinned spec {path}")
        doc = json.loads(raw, object_pairs_hook=unique)
        if (
            doc["openapi"] != "3.1.0"
            or doc["info"]["version"] != version
            or not doc["paths"]
        ):
            raise ValueError(f"Unexpected specification {path}")
        for route, methods in doc["paths"].items():
            for verb, op in methods.items():
                if verb not in VERBS:
                    continue
                key = f"{verb.upper()} {route}"
                if key in result:
                    raise ValueError(f"Duplicate operation {key}")
                entry: dict[str, Any] = {"id": op["operationId"]}
                result[key] = entry
                if (
                    version == "4"
                    and key == "POST /"
                    and op["operationId"] == "getting-started"
                    and "responses" not in op
                ):
                    entry["excluded"] = "Documentation placeholder without responses"
                    continue
                if (
                    not route.startswith(f"/{version}/")
                    or methods.get("parameters")
                    or not op.get("responses")
                ):
                    raise ValueError(f"Review path or responses for {key}")
                entry["security"] = op.get("security", doc.get("security", []))
                entry["parameters"] = []
                for a in op.get("parameters", []):
                    if a.get("style") or "$ref" in a:
                        raise ValueError(f"Unsupported parameter for {key}")
                    entry["parameters"].append(
                        {
                            "name": a["name"],
                            "in": a["in"],
                            "required": a.get("required", False),
                            "schema": {
                                k: v
                                for k, v in a["schema"].items()
                                if k
                                in (
                                    "type",
                                    "enum",
                                    "minimum",
                                    "maximum",
                                    "default",
                                    "format",
                                )
                            },
                        }
                    )
                schema = op["responses"]["200"]["content"]["application/json"]["schema"]
                entry["result"] = schema["type"]
                entry["response_hash"] = hashlib.sha256(
                    json.dumps(schema, sort_keys=True).encode()
                ).hexdigest()
                entry["deprecated"] = op.get("deprecated", False)
                if "requestBody" in op:
                    media = op["requestBody"]["content"]["application/json"]
                    if set(media["schema"]["properties"]) != {"RAW_BODY"}:
                        raise ValueError(f"Review changed body schema for {key}")
                    entry["body_fields"] = sorted(
                        media["examples"]["Request Example"]["value"]
                    )
    return json.dumps(result, indent=2, sort_keys=True) + "\n"


def identifier(name):
    if not re.fullmatch("[a-z][a-z0-9_]*", name) or keyword.iskeyword(name):
        raise ValueError(f"Unsupported identifier {name}")
    return name


def operation(key, entry, rule):
    verb, path = key.split()
    path = rule.get("route", path)
    if not re.fullmatch(r"/[34]/[a-z0-9_/{}]+", path):
        raise ValueError(f"Unexpected path {path}")
    group, name = rule["name"].removeprefix("v4.").split(".")
    identifier(group)
    identifier(name)
    policy = rule["policy"]
    body = rule.get("body", {})
    if entry["id"] != rule["id"] or sorted(body) != entry.get("body_fields", []):
        raise ValueError(f"Stale override for {key}")
    if policy not in {
        "app",
        "user",
        "optional_user",
        "session",
        "optional_session",
        "session_or_guest",
        "public",
    }:
        raise ValueError(f"Unreviewed policy for {key}")
    if policy == "public" and (
        verb != "GET"
        or body
        or path.endswith("/clear")
        or path.startswith(
            ("/4/", "/3/authentication", "/3/account/", "/3/guest_session/")
        )
    ):
        raise ValueError(f"Unsafe public policy for {key}")
    params = list(entry["parameters"])
    if "missing_path" in rule:
        if params:
            raise ValueError(f"Review stale parameter override for {key}")
        params.append(
            {
                "name": rule["missing_path"],
                "in": "path",
                "schema": {"type": "integer"},
                "required": True,
            }
        )
    required, optional, query, ids, segments = [], [], {}, [], {}
    seen = {"self", "disable_cache"}
    for param in params:
        wire = param["name"]
        if param["in"] == "header" and wire == "Content-Type":
            continue  # HTTPX supplies application/json when sending a JSON body.
        field = identifier(wire.replace(".", "_"))
        if field in seen or field in body:
            raise ValueError(f"Parameter collision for {key}")
        seen.add(field)
        kind = TYPES[param["schema"]["type"]]
        if param["in"] == "path":
            if not param.get("required"):
                raise ValueError(f"Optional path parameter {field}")
            ids.append(field)
            if field in {
                "movie_id",
                "person_id",
                "series_id",
                "episode_number",
                "keyword_id",
            }:
                kind = "int"
            if field == "time_window":
                kind = 'Literal["day", "week"]'
            segments[field] = kind
        elif param["in"] == "query":
            query[wire] = field
            if field in {"session_id", "confirm"}:
                continue
        else:
            raise ValueError(f"Unsupported parameter {field}")
        if param.get("required"):
            required.append(f"{field}: {kind}")
        else:
            optional.append(f"{field}: {kind} | None = None")
    if re.findall(r"{(\w+)}", path) != ids or not re.fullmatch(
        r"[/a-z0-9_]+", re.sub(r"{\w+}", "", path)
    ):
        raise ValueError(f"Unresolved path parameters for {key}")
    if ("session_id" in query) != ("session" in policy):
        raise ValueError(f"Review session policy for {key}")
    if "session_id" in query:
        required.append("session_id: str | None = None")
    extra = []
    for field, kind in body.items():
        identifier(field)
        hint = BODY_TYPES[kind.rstrip("?")]
        extra.append(
            f"{field}: {hint}" + (" | None = None" if kind.endswith("?") else "")
        )
    if policy == "public":
        extra.append("disable_cache: bool = False")
    if rule.get("confirm"):
        extra.append("confirm: Literal[True]")
    elif "confirm" in query or path.endswith("/clear"):
        raise ValueError(f"Confirmation missing for {key}")
    args = required + (["*"] if optional or extra else []) + extra + optional
    return {
        "group": group,
        "name": name,
        "args": ", ".join(args),
        "query": query,
        "body": body,
        "segments": segments,
        "path": path,
        "verb": verb,
        "policy": policy,
        "key": key,
        "confirm": rule.get("confirm", False),
        "v4": path.startswith("/4/"),
        "result": {"object": "dict[str, Any]", "array": "list[Any]"}[entry["result"]],
    }


def operations(snapshot):
    active = {k for k, e in snapshot.items() if "excluded" not in e}
    if active != RULES.keys():
        raise ValueError(
            f"Unreviewed or missing operations {sorted(active ^ RULES.keys())}"
        )
    return [operation(k, snapshot[k], rule) for k, rule in RULES.items()]


def format_python(source):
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


def render(snapshot):
    groups = {}
    for op in operations(snapshot):
        cls = ("V4" if op["v4"] else "") + op["group"].title().replace("_", "")
        methods = groups.setdefault(cls, {})
        if op["name"] in methods:
            raise ValueError("Duplicate generated method")
        methods[op["name"]] = op
    env = Environment(undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    template = env.from_string(Path(__file__).with_name("client.py.j2").read_text())
    return format_python(template.render(groups=groups))


def legacy_sources(snapshot):
    """Generate adapters from the frozen 0.3.0 signatures and reviewed routes."""
    signatures = json.loads((ROOT / "tests/legacy.json").read_text())
    modules = {}
    mapped = set()
    aliases = {
        "series_id": "tv_id",
        "tv_episode_group_id": "group_id",
        "account_object_id": "account_id",
        "value": "rating",
    }
    for op in operations(snapshot):
        legacy = RULES[op["key"]].get("legacy")
        if not legacy or legacy in mapped:
            continue
        mapped.add(legacy)
        mod, fn = legacy.rsplit(".", 1)
        signature = signatures[legacy]
        target = ROOT / "fulltmdb" / (mod.replace(".", "/") + ".py")
        lines = modules.setdefault(
            target,
            [
                "# Generated compatibility adapters for fulltmdb 0.3.0.",
                "from ..base import _call, _segment",
            ],
        )
        route = op["path"]
        if legacy == "v3.accounts.details":
            route = "/3/account"  # The legacy API accepts only a session ID.
        if legacy == "v3.trending.trending":
            route = "/3/trending/{media_type}/{time_window}"
        args = [repr(op["verb"])]
        path = route
        for field in re.findall(r"{(\w+)}", route):
            path = path.replace(
                "{" + field + "}", "{_segment(" + aliases.get(field, field) + ")}"
            )
        args.append(("f" if "{" in path else "") + repr(path))
        if "disable_cache" in signature:
            args.append("disable_cache=disable_cache")
        if op["policy"] == "public":
            args.append("public=True")
        if "**kwargs" in signature:
            args.append(
                "params=params if params is not None else kwargs"
                if "params=" in signature
                else "params=kwargs"
            )
        elif "session_id" in signature and "session_id" not in op["body"]:
            args.append(
                'params={"session_id":session_id'
                + (',"confirm":confirm' if "confirm=" in signature else "")
                + "}"
            )
        if "access_token" in signature and "access_token" not in op["body"]:
            args.append("bearer=access_token")
        if "payload" in signature:
            args.append("payload=payload")
        elif op["body"]:
            args.append(
                "payload={"
                + ",".join(repr(k) + ":" + aliases.get(k, k) for k in op["body"])
                + "}"
            )
        lines.extend(
            [
                f"def {fn}{signature}:",
                f'    """{op["verb"]} {route}."""',
                "    return _call(" + ", ".join(args) + ")",
            ]
        )
    if mapped != signatures.keys():
        raise ValueError("Missing legacy mappings")
    for target, lines in modules.items():
        if not any("_segment(" in line for line in lines):
            lines[1] = "from ..base import _call"
        yield target, format_python("\n".join(lines))


def reference(snapshot):
    ops = operations(snapshot)
    lines = [
        "# Generated API reference",
        "",
        ("Use these methods on either `TMDB` or `AsyncTMDB`. Await each async call. "
        "Methods return Python dictionaries or lists. See [migration notes](migration.md) for the original module interface."),
        "",
        ("The policy column describes the required credentials. All methods need an application token at client construction. "
        "Only public reads can be retried or cached. `app` always bypasses both. "
        "`session` requires a v3 session. `session_or_guest` accepts either a session or a guest ID. "
        "`user` requires a v4 user token. Optional policies use the respective credential when present."),
        "",
        "## Coverage",
        "",
        "| Version | Operations | Sync | Async |",
        "| --- | ---: | ---: | ---: |",
    ]
    for version in ("3", "4"):
        n = sum(op["path"].startswith("/" + version + "/") for op in ops)
        lines.append(f"| v{version} | {n} | {n} | {n} |")
    lines.extend(
        [
            "",
            (f"Both clients cover {len(ops)} reviewed operations from {len(snapshot)} inventory entries. "
            "The offline dispatch suite exercises every generated method against mock HTTP. "
            "These counts describe code generation, not successful live calls."),
            "",
        ]
    )
    for key, entry in snapshot.items():
        if "excluded" in entry:
            lines.append(f"- Excluded `{key}` — {entry['excluded']}")
    groups = {}
    for op in ops:
        rule = RULES[op["key"]]
        group = rule["name"].rsplit(".", 1)[0]
        groups.setdefault(group, []).append(op)
    lines.extend(
        [
            "",
            "## Groups",
            "",
            " · ".join(f"[{g}](#{g.replace('.', '')})" for g in sorted(groups)),
        ]
    )
    for group, entries in sorted(groups.items()):
        lines.extend(["", f"## {group}", ""])
        for op in sorted(entries, key=lambda item: item["name"]):
            rule = RULES[op["key"]]
            lines.extend(
                [
                    f"### {rule['name']}",
                    "",
                    "```python",
                    f"{rule['name']}({op['args']}) -> {op['result']}",
                    "```",
                    "",
                    f"`{op['verb']} {op['path']}` · `{op['policy']}`"
                    + (" · **Requires confirm=True**" if op["confirm"] else ""),
                    "",
                ]
            )
            if "legacy" in rule:
                lines.extend([f"Legacy function · `fulltmdb.{rule['legacy']}`", ""])
    return "\n".join(lines).rstrip() + "\n"


def outputs(snapshot):
    yield OUTPUT, render(snapshot)
    yield ROOT / "docs/api.md", reference(snapshot)
    yield from legacy_sources(snapshot)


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
    for path, source in dict(outputs(snapshot)).items():
        if args.action == "generate":
            path.write_text(source)
        elif not path.exists() or path.read_text() != source:
            raise SystemExit(f"Stale {path.name}. Run python -m tools.codegen generate")
    print(
        f"{len(RULES)} generated per client, {len(snapshot)} inventoried, {sum('excluded' in op for op in snapshot.values())} excluded"
    )


if __name__ == "__main__":
    main()
