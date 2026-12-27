# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def latest(disable_cache=False, **kwargs):
    """GET /3/movie/latest."""
    return _call(
        "GET",
        "/3/movie/latest",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def now_playing(disable_cache=False, **kwargs):
    """GET /3/movie/now_playing."""
    return _call(
        "GET",
        "/3/movie/now_playing",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def popular(disable_cache=False, **kwargs):
    """GET /3/movie/popular."""
    return _call(
        "GET",
        "/3/movie/popular",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def top_rated(disable_cache=False, **kwargs):
    """GET /3/movie/top_rated."""
    return _call(
        "GET",
        "/3/movie/top_rated",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def upcoming(disable_cache=False, **kwargs):
    """GET /3/movie/upcoming."""
    return _call(
        "GET",
        "/3/movie/upcoming",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def details(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def account_states(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/account_states."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/account_states",
        disable_cache=disable_cache,
        params=kwargs,
    )


def alternative_titles(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/alternative_titles."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/alternative_titles",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def changes(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/changes."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def credits(movie_id, disable_cache=False):
    """GET /3/movie/{movie_id}/credits."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/credits",
        disable_cache=disable_cache,
        public=True,
    )


def external_ids(movie_id, disable_cache=False):
    """GET /3/movie/{movie_id}/external_ids."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/external_ids",
        disable_cache=disable_cache,
        public=True,
    )


def images(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/images."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/images",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def keywords(movie_id, disable_cache=False):
    """GET /3/movie/{movie_id}/keywords."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/keywords",
        disable_cache=disable_cache,
        public=True,
    )


def lists(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/lists."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/lists",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def delete_rating(movie_id, **kwargs):
    """DELETE /3/movie/{movie_id}/rating."""
    return _call("DELETE", f"/3/movie/{_segment(movie_id)}/rating", params=kwargs)


def rate_movie(movie_id, rating, **kwargs):
    """POST /3/movie/{movie_id}/rating."""
    return _call(
        "POST",
        f"/3/movie/{_segment(movie_id)}/rating",
        params=kwargs,
        payload={"value": rating},
    )


def recommendations(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/recommendations."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/recommendations",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def release_dates(movie_id, disable_cache=False):
    """GET /3/movie/{movie_id}/release_dates."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/release_dates",
        disable_cache=disable_cache,
        public=True,
    )


def reviews(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/reviews."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/reviews",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def similar(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/similar."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/similar",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def translations(movie_id, disable_cache=False):
    """GET /3/movie/{movie_id}/translations."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/translations",
        disable_cache=disable_cache,
        public=True,
    )


def videos(movie_id, disable_cache=False, **kwargs):
    """GET /3/movie/{movie_id}/videos."""
    return _call(
        "GET",
        f"/3/movie/{_segment(movie_id)}/videos",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
