# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(session_id, disable_cache=False):
    """GET /3/account."""
    return _call(
        "GET",
        "/3/account",
        disable_cache=disable_cache,
        params={"session_id": session_id},
    )


def mark_as_favorite(account_id, session_id, media_type, media_id, favorite):
    """POST /3/account/{account_id}/favorite."""
    return _call(
        "POST",
        f"/3/account/{_segment(account_id)}/favorite",
        params={"session_id": session_id},
        payload={"media_type": media_type, "media_id": media_id, "favorite": favorite},
    )


def favorite_movies(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/favorite/movies."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/favorite/movies",
        disable_cache=disable_cache,
        params=kwargs,
    )


def favorite_tv_shows(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/favorite/tv."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/favorite/tv",
        disable_cache=disable_cache,
        params=kwargs,
    )


def created_lists(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/lists."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/lists",
        disable_cache=disable_cache,
        params=kwargs,
    )


def rated_movies(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/rated/movies."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/rated/movies",
        disable_cache=disable_cache,
        params=kwargs,
    )


def rated_tv(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/rated/tv."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/rated/tv",
        disable_cache=disable_cache,
        params=kwargs,
    )


def rated_tv_episodes(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/rated/tv/episodes."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/rated/tv/episodes",
        disable_cache=disable_cache,
        params=kwargs,
    )


def add_to_watchlist(account_id, session_id, media_type, media_id, watchlist):
    """POST /3/account/{account_id}/watchlist."""
    return _call(
        "POST",
        f"/3/account/{_segment(account_id)}/watchlist",
        params={"session_id": session_id},
        payload={
            "media_type": media_type,
            "media_id": media_id,
            "watchlist": watchlist,
        },
    )


def movie_watchlist(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/watchlist/movies."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/watchlist/movies",
        disable_cache=disable_cache,
        params=kwargs,
    )


def tv_show_watchlist(account_id, disable_cache=False, **kwargs):
    """GET /3/account/{account_id}/watchlist/tv."""
    return _call(
        "GET",
        f"/3/account/{_segment(account_id)}/watchlist/tv",
        disable_cache=disable_cache,
        params=kwargs,
    )
