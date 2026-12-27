# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def trending(media_type, time_window, disable_cache=False):
    """GET /3/trending/{media_type}/{time_window}."""
    return _call(
        "GET",
        f"/3/trending/{_segment(media_type)}/{_segment(time_window)}",
        disable_cache=disable_cache,
        public=True,
    )
