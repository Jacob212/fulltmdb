# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def rated_movies(guest_session_id, disable_cache=False, **kwargs):
    """GET /3/guest_session/{guest_session_id}/rated/movies."""
    return _call(
        "GET",
        f"/3/guest_session/{_segment(guest_session_id)}/rated/movies",
        disable_cache=disable_cache,
        params=kwargs,
    )


def rated_tv_shows(guest_session_id, disable_cache=False, **kwargs):
    """GET /3/guest_session/{guest_session_id}/rated/tv."""
    return _call(
        "GET",
        f"/3/guest_session/{_segment(guest_session_id)}/rated/tv",
        disable_cache=disable_cache,
        params=kwargs,
    )


def rated_tv_episodes(guest_session_id, disable_cache=False, **kwargs):
    """GET /3/guest_session/{guest_session_id}/rated/tv/episodes."""
    return _call(
        "GET",
        f"/3/guest_session/{_segment(guest_session_id)}/rated/tv/episodes",
        disable_cache=disable_cache,
        params=kwargs,
    )
