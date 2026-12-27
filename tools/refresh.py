"""Download candidate specs, compare them offline and stage compatible updates."""

import argparse
import hashlib
import json
from pathlib import Path

import httpx

from .codegen import RULES, SNAPSHOT, SPECS, outputs, project

LOCK = SPECS / "lock.json"
MAX_BYTES = 16 * 1024 * 1024


def fetch(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for version, pin in json.loads(LOCK.read_text()).items():
        url = httpx.URL(pin["url"])
        if url.scheme != "https" or url.host != "developer.themoviedb.org":
            raise ValueError("Unexpected OpenAPI source")
        data = bytearray()
        with httpx.stream("GET", url, timeout=30, follow_redirects=False) as response:
            response.raise_for_status()
            for chunk in response.iter_bytes():
                data.extend(chunk)
                if len(data) > MAX_BYTES:
                    raise ValueError("Oversized OpenAPI document")
        (directory / f"v{version}.json").write_bytes(data)


def compare(old, new):
    """Only optional query additions are eligible for automatic regeneration."""
    changes = []
    blocked = False
    for key in sorted(old.keys() | new.keys()):
        label = RULES.get(key, {}).get("name", "unmapped")
        if key not in new or key not in old:
            changes.append(
                f"- {'Added' if key in new else 'Removed'} `{key}` ({label})"
            )
            blocked = True
            continue
        before, after = old[key], new[key]
        if before == after:
            continue
        fields = {
            k for k in before.keys() | after.keys() if before.get(k) != after.get(k)
        }
        detail = ", ".join(sorted(fields))
        if "parameters" in fields:
            previous = before.get("parameters", [])
            current = after.get("parameters", [])
            added = [a for a in current if a not in previous]
            removed = [a for a in previous if a not in current]
            detail += (
                " (" + ", ".join(sorted({a["name"] for a in added + removed})) + ")"
            )
            if (
                not removed
                and added
                and all(
                    a["in"] == "query"
                    and not a.get("required")
                    and a["name"]
                    not in {
                        "api_key",
                        "access_token",
                        "session_id",
                        "guest_session_id",
                        "confirm",
                        "request_token",
                    }
                    for a in added
                )
            ):
                fields.remove("parameters")
        blocked |= bool(fields)
        changes.append(f"- `{key}` ({label}) changed {detail}")
    return changes, blocked


def refresh(directory, apply=False):
    files = [directory / "v3.json", directory / "v4.json"]
    pins = json.loads(LOCK.read_text())
    for version, path in zip(("3", "4"), files, strict=True):
        pins[version]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    data = project(files, pins)
    changes, blocked = compare(json.loads(SNAPSHOT.read_text()), json.loads(data))
    report = ["# TMDB specification review", ""]
    if pins != json.loads(LOCK.read_text()):
        report.append(
            "Upstream files changed. Inspect raw changes alongside the generated diff."
        )
    else:
        report.append("Pinned upstream documents are unchanged.")
    report.extend(["", *changes])
    if blocked:
        report.extend(["", "Manual review required. No tracked files were written."])
    (directory / "review.md").write_text("\n".join(report) + "\n")
    if apply and not blocked:
        # Finish rendering every artifact before modifying the working tree.
        candidates = dict(outputs(json.loads(data)))
        candidates[LOCK] = json.dumps(pins, indent=2) + "\n"
        candidates[SNAPSHOT] = data
        for path, source in candidates.items():
            path.write_text(source)
    return blocked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if args.fetch:
        fetch(args.directory)
    blocked = refresh(args.directory, args.apply)
    print((args.directory / "review.md").read_text())
    if blocked:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
