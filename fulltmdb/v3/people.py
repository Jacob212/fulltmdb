# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def latest(disable_cache=False, **kwargs):
    """GET /3/person/latest."""
    return _call(
        "GET",
        "/3/person/latest",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def popular(disable_cache=False, **kwargs):
    """GET /3/person/popular."""
    return _call(
        "GET",
        "/3/person/popular",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def details(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def changes(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/changes."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/changes",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def combined_credits(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/combined_credits."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/combined_credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def external_ids(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/external_ids."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/external_ids",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def images(person_id, disable_cache=False):
    """GET /3/person/{person_id}/images."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/images",
        disable_cache=disable_cache,
        public=True,
    )


def movie_credits(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/movie_credits."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/movie_credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tagged_images(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/tagged_images."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/tagged_images",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def translations(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/translations."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/translations",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )


def tv_credits(person_id, disable_cache=False, **kwargs):
    """GET /3/person/{person_id}/tv_credits."""
    return _call(
        "GET",
        f"/3/person/{_segment(person_id)}/tv_credits",
        disable_cache=disable_cache,
        public=True,
        params=kwargs,
    )
