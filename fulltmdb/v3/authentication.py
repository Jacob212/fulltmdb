# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def create_guest_session():
    """GET /3/authentication/guest_session/new."""
    return _call("GET", "/3/authentication/guest_session/new")


def delete_session(session_id):
    """DELETE /3/authentication/session."""
    return _call(
        "DELETE", "/3/authentication/session", payload={"session_id": session_id}
    )


def create_session_v4(access_token):
    """POST /3/authentication/session/convert/4."""
    return _call(
        "POST",
        "/3/authentication/session/convert/4",
        payload={"access_token": access_token},
    )


def create_session(request_token):
    """POST /3/authentication/session/new."""
    return _call(
        "POST",
        "/3/authentication/session/new",
        payload={"request_token": request_token},
    )


def create_request_token():
    """GET /3/authentication/token/new."""
    return _call("GET", "/3/authentication/token/new")


def create_session_login(username, password, request_token):
    """POST /3/authentication/token/validate_with_login."""
    return _call(
        "POST",
        "/3/authentication/token/validate_with_login",
        payload={
            "username": username,
            "password": password,
            "request_token": request_token,
        },
    )
