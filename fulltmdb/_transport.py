"""Keep v3 session IDs out of HTTPX client's URL logs."""

import httpx


def _wire_request(request: httpx.Request) -> httpx.Request:
    session = request.extensions.pop("tmdb_session", None)
    if session is None:
        return request
    # Only the underlying transport sees the credential-bearing URL.
    return httpx.Request(
        request.method,
        request.url.copy_add_param("session_id", session),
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
