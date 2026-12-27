# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def movie(disable_cache=False, **kwargs):
    """GET /3/movie/changes."""
    return _call(
        "GET",
        "/3/movie/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def person(disable_cache=False, **kwargs):
    """GET /3/person/changes."""
    return _call(
        "GET",
        "/3/person/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tv(disable_cache=False, **kwargs):
    """GET /3/tv/changes."""
    return _call(
        "GET", "/3/tv/changes", disable_cache=disable_cache, public=True, params=kwargs
    )
