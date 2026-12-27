# fulltmdb
A wrapper for The Movie Database API v3 and v4 that only uses the read access token (not api key).

![](https://github.com/Jacob212/fulltmdb/workflows/Build/badge.svg)

## Installation

Use the package manager [pip](https://pip.pypa.io/en/stable/) to install fulltmdb.

```bash
pip install fulltmdb
```

## Read Access Token

To use this package you will need a read access token from The Movie Database. To get one, follow these steps:

1) Create an account on [TMDB](https://www.themoviedb.org/account/signup)
2) Then you can request an api key form [here](https://www.themoviedb.org/settings/api/request)
3) Once your request as been aproved you can go to [here](https://www.themoviedb.org/settings/api) and copy the read access token at the bottom.

## Basic Usage

```python
from fulltmdb import Setup, movies

Setup.set_read_access_token('YOUR_READ_ACCESS_TOKEN')
Setup.set_cache(3600)#Set the cache expire time. If you don't want to cache then remove this line.

result = movies.popular()
#returns a dictionary object with page, results, total_results and total_pages as keys.
```

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

Please make sure to update tests as appropriate.

## OpenAPI development preview

This branch targets Python 3.11+ and exposes four operations through both
`TMDB` and `AsyncTMDB`. The published 0.3.0 package does not include these clients.
Existing module functions remain separate. In particular the old v4 functions
still have the missing cache argument bug. Use the new client for the pilot.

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

After installing development dependencies, generation and tests use only local files.

```sh
python -m pip install -r requirements.txt
python -m tools.codegen generate
python -m tools.codegen check
python -m pytest
python -m build
```

The default suite uses HTTPX mock transports and disables network sockets.
The historical `test/v3` suite can overwrite ratings, favorites and watchlists.
It is excluded from normal pytest discovery and guarded by
`FULLTMDB_ALLOW_LIVE_WRITES`. Leave it disabled. The signature baseline in
`tests/legacy.json` comes from all 162 endpoint functions in the 0.3.0 wheel.

### Review a spec update

1. Download the [v3](https://developer.themoviedb.org/openapi/tmdb-api.json)
   and [v4](https://developer.themoviedb.org/v4/openapi/tmdb-api.json) files outside
   the repo. Check the changes before updating SHA-256 pins in `specs/lock.json`.
2. Run `python -m tools.codegen snapshot /path/to/v3.json /path/to/v4.json`.
   This verifies both hashes and produces `specs/operations.json` with 174 route
   records in the current baseline. V4 POST / is a documentation placeholder.
   Only the four entries in `specs/pilot.toml` retain request metadata.
3. Review changes to method names, credentials and body overrides. The favorite
   body types come from the reviewed example because the schema says RAW_BODY.
   List clearing is a destructive GET. Keep its explicit confirmation check.
4. Regenerate, review the Python diff, update independent request fixtures and
   run the checks above. Commit the inventory, pins and generated client together.
   Never edit `fulltmdb/_generated.py` directly.

The generator supports the subset of OpenAPI used by this pilot. Four operations
are generated out of 173 candidates. The inventory is not a live verification
of any route. Automatic upstream updates and broader coverage are future work.
