# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def movie_providers(disable_cache=False, **kwargs):
    """GET /3/watch/providers/movie."""
    return _call(
        "GET",
        "/3/watch/providers/movie",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def available_regions(disable_cache=False, **kwargs):
    """GET /3/watch/providers/regions."""
    return _call(
        "GET",
        "/3/watch/providers/regions",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tv_providers(disable_cache=False, **kwargs):
    """GET /3/watch/providers/tv."""
    return _call(
        "GET",
        "/3/watch/providers/tv",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
