"""Shared transport rules for the generated pilot. No caching or retries."""

from typing import Any, Self

import httpx


class TMDBError(Exception):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


def require_token(value: str | None, name: str) -> str:
    if not value or not value.strip():
        raise ValueError(f"{name} is required")
    return value


def check_ids(*values: int) -> None:
    if any(type(value) is not int or value <= 0 for value in values):
        raise ValueError("Expected positive integer IDs")


def decode(response: httpx.Response) -> dict[str, Any]:
    status = response.status_code
    if not response.is_success:
        raise TMDBError(f"TMDB returned HTTP {status}", status)
    if status == 204:
        return {}
    try:
        result = response.json()
    except ValueError:
        raise TMDBError("Invalid TMDB JSON", status) from None
    if not isinstance(result, dict) or result.get("success") is False:
        raise TMDBError("Unexpected or unsuccessful TMDB response", status)
    return result


class BaseRuntime:
    def __init__(self, access_token: str, user_token: str | None):
        self._app = require_token(access_token, "access_token")
        self._user = user_token
        self._groups()

    def _groups(self) -> None:
        raise NotImplementedError

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any],
        body: dict[str, Any] | None = None,
        user: bool = False,
    ) -> httpx.Request:
        token = require_token(self._user, "user_token") if user else self._app
        headers = {"Authorization": f"Bearer {token}"}
        if user:
            headers["Cache-Control"] = "no-store"
        return httpx.Request(
            method,
            "https://api.themoviedb.org" + path,
            headers=headers,
            params={k: v for k, v in params.items() if v is not None},
            json=body,
        )


class SyncRuntime(BaseRuntime):
    def __init__(
        self,
        access_token: str,
        *,
        user_token: str | None = None,
        timeout: float = 15,
        transport: httpx.BaseTransport | None = None,
    ):
        super().__init__(access_token, user_token)
        self._http = httpx.Client(timeout=timeout, transport=transport)

    def _send(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]:
        try:
            return decode(self._http.send(self._request(method, path, **kwargs)))
        except httpx.RequestError:
            raise TMDBError("TMDB request failed") from None

    def __enter__(self) -> Self:
        return self

    def close(self) -> None:
        self._http.close()

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncRuntime(BaseRuntime):
    def __init__(
        self,
        access_token: str,
        *,
        user_token: str | None = None,
        timeout: float = 15,
        transport: httpx.AsyncBaseTransport | None = None,
    ):
        super().__init__(access_token, user_token)
        self._http = httpx.AsyncClient(timeout=timeout, transport=transport)

    async def _send(self, method: str, path: str, **kwargs: Any) -> dict[str, Any]:
        try:
            return decode(await self._http.send(self._request(method, path, **kwargs)))
        except httpx.RequestError:
            raise TMDBError("TMDB request failed") from None

    async def __aenter__(self) -> Self:
        return self

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()
