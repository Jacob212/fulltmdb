# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def movie(disable_cache=False, **kwargs):
    """GET /3/genre/movie/list."""
    return _call(
        "GET",
        "/3/genre/movie/list",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tv(disable_cache=False, **kwargs):
    """GET /3/genre/tv/list."""
    return _call(
        "GET",
        "/3/genre/tv/list",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
