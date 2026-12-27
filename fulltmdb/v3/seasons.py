# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def changes(season_id, disable_cache=False, **kwargs):
    """GET /3/tv/season/{season_id}/changes."""
    return _call(
        "GET",
        f"/3/tv/season/{_segment(season_id)}/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def details(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def account_states(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/account_states."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/account_states",
        disable_cache=disable_cache,
        params=kwargs,
    )


def credits(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/credits."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def external_ids(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/external_ids."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/external_ids",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def images(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/images."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/images",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def videos(tv_id, season_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/videos."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/videos",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
