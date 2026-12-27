# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(group_id, disable_cache=False, **kwargs):
    """GET /3/tv/episode_group/{tv_episode_group_id}."""
    return _call(
        "GET",
        f"/3/tv/episode_group/{_segment(group_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
