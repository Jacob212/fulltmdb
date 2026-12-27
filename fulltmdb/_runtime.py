"""Shared runtime for generated clients."""

import asyncio
import math
import random
import time
from dataclasses import dataclass
from datetime import UTC
from email.utils import parsedate_to_datetime
from typing import Any, Generic, Self, TypeVar
from urllib.parse import quote

import httpx

from ._cache import ReadCache
from ._errors import (
    AuthenticationError,
    RateLimitError,
    RequestTimeout,
    ResponseError,
    TransportError,
)
from ._transport import AsyncSessionTransport, SessionTransport


def require_token(value: object, name: str) -> str:
    if (
        not isinstance(value, str)
        or not value
        or not value.isascii()
        or not value.isprintable()
        or " " in value
    ):
        raise AuthenticationError(f"A valid {name} is required")
    return value


def path_segment(name: str, value: object, numeric: bool) -> str:
    if numeric:
        minimum = 0 if name in ("season_number", "episode_number") else 1
        if type(value) is not int or value < minimum:
            raise ValueError(f"Invalid {name}")
    elif (
        not isinstance(value, str)
        or not value.strip()
        or value in (".", "..")
        or "/" in value
    ):
        raise ValueError(f"Invalid {name}")
    if name == "time_window" and value not in ("day", "week"):
        raise ValueError("Expected day or week")
    return quote(str(value), safe="")


def validate_body(values: dict[str, Any], types: dict[str, str]) -> dict[str, Any]:
    body = {}
    for field, spec in types.items():
        value = values[field]
        if value is None and spec.endswith("?"):
            continue
        kind = spec.rstrip("?")
        if kind == "media" and value not in ("movie", "tv"):
            raise ValueError("Expected movie or tv")
        if kind == "int" and (type(value) is not int or value <= 0):
            raise ValueError(f"Invalid {field}")
        if kind == "bool" and type(value) is not bool:
            raise ValueError(f"Expected boolean {field}")
        if kind == "str" and not isinstance(value, str):
            raise ValueError(f"Expected string {field}")
        if kind == "float" and (
            type(value) not in (int, float) or not 0.5 <= value <= 10 or value % 0.5
        ):
            raise ValueError("Ratings must be half steps from 0.5 to 10")
        if kind == "items":
            if not isinstance(value, list) or not value:
                raise ValueError("Expected a nonempty list of items")
            for item in value:
                if (
                    not isinstance(item, dict)
                    or not {"media_id", "media_type"} <= item.keys()
                ):
                    raise ValueError("Expected media_id and media_type")
                validate_body(item, {"media_id": "int", "media_type": "media"})
        body[field] = value
    if not body and types and "sort_by" in types:
        raise ValueError("Supply at least one list change")
    return body


def retry_after(response: httpx.Response) -> float | None:
    header = response.headers.get("retry-after", "").strip()
    if not header:
        return None
    try:
        if header.isdigit():
            return float(header)
        when = parsedate_to_datetime(header)
        if when.tzinfo is None:
            when = when.replace(tzinfo=UTC)
        return max(0.0, when.timestamp() - time.time())
    except (ValueError, TypeError, OverflowError, OSError):
        return None


def decode(response: httpx.Response) -> Any:
    status = response.status_code
    if status == 204:
        return {}
    try:
        result = response.json()
    except ValueError:
        result = None
    if isinstance(result, list) and response.is_success:
        return result
    if (
        isinstance(result, dict)
        and response.is_success
        and result.get("success") is not False
    ):
        return result
    code = result.get("status_code") if isinstance(result, dict) else None
    error = {
        401: AuthenticationError,
        403: AuthenticationError,
        429: RateLimitError,
    }.get(status, ResponseError)
    raise error(
        f"TMDB request failed or returned invalid data (HTTP {status})",
        status,
        tmdb_code=code if type(code) is int else None,
        retry_after=retry_after(response),
    )


@dataclass
class Call:
    request: httpx.Request
    safe: bool
    cache_key: str | None

    def delay(
        self, attempt: int, retries: int, response: httpx.Response | None
    ) -> float | None:
        if not self.safe or attempt >= retries:
            return None
        if response is not None:
            if response.status_code not in (429, 502, 503, 504):
                return None
            wait = retry_after(response)
            if wait is not None:
                # Surface long server waits instead of retrying too early.
                return wait if wait <= 30 else None
        return random.uniform(0.1, 0.3) * 2**attempt


ClientT = TypeVar("ClientT", httpx.Client, httpx.AsyncClient)


