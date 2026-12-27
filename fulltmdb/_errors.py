"""Exceptions never interpolate server bodies, URLs or credentials."""


class TMDBError(Exception):
    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        *,
        tmdb_code: int | None = None,
        retry_after: float | None = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.tmdb_code = tmdb_code
        self.retry_after = retry_after


class AuthenticationError(TMDBError, ValueError):
    """Missing credentials or authorization denied."""


class RateLimitError(TMDBError):
    """TMDB rate limit reached. retry_after is expressed in seconds."""


class TransportError(TMDBError):
    """Request could not be completed."""


class RequestTimeout(TransportError):
    """Connect, write, read or pool timeout."""


class ResponseError(TMDBError):
    """Failed HTTP status, unsuccessful TMDB result or invalid response."""
