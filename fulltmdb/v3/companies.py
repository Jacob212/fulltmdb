# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def details(company_id, disable_cache=False):
    """GET /3/company/{company_id}."""
    return _call(
        "GET",
        f"/3/company/{_segment(company_id)}",
        disable_cache=disable_cache,
        public=True,
    )


def alternative_names(company_id, disable_cache=False):
    """GET /3/company/{company_id}/alternative_names."""
    return _call(
        "GET",
        f"/3/company/{_segment(company_id)}/alternative_names",
        disable_cache=disable_cache,
        public=True,
    )


def images(company_id, disable_cache=False):
    """GET /3/company/{company_id}/images."""
    return _call(
        "GET",
        f"/3/company/{_segment(company_id)}/images",
        disable_cache=disable_cache,
        public=True,
    )
