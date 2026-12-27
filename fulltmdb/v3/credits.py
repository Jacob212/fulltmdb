# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(credit_id, disable_cache=False):
    """GET /3/credit/{credit_id}."""
    return _call(
        "GET",
        f"/3/credit/{_segment(credit_id)}",
        disable_cache=disable_cache,
        public=True,
    )
