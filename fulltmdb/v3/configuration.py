# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call


def api(disable_cache=False):
    """GET /3/configuration."""
    return _call("GET", "/3/configuration", disable_cache=disable_cache, public=True)


def countries(disable_cache=False):
    """GET /3/configuration/countries."""
    return _call(
        "GET", "/3/configuration/countries", disable_cache=disable_cache, public=True
    )


def jobs(disable_cache=False):
    """GET /3/configuration/jobs."""
    return _call(
        "GET", "/3/configuration/jobs", disable_cache=disable_cache, public=True
    )


def languages(disable_cache=False):
    """GET /3/configuration/languages."""
    return _call(
        "GET", "/3/configuration/languages", disable_cache=disable_cache, public=True
    )


def primary_translations(disable_cache=False):
    """GET /3/configuration/primary_translations."""
    return _call(
        "GET",
        "/3/configuration/primary_translations",
        disable_cache=disable_cache,
        public=True,
    )


def timezones(disable_cache=False):
    """GET /3/configuration/timezones."""
    return _call(
        "GET", "/3/configuration/timezones", disable_cache=disable_cache, public=True
    )
