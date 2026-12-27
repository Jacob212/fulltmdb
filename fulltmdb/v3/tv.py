# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def airing_today(disable_cache=False, **kwargs):
    """GET /3/tv/airing_today."""
    return _call(
        "GET",
        "/3/tv/airing_today",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def latest(disable_cache=False, **kwargs):
    """GET /3/tv/latest."""
    return _call(
        "GET", "/3/tv/latest", disable_cache=disable_cache, public=True, params=kwargs
    )


def on_the_air(disable_cache=False, **kwargs):
    """GET /3/tv/on_the_air."""
    return _call(
        "GET",
        "/3/tv/on_the_air",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def popular(disable_cache=False, **kwargs):
    """GET /3/tv/popular."""
    return _call(
        "GET", "/3/tv/popular", disable_cache=disable_cache, public=True, params=kwargs
    )


def top_rated(disable_cache=False, **kwargs):
    """GET /3/tv/top_rated."""
    return _call(
        "GET",
        "/3/tv/top_rated",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def details(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def account_states(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/account_states."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/account_states",
        disable_cache=disable_cache,
        params=kwargs,
    )


def alternative_titles(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/alternative_titles."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/alternative_titles",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def changes(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/changes."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def content_ratings(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/content_ratings."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/content_ratings",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def credits(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/credits."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def episode_groups(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/episode_groups."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/episode_groups",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def external_ids(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/external_ids."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/external_ids",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def images(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/images."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/images",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def keywords(tv_id, disable_cache=False):
    """GET /3/tv/{series_id}/keywords."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/keywords",
        disable_cache=disable_cache,
        public=True,
    )


def delete_rating(tv_id, **kwargs):
    """DELETE /3/tv/{series_id}/rating."""
    return _call("DELETE", f"/3/tv/{_segment(tv_id)}/rating", params=kwargs)


def rate_movie(tv_id, rating, **kwargs):
    """POST /3/tv/{series_id}/rating."""
    return _call(
        "POST",
        f"/3/tv/{_segment(tv_id)}/rating",
        params=kwargs,
        payload={"value": rating},
    )


def recommendations(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/recommendations."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/recommendations",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def reviews(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/reviews."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/reviews",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def screened_theatrically(tv_id, disable_cache=False):
    """GET /3/tv/{series_id}/screened_theatrically."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/screened_theatrically",
        disable_cache=disable_cache,
        public=True,
    )


def similar(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/similar."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/similar",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def translations(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/translations."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/translations",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def videos(tv_id, disable_cache=False, **kwargs):
    """GET /3/tv/{series_id}/videos."""
    return _call(
        "GET",
        f"/3/tv/{_segment(tv_id)}/videos",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
