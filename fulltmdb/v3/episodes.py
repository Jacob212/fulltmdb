# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def changes(episode_id, disable_cache=False, **kwargs):
    """GET /3/tv/episode/{episode_id}/changes."""
    return _call(
        "GET",
        f"/3/tv/episode/{_segment(episode_id)}/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def details(tv_id, season_number, episode_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def account_states(tv_id, season_number, episode_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/account_states."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/account_states",
        disable_cache=disable_cache,
        params=kwargs,
    )


def credits(tv_id, season_number, episode_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/credits."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def external_ids(tv_id, season_number, episode_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/external_ids."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/external_ids",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def images(tv_id, season_number, episode_number, disable_cache=False):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/images."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/images",
        disable_cache=disable_cache,
        public=True,
    )


def delete_rating(tv_id, season_number, episode_number, **kwargs):
    """DELETE /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating."""
    return _call(
        "DELETE",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/rating",
        params=kwargs,
    )


def rate_episode(tv_id, season_number, episode_number, rating, **kwargs):
    """POST /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating."""
    return _call(
        "POST",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/rating",
        params=kwargs,
        payload={"value": rating},
    )


def translations(tv_id, season_number, episode_number, disable_cache=False):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/translations."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/translations",
        disable_cache=disable_cache,
        public=True,
    )


def videos(tv_id, season_number, episode_number, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/videos."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/season/{_segment(season_number)}/episode/{_segment(episode_number)}/videos",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
