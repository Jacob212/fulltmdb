# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def create_list(access_token, payload):
    """POST /4/list."""
    return _call("POST", "/4/list", bearer=access_token, payload=payload)


def list(list_id, access_token, **kwargs):
    """GET /4/list/{list_id}."""
    return _call(
        "GET", f"/4/list/{_segment(list_id)}", params=kwargs, bearer=access_token
    )


def update_list(access_token, list_id, payload):
    """PUT /4/list/{list_id}."""
    return _call(
        "PUT", f"/4/list/{_segment(list_id)}", bearer=access_token, payload=payload
    )


def clear_list(access_token, list_id):
    """GET /4/list/{list_id}/clear."""
    return _call("GET", f"/4/list/{_segment(list_id)}/clear", bearer=access_token)


def check_item_status(access_token, list_id, **kwargs):
    """GET /4/list/{list_id}/item_status."""
    return _call(
        "GET",
        f"/4/list/{_segment(list_id)}/item_status",
        params=kwargs,
        bearer=access_token,
    )


def remove_items(access_token, list_id, payload):
    """DELETE /4/list/{list_id}/items."""
    return _call(
        "DELETE",
        f"/4/list/{_segment(list_id)}/items",
        bearer=access_token,
        payload=payload,
    )


def add_items(access_token, list_id, payload):
    """POST /4/list/{list_id}/items."""
    return _call(
        "POST",
        f"/4/list/{_segment(list_id)}/items",
        bearer=access_token,
        payload=payload,
    )


def update_items(access_token, list_id, payload):
    """PUT /4/list/{list_id}/items."""
    return _call(
        "PUT",
        f"/4/list/{_segment(list_id)}/items",
        bearer=access_token,
        payload=payload,
    )


def delete_list(access_token, list_id):
    """DELETE /4/list/{list_id}."""
    return _call("DELETE", f"/4/list/{_segment(list_id)}", bearer=access_token)