class BaseRuntime(Generic[ClientT]):
    _http: ClientT

    def __init__(
        self,
        access_token: str,
        user_token: str | None,
        session_id: str | None,
        cache: bool,
        cache_ttl: float,
        cache_size: int,
        max_retries: int,
    ):
        self._app = require_token(access_token, "access_token")
        self._user = user_token
        self._session = session_id
        if type(max_retries) is not int or not 0 <= max_retries <= 5:
            raise ValueError("max_retries must be between 0 and 5")
        if (
            not math.isfinite(cache_ttl)
            or cache_ttl <= 0
            or type(cache_size) is not int
            or cache_size < 1
        ):
            raise ValueError("Cache TTL and capacity must be positive")
        self._retries = max_retries
        self._cache = ReadCache(cache_ttl, cache_size) if cache else None
        self._groups()

    def _groups(self) -> None:
        raise NotImplementedError

    def clear_cache(self) -> None:
        if self._cache:
            self._cache.clear()

    def _prepare(
        self,
        method: str,
        path: str,
        *,
        policy: str,
        params: dict[str, Any],
        body: dict[str, Any] | None = None,
        disable_cache: bool = False,
    ) -> Call:
        token = self._app
        query = {k: v for k, v in params.items() if v is not None}
        # HTTPX 0.27 does not apply client timeouts to prebuilt requests.
        extensions: dict[str, Any] = {"timeout": self._http.timeout.as_dict()}
        if policy == "user":
            token = require_token(self._user, "user_token")
        elif policy == "optional_user":
            if self._user is not None:
                token = require_token(self._user, "user_token")
        elif policy in {"session", "optional_session", "session_or_guest"}:
            guest = query.pop("guest_session_id", None)
            if guest is not None:
                if policy != "session_or_guest" or "session_id" in query:
                    raise ValueError("Choose one session type")
                extensions["tmdb_guest"] = require_token(guest, "guest_session_id")
            else:
                session = query.pop("session_id", self._session)
                if session is not None or policy != "optional_session":
                    extensions["tmdb_session"] = require_token(session, "session_id")
        elif policy not in {"app", "public"}:
            raise ValueError("Unknown authentication policy")
        if path.startswith("/3/guest_session/"):
            parts = path.split("/")
            extensions["tmdb_guest_path"] = parts[3]
            parts[3] = "redacted"
            path = "/".join(parts)
        safe = (
            policy == "public"
            and method == "GET"
            and body is None
            and not (
                {
                    "session_id",
                    "guest_session_id",
                    "append_to_response",
                    "access_token",
                    "api_key",
                }
                & query.keys()
            )
        )
        headers = {"Authorization": f"Bearer {token}"}
        if not safe or disable_cache:
            headers["Cache-Control"] = "no-store"
        request = httpx.Request(
            method,
            "https://api.themoviedb.org" + path,
            headers=headers,
            params=dict(sorted(query.items())),
            json=body,
            extensions=extensions,
        )
        key = str(request.url) if safe and self._cache and not disable_cache else None
        return Call(request, safe, key)

    def _cached(self, call: Call) -> Any:
        if self._cache and call.cache_key:
            return self._cache.get(call.cache_key)
        return None

    def _finish(self, call: Call, response: httpx.Response) -> Any:
        result = decode(response)
        directives = response.headers.get("cache-control", "").lower()
        if (
            self._cache
            and call.cache_key
            and response.status_code == 200
            and not any(
                word in directives
                for word in ("private", "no-cache", "no-store", "max-age=0")
            )
        ):
            self._cache.put(call.cache_key, result)
        return result


class SyncRuntime(BaseRuntime[httpx.Client]):
    def __init__(
        self,
        access_token: str,
        *,
        user_token: str | None = None,
        session_id: str | None = None,
        timeout: float | httpx.Timeout = 15,
        cache: bool = False,
        cache_ttl: float = 3600,
        cache_size: int = 128,
        max_retries: int = 2,
        transport: httpx.BaseTransport | None = None,
    ):
        super().__init__(
            access_token,
            user_token,
            session_id,
            cache,
            cache_ttl,
            cache_size,
            max_retries,
        )
        self._http = httpx.Client(
            timeout=timeout,
            transport=SessionTransport(transport or httpx.HTTPTransport()),
        )

    def _send(self, method: str, path: str, **kwargs: Any) -> Any:
        if self._http.is_closed:
            raise RuntimeError("TMDB client is closed")
        call = self._prepare(method, path, **kwargs)
        cached = self._cached(call)
        if cached is not None:
            return cached
        attempt = 0
        while True:
            try:
                response = self._http.send(call.request)
            except httpx.RequestError as exc:
                delay = call.delay(attempt, self._retries, None)
                if delay is None:
                    error = (
                        RequestTimeout
                        if isinstance(exc, httpx.TimeoutException)
                        else TransportError
                    )
                    raise error("TMDB request failed") from None
            else:
                delay = call.delay(attempt, self._retries, response)
                if delay is None:
                    return self._finish(call, response)
            attempt += 1
            time.sleep(delay)

    def __enter__(self) -> Self:
        return self

    def close(self) -> None:
        self.clear_cache()
        self._http.close()

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncRuntime(BaseRuntime[httpx.AsyncClient]):
    def __init__(
        self,
        access_token: str,
        *,
        user_token: str | None = None,
        session_id: str | None = None,
        timeout: float | httpx.Timeout = 15,
        cache: bool = False,
        cache_ttl: float = 3600,
        cache_size: int = 128,
        max_retries: int = 2,
        transport: httpx.AsyncBaseTransport | None = None,
    ):
        super().__init__(
            access_token,
            user_token,
            session_id,
            cache,
            cache_ttl,
            cache_size,
            max_retries,
        )
        self._http = httpx.AsyncClient(
            timeout=timeout,
            transport=AsyncSessionTransport(transport or httpx.AsyncHTTPTransport()),
        )

    async def _send(self, method: str, path: str, **kwargs: Any) -> Any:
        if self._http.is_closed:
            raise RuntimeError("TMDB client is closed")
        call = self._prepare(method, path, **kwargs)
        cached = self._cached(call)
        if cached is not None:
            return cached
        attempt = 0
        while True:
            try:
                response = await self._http.send(call.request)
            except httpx.RequestError as exc:
                delay = call.delay(attempt, self._retries, None)
                if delay is None:
                    error = (
                        RequestTimeout
                        if isinstance(exc, httpx.TimeoutException)
                        else TransportError
                    )
                    raise error("TMDB request failed") from None
            else:
                delay = call.delay(attempt, self._retries, response)
                if delay is None:
                    return self._finish(call, response)
            attempt += 1
            await asyncio.sleep(delay)

    async def __aenter__(self) -> Self:
        return self

    async def aclose(self) -> None:
        self.clear_cache()
        await self._http.aclose()

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()
