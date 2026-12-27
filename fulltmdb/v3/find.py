# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def id(external_id, disable_cache=False, **kwargs):
    """GET /3/find/{external_id}."""
    return _call(
        "GET",
        f"/3/find/{_segment(external_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
