# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def create_list(session_id, name, description="", language="en"):
    """POST /3/list."""
    return _call(
        "POST",
        "/3/list",
        params={"session_id": session_id},
        payload={"name": name, "description": description, "language": language},
    )


def delete_list(list_id, session_id):
    """DELETE /3/list/{list_id}."""
    return _call(
        "DELETE", f"/3/list/{_segment(list_id)}", params={"session_id": session_id}
    )


def details(list_id, disable_cache=False, **kwargs):
    """GET /3/list/{list_id}."""
    return _call(
        "GET",
        f"/3/list/{_segment(list_id)}",
        disable_cache=disable_cache,
        params=kwargs,
    )


def add_movie(list_id, session_id, media_id):
    """POST /3/list/{list_id}/add_item."""
    return _call(
        "POST",
        f"/3/list/{_segment(list_id)}/add_item",
        params={"session_id": session_id},
        payload={"media_id": media_id},
    )


def clear_list(list_id, session_id, confirm="true"):
    """POST /3/list/{list_id}/clear."""
    return _call(
        "POST",
        f"/3/list/{_segment(list_id)}/clear",
        params={"session_id": session_id, "confirm": confirm},
    )


def check_item_status(list_id, disable_cache=False, **kwargs):
    """GET /3/list/{list_id}/item_status."""
    return _call(
        "GET",
        f"/3/list/{_segment(list_id)}/item_status",
        disable_cache=disable_cache,
        params=kwargs,
    )


def remove_movie(list_id, session_id, media_id):
    """POST /3/list/{list_id}/remove_item."""
    return _call(
        "POST",
        f"/3/list/{_segment(list_id)}/remove_item",
        params={"session_id": session_id},
        payload={"media_id": media_id},
    )
