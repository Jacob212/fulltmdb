# Moving from 0.3.0

Python 3.11 or later is required. All 162 published endpoint functions remain
available at their original module paths, including the capitalized aliases.
Their signatures are checked against the published wheel. New projects should
use one client per credential set and close it when finished.

| Original call | New call on a configured client |
| --- | --- |
| `Movies.details(550)` or `movies.details(550)` | `client.movies.details(550)` |
| `search.movies(query="Alien")` | `client.search.movies("Alien")` |
| `lists.details(42)` | `client.lists.details(42)` |
| `trending.trending("movie", "day")` | `client.trending.movie("day")` |
| `discover.movie(params={"vote_average.gte": 7})` | `client.discover.movie(vote_average_gte=7)` |
| `tv.details(tv_id=12)` | `client.tv.details(series_id=12)` |
| `tv.rate_movie(12, 8, session_id=sid)` | `client.tv.rate_tv(12, session_id=sid, value=8)` |
| `Accounts.details(sid)` | `client.accounts.details(account_id, session_id=sid)` |
| `fulltmdb.v4.lists.list(42, user_token)` | `client.v4.lists.details(42)` with a client user token |

## Differences to review

- The new clients accept explicit keyword arguments. Dots in filter names
  become underscores in Python. Unspecified options use TMDB's defaults.
  Season zero is valid for specials. Rating values range from 0.5 to 10
  in half-point increments.
- Legacy `Setup.just_json(False)` still returns a Requests response without
  decoding it. New methods return decoded dictionaries or lists. Both
  interfaces may raise subclasses of `TMDBError`. Legacy transport errors
  can also raise Requests exceptions.
- Legacy `Setup.set_cache(seconds)` uses a 128-entry memory cache per process.
  Its contents disappear at exit. It no longer patches other Requests clients
  or opens SQLite files. Remove old TMDB-cache.sqlite files from shared folders
  and invalidate exposed sessions if applicable. Legacy configuration remains
  process-wide. Use separate client instances for multiple users.
- Legacy v4 calls now send HTTP requests. **Old list clear and delete calls
  can immediately modify real data.** The original signatures are preserved.
  The new clients require an explicit `confirm=True` on list clear and delete
  in both API versions. Do not use these operations to test credentials.
- For v4 list writes, pass the user token to the client and structured fields
  to the method. The legacy functions still accept a dictionary or serialized
  JSON payload. For item operations supply a nonempty list of objects with
  `media_type` and `media_id`. Include `comment` for comment updates.

## Authentication

Get the application read access token in [TMDB settings](https://www.themoviedb.org/settings/api).
Use the [TMDB authentication documentation](https://developer.themoviedb.org/docs/authentication-application)
to choose the appropriate authorization flow. A request token must be approved
by the user before exchanging it. Do not log tokens or put them in source control.

- **v3** — Create a request token with `client.authentication.create_request_token()`.
  After approval call `client.authentication.create_session(request_token=approved)`.
  Pass the resulting session ID to the client constructor or a session method.
- **Guests** — Use `client.authentication.create_guest_session()` and pass
  `guest_session_id` to a rating or account-state method. Do not pass both
  session types in one call.
- **v4** — Use `client.v4.auth.create_request_token(redirect_to=callback)`.
  After approval exchange with `client.v4.auth.create_access_token(request_token=approved)`.
  Instantiate a client with the resulting `user_token`. V4 account methods take
  the string account object ID. V3 uses numeric account IDs.
- The Python client does not open a browser, manage callbacks or save credentials.
  Protect transport and proxy logs. The legacy interface sends session IDs in URLs.

## CLI sessions

Run `uv run fulltmdb auth login` in your checkout or `fulltmdb auth login`
after installing the package. The CLI requests a temporary v3 token, opens
the official approval page and exchanges it only after you press Enter.
Use `--no-browser` to display the private approval URL instead. The CLI
never saves your application token. Set `TMDB_READ_ACCESS_TOKEN` or use
the hidden terminal prompt each time.

- Saved login writes a plaintext session ID to `~/.fulltmdb/session_id`
  with owner-only file permissions on POSIX. On Windows the user profile's
  access controls apply. The CLI refuses to overwrite an existing session.
- `auth status` checks the saved session using the current-user endpoint
  and displays the numeric account ID. Add `--show-session` to print the
  verified session ID to stdout. No other session is read from the environment.
- `auth logout` revokes the saved session at TMDB and deletes the local file.
  Any service using that same session, including GitHub Actions, will lose access.
  A failed revocation leaves the file in place. Use `auth logout --local-only`
  to forget it without revoking it.
- `auth login --show-session --no-store` creates a separate session for export
  without reading or replacing a saved session. Copy only the session ID into
  the `SESSION_ID` environment secret. The CLI cannot revoke an unsaved ID
  through logout. Manage authorized access in TMDB settings.
  Avoid shared terminal logs and never paste IDs into issues or chat.

[Full generated reference](api.md)
