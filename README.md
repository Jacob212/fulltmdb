# fulltmdb

Python clients for The Movie Database API v3 and v4. The development branch
provides 173 generated operations for both synchronous and asynchronous use,
plus compatibility adapters for the 162 functions in version 0.3.0.

[API reference and coverage](docs/api.md) · [Migration and authentication](docs/migration.md) · [Maintainer guide](docs/maintenance.md)

## Installation

This is a development preview for Python 3.11+. From this checkout, run
`uv pip install .`. The published 0.3.0 distribution lacks the new clients.
Set `TMDB_READ_ACCESS_TOKEN` to your application read token from
[TMDB settings](https://www.themoviedb.org/settings/api).

## Browser login

Run `uv run fulltmdb auth login` to open TMDB in your browser. The CLI uses
`TMDB_READ_ACCESS_TOKEN` or prompts privately for the application token.
Approve access on TMDB, then return to the terminal and press Enter.

```sh
uv run fulltmdb auth status
uv run fulltmdb auth logout
```

For a fresh v3 session ID to copy into a GitHub Actions environment secret,
run this in a private terminal instead of the saved login flow.

```sh
uv run fulltmdb auth login --no-store --show-session
```

This prints the session ID once and skips local storage. Protect it like a
password. See [session storage and revocation](docs/migration.md#cli-sessions).

## Quick start

```python
import os
from fulltmdb import TMDB, AsyncTMDB

token = os.environ["TMDB_READ_ACCESS_TOKEN"]
with TMDB(token) as client:
    movie = client.movies.details(550, language="en-US")
    page = client.search.movies("Alien", page=2, include_adult=False)

async def movie_details(movie_id):
    async with AsyncTMDB(token) as client:
        return await client.movies.details(movie_id)
```

| Method on either client | Required authorization and effects |
| --- | --- |
| `movies.details(movie_id)` | App read token |
| `search.movies(query)` | App read token |
| `accounts.mark_as_favorite(account_id, session_id, media_type=..., media_id=..., favorite=...)` | Changes an account favorite using a v3 session and the app token |
| `v4.lists.clear_list(list_id, confirm=True)` | **Permanently removes every item** using the separate constructor argument `user_token`. Never use for a read test. |

### Runtime settings

Both clients accept the same options. Await the endpoint methods on `AsyncTMDB`.
Each client owns its HTTP connection pool. Use a context manager or call
`close()` or `await aclose()`. A supplied HTTPX transport is closed with the client.
The built-in transport connects directly. Supply a configured transport for proxies.

```python
from fulltmdb import TMDB, RateLimitError, TMDBError

with TMDB(token, cache=True, cache_ttl=600, cache_size=128,
          timeout=15, max_retries=2) as client:
    try:
        first = client.movies.details(550)
        cached = client.movies.details(550)
        fresh = client.movies.details(550, disable_cache=True)
        client.clear_cache()
    except RateLimitError as exc:
        print("Retry delay in seconds", exc.retry_after)
    except TMDBError as exc:
        print("HTTP and TMDB codes", exc.status_code, exc.tmdb_code)
```

- **Credentials** — Supply an app read token as `access_token`. A v3 favorite
  write also needs `session_id`, passed to the constructor or supplied per call.
  A per-call string takes precedence. V4 list clearing requires `user_token`
  and never falls back to the app token. Supply already authorized credentials.
  HTTPX's client request log omits the session ID. The wire URL still contains
  it, so protect custom transport and proxy logs.
- **Caching** — Off by default. When enabled, each client keeps up to 128
  public results in memory for 3600 seconds by default. Reads return independent
  copies. Bypass skips both lookup and storage. Appended responses, account
  writes and list clearing always bypass caching and retries.
- **Retries** — Public reads retry transport errors and HTTP 429, 502, 503
  and 504 twice by default, with randomized exponential backoff. Set
  `max_retries` from 0 to 5. Retry-After takes precedence. Delays over
  30 seconds surface immediately as errors. The default HTTPX timeout is
  15 seconds per phase per attempt. Pass an `httpx.Timeout` for finer control.
- **Errors** — Catch `AuthenticationError` for missing or rejected credentials,
  `RateLimitError` for 429, `TransportError` (including `RequestTimeout`) for
  network failures, or `ResponseError` for other unsuccessful or malformed
  responses. All inherit from `TMDBError`. Error metadata is optional. A
  successful 204 returns an empty dictionary.

These settings apply to the generated clients. Legacy `Setup` settings remain separate.

### Develop offline

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and use
Python 3.11 or newer. The first sync creates `.venv` and installs the development
group from `uv.lock`. Run the following from the checkout without activating it.

```sh
uv sync --locked
uv run --locked python -m tools.codegen generate
uv run --locked python -m tools.codegen check
uv run --locked ty check
uv run --locked python -m pytest
uv build --no-sources
```

Use `uv add --dev` for development tools and commit dependency changes with
the updated `uv.lock`. The wheel only requires the runtime dependencies.
After syncing, use `uv run --locked --offline` for offline checks.

The default suite mocks HTTPX and Requests and disables network sockets.
The historical `test/v3` suite can overwrite ratings, favorites and watchlists.
It is excluded from normal pytest discovery and guarded by
`FULLTMDB_ALLOW_LIVE_WRITES`. Leave it disabled. The signature baseline in
`tests/legacy.json` comes from all 162 endpoint functions in the 0.3.0 wheel.

### Maintaining endpoint coverage

The weekly update workflow compares TMDB documents with pinned snapshots and
proposes compatible changes for review after merge. See the [maintainer guide](docs/maintenance.md)
for the offline generation process, manual overrides and outstanding route verification.

See the [release guide](docs/releasing.md) for dry runs, Trusted Publishing and release approvals.

This product uses the TMDB API but is not endorsed or certified by TMDB.
Follow [TMDB attribution requirements](https://developer.themoviedb.org/docs/faq)
and credit JustWatch when displaying watch-provider data.
