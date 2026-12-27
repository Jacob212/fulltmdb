# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def movie(disable_cache=False, params=None, **kwargs):
    """GET /3/discover/movie."""
    return _call(
        "GET",
        "/3/discover/movie",
        disable_cache=disable_cache,
        public=True,
        params=params if params is not None else kwargs,
    )


def tv(disable_cache=False, params=None, **kwargs):
    """GET /3/discover/tv."""
    return _call(
        "GET",
        "/3/discover/tv",
        disable_cache=disable_cache,
        public=True,
        params=params if params is not None else kwargs,
    )
