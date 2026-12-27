"""Interactive TMDB v3 session management for the fulltmdb console script."""

import argparse
import getpass
import os
import sys
import tempfile
import warnings
import webbrowser
from pathlib import Path
from urllib.parse import quote

from . import TMDB, TMDBError
from ._runtime import require_token


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="fulltmdb", allow_abbrev=False)
    commands = parser.add_subparsers(required=True)
    auth = commands.add_parser("auth", help="Manage a TMDB v3 user session")
    actions = auth.add_subparsers(dest="action", required=True)

    login = actions.add_parser("login", help="Authorize in a browser", allow_abbrev=False)
    login.add_argument("--no-browser", action="store_true", help="Display the approval URL instead")
    login.add_argument("--show-session", action="store_true", help="Print the secret session ID to stdout")
    login.add_argument("--no-store", action="store_true", help="Skip local storage (requires --show-session)")

    status = actions.add_parser("status", help="Check the saved session", allow_abbrev=False)
    status.add_argument("--show-session", action="store_true", help="Print the verified secret session ID to stdout")

    logout = actions.add_parser("logout", help="Revoke the saved session and remove it locally", allow_abbrev=False)
    logout.add_argument("--local-only", action="store_true", help="Forget the session without revoking it")
    return parser


def _session_path() -> Path:
    return Path.home() / ".fulltmdb" / "session_id"


def _save(path: Path, session: str) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Create with owner-only permissions on POSIX and replace atomically.
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", delete=False) as handle:
        temp = Path(handle.name)
        handle.write(session)
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def _app_token() -> str:
    token = os.getenv("TMDB_READ_ACCESS_TOKEN")
    if not token:
        # Do not let getpass fall back to an echoed prompt.
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            token = getpass.getpass("TMDB API Read Access Token: ")
    return require_token(token.strip(), "TMDB_READ_ACCESS_TOKEN")


def _login(client: TMDB, args: argparse.Namespace, path: Path) -> None:
    result = client.authentication.create_request_token()
    token = require_token(result.get("request_token"), "request_token")
    url = "https://www.themoviedb.org/authenticate/" + quote(token, safe="")
    if args.no_browser or not webbrowser.open(url):
        print(f"Open this private approval link in your browser:\n{url}", file=sys.stderr)
    print("Approve access on TMDB, then press Enter here. Ctrl+C cancels.", file=sys.stderr)
    input()
    result = client.authentication.create_session(request_token=token)
    session = require_token(result.get("session_id"), "session_id")
    if not args.no_store:
        _save(path, session)
        print("Session saved. Run fulltmdb auth status to check it.", file=sys.stderr)
    if args.show_session:
        print(session)


def _run(args: argparse.Namespace) -> int:
    path = _session_path()
    if args.action == "login":
        if not args.no_store and path.exists():
            print("A session is saved. Log out first or use --no-store --show-session.", file=sys.stderr)
            return 1
        with TMDB(_app_token(), max_retries=0) as client:
            _login(client, args, path)
        return 0

    if not path.is_file():
        print("No saved session. Run fulltmdb auth login.", file=sys.stderr)
        return 1 if args.action == "status" else 0
    if args.action == "logout" and args.local_only:
        path.unlink()
        print("Forgot local session. It has not been revoked on TMDB.", file=sys.stderr)
        return 0

    session = require_token(path.read_text().strip(), "saved session")
    with TMDB(_app_token(), session_id=session, max_retries=0) as client:
        if args.action == "status":
            # The numeric account ID is unknown until the current-user lookup.
            account = client._send("GET", "/3/account", policy="session", params={})
            if not isinstance(account, dict) or type(account.get("id")) is not int:
                raise TMDBError("Missing account ID")
            print(f"Authenticated with TMDB account {account['id']}.", file=sys.stderr)
            if args.show_session:
                print(session)
        else:
            result = client.authentication.delete_session(session_id=session)
            if result and result.get("success") is not True:
                raise TMDBError("Revocation was not confirmed")
            path.unlink()
            print("Session revoked and removed locally.", file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    if args.action == "login" and args.no_store and not args.show_session:
        parser.error("--no-store requires --show-session")
    try:
        return _run(args)
    except (EOFError, KeyboardInterrupt):
        print("Cancelled.", file=sys.stderr)
        return 130
    except getpass.GetPassWarning:
        print("Use a private terminal or set TMDB_READ_ACCESS_TOKEN.", file=sys.stderr)
    except TMDBError as exc:
        status = f" (HTTP {exc.status_code})" if exc.status_code else ""
        print(f"TMDB {args.action} failed{status}. Check credentials and authorization.", file=sys.stderr)
    except (OSError, UnicodeError, webbrowser.Error):
        print("Could not access the terminal, browser or session file.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
