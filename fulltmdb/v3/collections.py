# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(collection_id, disable_cache=False, **kwargs):
    """GET /3/collection/{collection_id}."""
    return _call(
        "GET",
        f"/3/collection/{_segment(collection_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def images(collection_id, disable_cache=False, **kwargs):
    """GET /3/collection/{collection_id}/images."""
    return _call(
        "GET",
        f"/3/collection/{_segment(collection_id)}/images",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def translations(collection_id, disable_cache=False, **kwargs):
    """GET /3/collection/{collection_id}/translations."""
    return _call(
        "GET",
        f"/3/collection/{_segment(collection_id)}/translations",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
