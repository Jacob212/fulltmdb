import subprocess
from email.message import Message
from unittest.mock import patch
from urllib.error import HTTPError

import pytest

from tools.check_release import check_available, check_commit, destination


@pytest.mark.parametrize("suffix", ["", "a1", "b2", "rc10"])
def test_destination(suffix: str):
    version = "0.4.0" + suffix
    assert destination(version, "v" + version, bool(suffix)) == (
        "test.pypi.org" if suffix else "pypi.org"
    )


@pytest.mark.parametrize(
    ("version", "tag", "preview"),
    [
        ("0.4.0.dev0", "v0.4.0.dev0", True),
        ("0.4.0", "v0.4.1", False),
        ("0.4.0", "0.4.0", False),
        ("0.4.0", "v0.4.0", True),
        ("0.4.0rc1", "v0.4.0rc1", False),
        ("0.4.0rc01", "v0.4.0rc01", True),
        ("0.4.0+local", "v0.4.0+local", False),
    ],
)
def test_reject_invalid_release(version: str, tag: str, preview: bool):
    with pytest.raises(ValueError):
        destination(version, tag, preview)


def test_index_requires_explicit_absence():
    with patch("tools.check_release.urlopen") as request:
        with pytest.raises(ValueError, match="already exists"):
            check_available("pypi.org", "0.4.0")
        request.assert_called_once_with(
            "https://pypi.org/pypi/fulltmdb/0.4.0/json", timeout=15
        )
        request.side_effect = HTTPError("", 404, "", Message(), None)
        check_available("test.pypi.org", "0.4.0rc1")
        request.side_effect = HTTPError("", 503, "", Message(), None)
        with pytest.raises(HTTPError):
            check_available("pypi.org", "0.4.0")


def test_commit_must_match_tag_and_belong_to_default_branch():
    with (
        patch("subprocess.check_output", side_effect=["abc", "def"]),
        pytest.raises(ValueError),
    ):
        check_commit("v0.4.0", "abc", "main")
    with (
        patch("subprocess.check_output", return_value="abc\n"),
        patch("subprocess.run") as run,
    ):
        run.side_effect = subprocess.CalledProcessError(1, "git")
        with pytest.raises(subprocess.CalledProcessError):
            check_commit("v0.4.0", "abc", "main")
        run.assert_called_once_with(
            ["git", "merge-base", "--is-ancestor", "abc", "refs/remotes/origin/main"],
            check=True,
        )
