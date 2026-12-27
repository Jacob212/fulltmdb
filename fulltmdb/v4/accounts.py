# Generated compatibility adapters for fulltmdb 0.3.0.
from ..base import _call, _segment


def lists(account_id, **kwargs):
    """GET /4/account/{account_object_id}/lists."""
    return _call("GET", f"/4/account/{_segment(account_id)}/lists", params=kwargs)


def favorite_movies(account_id, **kwargs):
    """GET /4/account/{account_object_id}/movie/favorites."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/movie/favorites", params=kwargs
    )


def rated_movies(account_id, **kwargs):
    """GET /4/account/{account_object_id}/movie/rated."""
    return _call("GET", f"/4/account/{_segment(account_id)}/movie/rated", params=kwargs)


def movie_recommendations(account_id, **kwargs):
    """GET /4/account/{account_object_id}/movie/recommendations."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/movie/recommendations", params=kwargs
    )


def movie_watchlist(account_id, **kwargs):
    """GET /4/account/{account_object_id}/movie/watchlist."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/movie/watchlist", params=kwargs
    )


def favorite_tv(account_id, **kwargs):
    """GET /4/account/{account_object_id}/tv/favorites."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/tv/favorites", params=kwargs
    )


def rated_tv(account_id, **kwargs):
    """GET /4/account/{account_object_id}/tv/rated."""
    return _call("GET", f"/4/account/{_segment(account_id)}/tv/rated", params=kwargs)


def tv_recommendations(account_id, **kwargs):
    """GET /4/account/{account_object_id}/tv/recommendations."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/tv/recommendations", params=kwargs
    )


def tv_watchlist(account_id, **kwargs):
    """GET /4/account/{account_object_id}/tv/watchlist."""
    return _call(
        "GET", f"/4/account/{_segment(account_id)}/tv/watchlist", params=kwargs
    )
