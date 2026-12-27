"""Preflight a published GitHub Release before building its distributions."""

import json
import os
import re
import subprocess
import tomllib
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

NUMBER = r"(?:0|[1-9][0-9]*)"
VERSION = re.compile(rf"{NUMBER}\.{NUMBER}\.{NUMBER}((?:a|b|rc){NUMBER})?")


def destination(version: str, tag: str, prerelease: bool) -> str:
    match = VERSION.fullmatch(version)
    if not match or tag != f"v{version}":
        raise ValueError(
            "Expected a vX.Y.Z tag matching pyproject.toml, optionally with aN, bN or rcN"
        )
    if bool(match[1]) is not prerelease:
        raise ValueError("GitHub pre-release checkbox disagrees with the version")
    return "test.pypi.org" if prerelease else "pypi.org"


def check_commit(tag: str, sha: str, branch: str) -> None:
    # checkout with fetch-depth: 0 fetches remote branches and tags, including annotated tags.
    for ref in ("HEAD", f"refs/tags/{tag}^{{commit}}"):
        if subprocess.check_output(["git", "rev-parse", ref], text=True).strip() != sha:
            raise ValueError("Release tag or checkout differs from the event commit")
    subprocess.run(
        ["git", "merge-base", "--is-ancestor", sha, f"refs/remotes/origin/{branch}"],
        check=True,
    )


def check_available(host: str, version: str) -> None:
    try:
        with urlopen(f"https://{host}/pypi/fulltmdb/{version}/json", timeout=15):
            raise ValueError(f"fulltmdb {version} already exists on {host}")
    except HTTPError as error:
        if error.code != 404:
            raise


def main() -> None:
    release = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["release"]
    tag = release["tag_name"]
    project = tomllib.loads(Path("pyproject.toml").read_text())["project"]
    version = project["version"]
    host = destination(version, tag, release["prerelease"])
    if project["name"] != "fulltmdb" or os.environ["GITHUB_REF"] != f"refs/tags/{tag}":
        raise ValueError("Unexpected project or release ref")
    check_commit(tag, os.environ["GITHUB_SHA"], os.environ["DEFAULT_BRANCH"])
    check_available(host, version)
    print(f"Validated fulltmdb {version} for {host}")


if __name__ == "__main__":
    main()
