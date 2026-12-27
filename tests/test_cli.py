"""CLI tests use real clients with a mock HTTP transport and an isolated home."""

import json
import os

import httpx
import pytest

from fulltmdb import cli


@pytest.fixture
def auth(tmp_path, monkeypatch):
    path = tmp_path / "private" / "session_id"
    monkeypatch.setattr(cli, "_session_path", lambda: path)
    monkeypatch.setenv("TMDB_READ_ACCESS_TOKEN", "app-token")
    monkeypatch.setattr("builtins.input", lambda: "")
    urls = []
    requests = []

    def launch(url):
        urls.append(url)
        return True

    responses = {
        "/3/authentication/token/new": {"request_token": "request-token"},
        "/3/authentication/session/new": {"session_id": "private-session"},
        "/3/account": {"id": 42},
        "/3/authentication/session": {"success": True},
    }

    def send(request):
        requests.append(request)
        assert request.headers["authorization"] == "Bearer app-token"
        result = responses[request.url.path]
        if isinstance(result, int):
            return httpx.Response(result, json={"status_message": "private-session"})
        return httpx.Response(200, json=result)

    monkeypatch.setattr(cli.webbrowser, "open", launch)
    monkeypatch.setattr(httpx, "HTTPTransport", lambda: httpx.MockTransport(send))
    return path, urls, requests, responses


def test_browser_login_status_logout(auth, capsys):
    path, urls, requests, _ = auth
    assert cli.main(["auth", "login"]) == 0
    assert urls == ["https://www.themoviedb.org/authenticate/request-token"]
    assert json.loads(requests[1].content) == {"request_token": "request-token"}
    assert path.read_text() == "private-session"
    if os.name == "posix":
        assert path.stat().st_mode & 0o077 == 0
    assert cli.main(["auth", "status"]) == 0
    assert requests[-1].url.params["session_id"] == "private-session"
    assert cli.main(["auth", "logout"]) == 0
    assert requests[-1].method == "DELETE"
    assert json.loads(requests[-1].content) == {"session_id": "private-session"}
    assert not path.exists()
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "account 42" in captured.err
    for secret in ("app-token", "request-token", "private-session"):
        assert secret not in captured.err


def test_one_time_export(auth, monkeypatch, capsys):
    path, urls, _, _ = auth
    monkeypatch.delenv("TMDB_READ_ACCESS_TOKEN")
    monkeypatch.setattr(cli.getpass, "getpass", lambda prompt: "app-token")
    assert cli.main(["auth", "login", "--no-store", "--show-session", "--no-browser"]) == 0
    output = capsys.readouterr()
    assert output.out == "private-session\n"
    assert "authenticate/request-token" in output.err
    assert "private-session" not in output.err and "app-token" not in output.err
    assert not urls and not path.exists()


def test_failed_exchange(auth, capsys):
    path, _, _, responses = auth
    responses["/3/authentication/session/new"] = 401
    assert cli.main(["auth", "login", "--show-session"]) == 1
    output = capsys.readouterr()
    assert "401" in output.err and "private-session" not in output.err
    assert not output.out and not path.exists()


def test_invalid_session_and_failed_logout(auth, capsys):
    path, _, requests, responses = auth
    assert cli.main(["auth", "login"]) == 0
    assert cli.main(["auth", "status", "--show-session"]) == 0
    assert capsys.readouterr().out == "private-session\n"
    responses["/3/account"] = 401
    responses["/3/authentication/session"] = 503
    assert cli.main(["auth", "status", "--show-session"]) == 1
    assert not capsys.readouterr().out
    assert cli.main(["auth", "logout"]) == 1
    assert path.exists()
    count = len(requests)
    assert cli.main(["auth", "login"]) == 1
    assert cli.main(["auth", "logout", "--local-only"]) == 0
    assert not path.exists() and len(requests) == count


def test_cancel_before_exchange(auth, monkeypatch):
    path, _, requests, _ = auth
    def cancel():
        raise KeyboardInterrupt
    monkeypatch.setattr("builtins.input", cancel)
    assert cli.main(["auth", "login"]) == 130
    assert not path.exists() and len(requests) == 1


def test_missing_session_and_invalid_flags(auth):
    _, _, requests, _ = auth
    assert cli.main(["auth", "status"]) == 1
    assert cli.main(["auth", "logout"]) == 0
    with pytest.raises(SystemExit):
        cli.main(["auth", "login", "--no-store"])
    assert not requests
