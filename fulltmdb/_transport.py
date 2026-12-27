"""Keep v3 session IDs out of HTTPX client's URL logs."""

import httpx


def _wire_request(request: httpx.Request) -> httpx.Request:
    session = request.extensions.pop("tmdb_session", None)
    guest = request.extensions.pop("tmdb_guest", None)
    guest_path = request.extensions.pop("tmdb_guest_path", None)
    if session is not None:
        url = request.url.copy_add_param("session_id", session)
    elif guest is not None:
        url = request.url.copy_add_param("guest_session_id", guest)
    elif guest_path is not None:
        url = request.url.copy_with(
            path=request.url.path.replace("/redacted/", f"/{guest_path}/", 1)
        )
    else:
        return request
    # Only the underlying transport sees the credential-bearing URL.
    return httpx.Request(
        request.method,
        url,
        headers=request.headers,
        content=request.content,
        extensions=request.extensions,
    )


class SessionTransport(httpx.BaseTransport):
    def __init__(self, inner: httpx.BaseTransport):
        self.inner = inner

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        return self.inner.handle_request(_wire_request(request))

    def close(self) -> None:
        self.inner.close()


class AsyncSessionTransport(httpx.AsyncBaseTransport):
    def __init__(self, inner: httpx.AsyncBaseTransport):
        self.inner = inner

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        return await self.inner.handle_async_request(_wire_request(request))

    async def aclose(self) -> None:
        await self.inner.aclose()
