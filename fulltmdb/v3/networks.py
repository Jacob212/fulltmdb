# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(network_id, disable_cache=False):
    """GET /3/network/{network_id}."""
    return _call(
        "GET",
        f"/3/network/{_segment(network_id)}",
        disable_cache=disable_cache,
        public=True,
    )


def alternative_names(network_id, disable_cache=False):
    """GET /3/network/{network_id}/alternative_names."""
    return _call(
        "GET",
        f"/3/network/{_segment(network_id)}/alternative_names",
        disable_cache=disable_cache,
        public=True,
    )


def images(network_id, disable_cache=False):
    """GET /3/network/{network_id}/images."""
    return _call(
        "GET",
        f"/3/network/{_segment(network_id)}/images",
        disable_cache=disable_cache,
        public=True,
    )
