# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(review_id, disable_cache=False):
    """GET /3/review/{review_id}."""
    return _call(
        "GET",
        f"/3/review/{_segment(review_id)}",
        disable_cache=disable_cache,
        public=True,
    )
