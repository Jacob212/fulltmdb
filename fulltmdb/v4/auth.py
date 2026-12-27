# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def delete_access_token(access_token):
    """DELETE /4/auth/access_token."""
    return _call(
        "DELETE", "/4/auth/access_token", payload={"access_token": access_token}
    )


def create_access_token(request_token):
    """POST /4/auth/access_token."""
    return _call(
        "POST", "/4/auth/access_token", payload={"request_token": request_token}
    )


def create_request_token(redirect_to=""):
    """POST /4/auth/request_token."""
    return _call("POST", "/4/auth/request_token", payload={"redirect_to": redirect_to})
