"""Compatibility transport for the original module interface."""

import json
import os
from urllib.parse import quote

from requests import Request, request

from ._cache import ReadCache
from ._errors import ResponseError
from ._runtime import require_token

use_json = True
_cache = None
_DEFAULT = object()


class Setup:
    @staticmethod
    def set_read_access_token(access_token):
        os.environ["TMDB_READ_ACCESS_TOKEN"] = access_token
        Setup.clear_cache()

    @staticmethod
    def set_cache(expire_after):
        global _cache
        if hasattr(expire_after, "total_seconds"):
            expire_after = expire_after.total_seconds()
        _cache = ReadCache(
            float("inf") if expire_after in (None, -1) else expire_after, 128
        )

    @staticmethod
    def purge_cache():
        if _cache:
            _cache.purge()

    @staticmethod
    def clear_cache():
        if _cache:
            _cache.clear()

    @staticmethod
    def just_json(option):
        global use_json
        use_json = option


def _segment(value):
    text = str(value)
    if not text or text in (".", "..") or "/" in text:
        raise ValueError("Invalid URL segment")
    return quote(text, safe="")


def _call(
    method,
    path,
    *,
    disable_cache=False,
    public=False,
    bearer=_DEFAULT,
    params=None,
    payload=None,
):
    token = require_token(
        bearer if bearer is not _DEFAULT else os.environ.get("TMDB_READ_ACCESS_TOKEN"),
        "access_token",
    )
    if isinstance(payload, (str, bytes)):
        payload = json.loads(payload)
    url = "https://api.themoviedb.org" + path
    headers = {"authorization": f"Bearer {token}"}
    cache = _cache if public and method == "GET" and not disable_cache else None
    if (
        params
        and {
            "session_id",
            "guest_session_id",
            "api_key",
            "access_token",
            "append_to_response",
        }
        & params.keys()
    ):
        cache = None
    response = None
    if cache:
        key = (token, Request(method, url, params=params).prepare().url)
        response = cache.get(key)
        if response is not None:
            response.from_cache = True
    else:
        headers["Cache-Control"] = "no-store"
    store = False
    if response is None:
        response = request(
            method,
            url,
            headers=headers,
            params=params,
            json=payload,
            timeout=15,
            allow_redirects=False,
        )
        if (
            cache
            and response.status_code == 200
            and not any(
                field in response.headers.get("Cache-Control", "").lower()
                for field in ("private", "no-store", "no-cache", "max-age=0")
            )
        ):
            response.from_cache = False  # ty: ignore[missing-attribute]  # Legacy Requests extension
            store = True
    if not use_json:
        if store and cache is not None:
            cache.put(key, response)
        return response
    status = getattr(response, "status_code", 200)
    if status == 204:
        return {}
    try:
        result = response.json()
    except ValueError:
        raise ResponseError("Invalid TMDB JSON", status) from None
    if not 200 <= status < 300 or (
        isinstance(result, dict) and result.get("success") is False
    ):
        raise ResponseError("TMDB request failed", status)
    if store and cache is not None:
        cache.put(key, response)
    return result
