# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(keyword_id, disable_cache=False):
    """GET /3/keyword/{keyword_id}."""
    return _call(
        "GET",
        f"/3/keyword/{_segment(keyword_id)}",
        disable_cache=disable_cache,
        public=True,
    )


def movies(keyword_id, disable_cache=False, **kwargs):
    """GET /3/keyword/{keyword_id}/movies."""
    return _call(
        "GET",
        f"/3/keyword/{_segment(keyword_id)}/movies",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
