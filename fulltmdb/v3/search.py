# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def collections(disable_cache=False, **kwargs):
    """GET /3/search/collection."""
    return _call(
        "GET",
        "/3/search/collection",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def companies(disable_cache=False, **kwargs):
    """GET /3/search/company."""
    return _call(
        "GET",
        "/3/search/company",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def keywords(disable_cache=False, **kwargs):
    """GET /3/search/keyword."""
    return _call(
        "GET",
        "/3/search/keyword",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def movies(disable_cache=False, **kwargs):
    """GET /3/search/movie."""
    return _call(
        "GET",
        "/3/search/movie",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def multi(disable_cache=False, **kwargs):
    """GET /3/search/multi."""
    return _call(
        "GET",
        "/3/search/multi",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def people(disable_cache=False, **kwargs):
    """GET /3/search/person."""
    return _call(
        "GET",
        "/3/search/person",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tv(disable_cache=False, **kwargs):
    """GET /3/search/tv."""
    return _call(
        "GET", "/3/search/tv", disable_cache=disable_cache, public=True, params=kwargs
    )
