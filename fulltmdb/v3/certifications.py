# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def movie(disable_cache=False):
    """GET /3/certification/movie/list."""
    return _call(
        "GET", "/3/certification/movie/list", disable_cache=disable_cache, public=True
    )


def tv(disable_cache=False):
    """GET /3/certification/tv/list."""
    return _call(
        "GET", "/3/certification/tv/list", disable_cache=disable_cache, public=True
    )
