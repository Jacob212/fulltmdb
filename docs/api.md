# Generated API reference

Use these methods on either `TMDB` or `AsyncTMDB`. Await each async call. Methods return Python dictionaries or lists. See [migration notes](migration.md) for the original module interface.

The policy column describes the required credentials. All methods need an application token at client construction. Only public reads can be retried or cached. `app` always bypasses both. `session` requires a v3 session. `session_or_guest` accepts either a session or a guest ID. `user` requires a v4 user token. Optional policies use the respective credential when present.

## Coverage

| Version | Operations | Sync | Async |
| --- | ---: | ---: | ---: |
| v3 | 152 | 152 | 152 |
| v4 | 21 | 21 | 21 |

Both clients cover 173 reviewed operations from 174 inventory entries. The offline dispatch suite exercises every generated method against mock HTTP. These counts describe code generation, not successful live calls.

- Excluded `POST /` — Documentation placeholder without responses

## Groups

[accounts](#accounts) · [authentication](#authentication) · [certifications](#certifications) · [changes](#changes) · [collections](#collections) · [companies](#companies) · [configuration](#configuration) · [credits](#credits) · [discover](#discover) · [episode_groups](#episode_groups) · [episodes](#episodes) · [find](#find) · [genres](#genres) · [guests](#guests) · [keywords](#keywords) · [lists](#lists) · [movies](#movies) · [networks](#networks) · [people](#people) · [providers](#providers) · [reviews](#reviews) · [search](#search) · [seasons](#seasons) · [trending](#trending) · [tv](#tv) · [v4.accounts](#v4accounts) · [v4.auth](#v4auth) · [v4.lists](#v4lists)

## accounts

### accounts.add_to_watchlist

```python
accounts.add_to_watchlist(account_id: int, session_id: str | None = None, *, media_type: Literal["movie", "tv"], media_id: int, watchlist: bool) -> dict[str, Any]
```

`POST /3/account/{account_id}/watchlist` · `session`

Legacy function · `fulltmdb.v3.accounts.add_to_watchlist`

### accounts.created_lists

```python
accounts.created_lists(account_id: int, session_id: str | None = None, *, page: int | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/lists` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.created_lists`

### accounts.details

```python
accounts.details(account_id: int, session_id: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.details`

### accounts.favorite_movies

```python
accounts.favorite_movies(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/favorite/movies` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.favorite_movies`

### accounts.favorite_tv_shows

```python
accounts.favorite_tv_shows(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/favorite/tv` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.favorite_tv_shows`

### accounts.mark_as_favorite

```python
accounts.mark_as_favorite(account_id: int, session_id: str | None = None, *, media_type: Literal["movie", "tv"], media_id: int, favorite: bool) -> dict[str, Any]
```

`POST /3/account/{account_id}/favorite` · `session`

Legacy function · `fulltmdb.v3.accounts.mark_as_favorite`

### accounts.movie_watchlist

```python
accounts.movie_watchlist(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/watchlist/movies` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.movie_watchlist`

### accounts.rated_movies

```python
accounts.rated_movies(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/rated/movies` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.rated_movies`

### accounts.rated_tv

```python
accounts.rated_tv(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/rated/tv` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.rated_tv`

### accounts.rated_tv_episodes

```python
accounts.rated_tv_episodes(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/rated/tv/episodes` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.rated_tv_episodes`

### accounts.tv_show_watchlist

```python
accounts.tv_show_watchlist(account_id: int, session_id: str | None = None, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/account/{account_id}/watchlist/tv` · `optional_session`

Legacy function · `fulltmdb.v3.accounts.tv_show_watchlist`


## authentication

### authentication.create_guest_session

```python
authentication.create_guest_session() -> dict[str, Any]
```

`GET /3/authentication/guest_session/new` · `app`

Legacy function · `fulltmdb.v3.authentication.create_guest_session`

### authentication.create_request_token

```python
authentication.create_request_token() -> dict[str, Any]
```

`GET /3/authentication/token/new` · `app`

Legacy function · `fulltmdb.v3.authentication.create_request_token`

### authentication.create_session

```python
authentication.create_session(*, request_token: str) -> dict[str, Any]
```

`POST /3/authentication/session/new` · `app`

Legacy function · `fulltmdb.v3.authentication.create_session`

### authentication.create_session_login

```python
authentication.create_session_login(*, username: str, password: str, request_token: str) -> dict[str, Any]
```

`POST /3/authentication/token/validate_with_login` · `app`

Legacy function · `fulltmdb.v3.authentication.create_session_login`

### authentication.create_session_v4

```python
authentication.create_session_v4(*, access_token: str) -> dict[str, Any]
```

`POST /3/authentication/session/convert/4` · `app`

Legacy function · `fulltmdb.v3.authentication.create_session_v4`

### authentication.delete_session

```python
authentication.delete_session(*, session_id: str) -> dict[str, Any]
```

`DELETE /3/authentication/session` · `app`

Legacy function · `fulltmdb.v3.authentication.delete_session`

### authentication.validate_key

```python
authentication.validate_key() -> dict[str, Any]
```

`GET /3/authentication` · `app`


## certifications

### certifications.movie

```python
certifications.movie(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/certification/movie/list` · `public`

Legacy function · `fulltmdb.v3.certifications.movie`

### certifications.tv

```python
certifications.tv(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/certification/tv/list` · `public`

Legacy function · `fulltmdb.v3.certifications.tv`


## changes

### changes.movie

```python
changes.movie(*, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/movie/changes` · `public`

Legacy function · `fulltmdb.v3.changes.movie`

### changes.person

```python
changes.person(*, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/person/changes` · `public`

Legacy function · `fulltmdb.v3.changes.person`

### changes.tv

```python
changes.tv(*, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/tv/changes` · `public`

Legacy function · `fulltmdb.v3.changes.tv`


## collections

### collections.details

```python
collections.details(collection_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/collection/{collection_id}` · `public`

Legacy function · `fulltmdb.v3.collections.details`

### collections.images

```python
collections.images(collection_id: int, *, disable_cache: bool = False, include_image_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/collection/{collection_id}/images` · `public`

Legacy function · `fulltmdb.v3.collections.images`

### collections.translations

```python
collections.translations(collection_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/collection/{collection_id}/translations` · `public`

Legacy function · `fulltmdb.v3.collections.translations`


## companies

### companies.alternative_names

```python
companies.alternative_names(company_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/company/{company_id}/alternative_names` · `public`

Legacy function · `fulltmdb.v3.companies.alternative_names`

### companies.details

```python
companies.details(company_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/company/{company_id}` · `public`

Legacy function · `fulltmdb.v3.companies.details`

### companies.images

```python
companies.images(company_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/company/{company_id}/images` · `public`

Legacy function · `fulltmdb.v3.companies.images`


## configuration

### configuration.api

```python
configuration.api(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/configuration` · `public`

Legacy function · `fulltmdb.v3.configuration.api`

### configuration.countries

```python
configuration.countries(*, disable_cache: bool = False, language: str | None = None) -> list[Any]
```

`GET /3/configuration/countries` · `public`

Legacy function · `fulltmdb.v3.configuration.countries`

### configuration.jobs

```python
configuration.jobs(*, disable_cache: bool = False) -> list[Any]
```

`GET /3/configuration/jobs` · `public`

Legacy function · `fulltmdb.v3.configuration.jobs`

### configuration.languages

```python
configuration.languages(*, disable_cache: bool = False) -> list[Any]
```

`GET /3/configuration/languages` · `public`

Legacy function · `fulltmdb.v3.configuration.languages`

### configuration.primary_translations

```python
configuration.primary_translations(*, disable_cache: bool = False) -> list[Any]
```

`GET /3/configuration/primary_translations` · `public`

Legacy function · `fulltmdb.v3.configuration.primary_translations`

### configuration.timezones

```python
configuration.timezones(*, disable_cache: bool = False) -> list[Any]
```

`GET /3/configuration/timezones` · `public`

Legacy function · `fulltmdb.v3.configuration.timezones`


## credits

### credits.details

```python
credits.details(credit_id: str, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/credit/{credit_id}` · `public`

Legacy function · `fulltmdb.v3.credits.details`


## discover

### discover.movie

```python
discover.movie(*, disable_cache: bool = False, certification: str | None = None, certification_gte: str | None = None, certification_lte: str | None = None, certification_country: str | None = None, include_adult: bool | None = None, include_video: bool | None = None, language: str | None = None, page: int | None = None, primary_release_year: int | None = None, primary_release_date_gte: str | None = None, primary_release_date_lte: str | None = None, region: str | None = None, release_date_gte: str | None = None, release_date_lte: str | None = None, sort_by: str | None = None, vote_average_gte: float | None = None, vote_average_lte: float | None = None, vote_count_gte: float | None = None, vote_count_lte: float | None = None, watch_region: str | None = None, with_cast: str | None = None, with_companies: str | None = None, with_crew: str | None = None, with_genres: str | None = None, with_keywords: str | None = None, with_origin_country: str | None = None, with_original_language: str | None = None, with_people: str | None = None, with_release_type: int | None = None, with_runtime_gte: int | None = None, with_runtime_lte: int | None = None, with_watch_monetization_types: str | None = None, with_watch_providers: str | None = None, without_companies: str | None = None, without_genres: str | None = None, without_keywords: str | None = None, without_watch_providers: str | None = None, year: int | None = None) -> dict[str, Any]
```

`GET /3/discover/movie` · `public`

Legacy function · `fulltmdb.v3.discover.movie`

### discover.tv

```python
discover.tv(*, disable_cache: bool = False, air_date_gte: str | None = None, air_date_lte: str | None = None, first_air_date_year: int | None = None, first_air_date_gte: str | None = None, first_air_date_lte: str | None = None, include_adult: bool | None = None, include_null_first_air_dates: bool | None = None, language: str | None = None, page: int | None = None, screened_theatrically: bool | None = None, sort_by: str | None = None, timezone: str | None = None, vote_average_gte: float | None = None, vote_average_lte: float | None = None, vote_count_gte: float | None = None, vote_count_lte: float | None = None, watch_region: str | None = None, with_companies: str | None = None, with_genres: str | None = None, with_keywords: str | None = None, with_networks: int | None = None, with_origin_country: str | None = None, with_original_language: str | None = None, with_runtime_gte: int | None = None, with_runtime_lte: int | None = None, with_status: str | None = None, with_watch_monetization_types: str | None = None, with_watch_providers: str | None = None, without_companies: str | None = None, without_genres: str | None = None, without_keywords: str | None = None, without_watch_providers: str | None = None, with_type: str | None = None) -> dict[str, Any]
```

`GET /3/discover/tv` · `public`

Legacy function · `fulltmdb.v3.discover.tv`


## episode_groups

### episode_groups.details

```python
episode_groups.details(tv_episode_group_id: str, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/episode_group/{tv_episode_group_id}` · `public`

Legacy function · `fulltmdb.v3.episode_groups.details`


## episodes

### episodes.account_states

```python
episodes.account_states(series_id: int, season_number: int, episode_number: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/account_states` · `session_or_guest`

Legacy function · `fulltmdb.v3.episodes.account_states`

### episodes.changes

```python
episodes.changes(episode_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/episode/{episode_id}/changes` · `public`

Legacy function · `fulltmdb.v3.episodes.changes`

### episodes.credits

```python
episodes.credits(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/credits` · `public`

Legacy function · `fulltmdb.v3.episodes.credits`

### episodes.delete_rating

```python
episodes.delete_rating(series_id: int, season_number: int, episode_number: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`DELETE /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.episodes.delete_rating`

### episodes.details

```python
episodes.details(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False, append_to_response: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}` · `public`

Legacy function · `fulltmdb.v3.episodes.details`

### episodes.external_ids

```python
episodes.external_ids(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/external_ids` · `public`

Legacy function · `fulltmdb.v3.episodes.external_ids`

### episodes.images

```python
episodes.images(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False, include_image_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/images` · `public`

Legacy function · `fulltmdb.v3.episodes.images`

### episodes.rate_episode

```python
episodes.rate_episode(series_id: int, season_number: int, episode_number: int, session_id: str | None = None, *, value: float, guest_session_id: str | None = None) -> dict[str, Any]
```

`POST /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.episodes.rate_episode`

### episodes.translations

```python
episodes.translations(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/translations` · `public`

Legacy function · `fulltmdb.v3.episodes.translations`

### episodes.videos

```python
episodes.videos(series_id: int, season_number: int, episode_number: int, *, disable_cache: bool = False, include_video_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/episode/{episode_number}/videos` · `public`

Legacy function · `fulltmdb.v3.episodes.videos`


## find

### find.id

```python
find.id(external_id: str, external_source: str, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/find/{external_id}` · `public`

Legacy function · `fulltmdb.v3.find.id`


## genres

### genres.movie

```python
genres.movie(*, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/genre/movie/list` · `public`

Legacy function · `fulltmdb.v3.genres.movie`

### genres.tv

```python
genres.tv(*, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/genre/tv/list` · `public`

Legacy function · `fulltmdb.v3.genres.tv`


## guests

### guests.rated_movies

```python
guests.rated_movies(guest_session_id: str, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/guest_session/{guest_session_id}/rated/movies` · `app`

Legacy function · `fulltmdb.v3.guests.rated_movies`

### guests.rated_tv_episodes

```python
guests.rated_tv_episodes(guest_session_id: str, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/guest_session/{guest_session_id}/rated/tv/episodes` · `app`

Legacy function · `fulltmdb.v3.guests.rated_tv_episodes`

### guests.rated_tv_shows

```python
guests.rated_tv_shows(guest_session_id: str, *, language: str | None = None, page: int | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /3/guest_session/{guest_session_id}/rated/tv` · `app`

Legacy function · `fulltmdb.v3.guests.rated_tv_shows`


## keywords

### keywords.details

```python
keywords.details(keyword_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/keyword/{keyword_id}` · `public`

Legacy function · `fulltmdb.v3.keywords.details`

### keywords.movies

```python
keywords.movies(keyword_id: int, *, disable_cache: bool = False, include_adult: bool | None = None, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/keyword/{keyword_id}/movies` · `public`

Legacy function · `fulltmdb.v3.keywords.movies`


## lists

### lists.add_movie

```python
lists.add_movie(list_id: int, session_id: str | None = None, *, media_id: int) -> dict[str, Any]
```

`POST /3/list/{list_id}/add_item` · `session`

Legacy function · `fulltmdb.v3.lists.add_movie`

### lists.check_item_status

```python
lists.check_item_status(list_id: int, *, language: str | None = None, movie_id: int | None = None) -> dict[str, Any]
```

`GET /3/list/{list_id}/item_status` · `app`

Legacy function · `fulltmdb.v3.lists.check_item_status`

### lists.clear_list

```python
lists.clear_list(list_id: int, session_id: str | None = None, *, confirm: Literal[True]) -> dict[str, Any]
```

`POST /3/list/{list_id}/clear` · `session` · **Requires confirm=True**

Legacy function · `fulltmdb.v3.lists.clear_list`

### lists.create_list

```python
lists.create_list(session_id: str | None = None, *, name: str, description: str | None = None, language: str | None = None) -> dict[str, Any]
```

`POST /3/list` · `session`

Legacy function · `fulltmdb.v3.lists.create_list`

### lists.delete_list

```python
lists.delete_list(list_id: int, session_id: str | None = None, *, confirm: Literal[True]) -> dict[str, Any]
```

`DELETE /3/list/{list_id}` · `session` · **Requires confirm=True**

Legacy function · `fulltmdb.v3.lists.delete_list`

### lists.details

```python
lists.details(list_id: int, *, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/list/{list_id}` · `app`

Legacy function · `fulltmdb.v3.lists.details`

### lists.remove_movie

```python
lists.remove_movie(list_id: int, session_id: str | None = None, *, media_id: int) -> dict[str, Any]
```

`POST /3/list/{list_id}/remove_item` · `session`

Legacy function · `fulltmdb.v3.lists.remove_movie`


## movies

### movies.account_states

```python
movies.account_states(movie_id: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/account_states` · `session_or_guest`

Legacy function · `fulltmdb.v3.movies.account_states`

### movies.alternative_titles

```python
movies.alternative_titles(movie_id: int, *, disable_cache: bool = False, country: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/alternative_titles` · `public`

Legacy function · `fulltmdb.v3.movies.alternative_titles`

### movies.changes

```python
movies.changes(movie_id: int, *, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/changes` · `public`

Legacy function · `fulltmdb.v3.movies.changes`

### movies.credits

```python
movies.credits(movie_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/credits` · `public`

Legacy function · `fulltmdb.v3.movies.credits`

### movies.delete_rating

```python
movies.delete_rating(movie_id: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`DELETE /3/movie/{movie_id}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.movies.delete_rating`

### movies.details

```python
movies.details(movie_id: int, *, disable_cache: bool = False, append_to_response: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}` · `public`

Legacy function · `fulltmdb.v3.movies.details`

### movies.external_ids

```python
movies.external_ids(movie_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/external_ids` · `public`

Legacy function · `fulltmdb.v3.movies.external_ids`

### movies.images

```python
movies.images(movie_id: int, *, disable_cache: bool = False, include_image_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/images` · `public`

Legacy function · `fulltmdb.v3.movies.images`

### movies.keywords

```python
movies.keywords(movie_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/keywords` · `public`

Legacy function · `fulltmdb.v3.movies.keywords`

### movies.latest

```python
movies.latest(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/latest` · `public`

Legacy function · `fulltmdb.v3.movies.latest`

### movies.lists

```python
movies.lists(movie_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/lists` · `public`

Legacy function · `fulltmdb.v3.movies.lists`

### movies.now_playing

```python
movies.now_playing(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, region: str | None = None) -> dict[str, Any]
```

`GET /3/movie/now_playing` · `public`

Legacy function · `fulltmdb.v3.movies.now_playing`

### movies.popular

```python
movies.popular(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, region: str | None = None) -> dict[str, Any]
```

`GET /3/movie/popular` · `public`

Legacy function · `fulltmdb.v3.movies.popular`

### movies.rate_movie

```python
movies.rate_movie(movie_id: int, session_id: str | None = None, *, value: float, guest_session_id: str | None = None) -> dict[str, Any]
```

`POST /3/movie/{movie_id}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.movies.rate_movie`

### movies.recommendations

```python
movies.recommendations(movie_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/recommendations` · `public`

Legacy function · `fulltmdb.v3.movies.recommendations`

### movies.release_dates

```python
movies.release_dates(movie_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/release_dates` · `public`

Legacy function · `fulltmdb.v3.movies.release_dates`

### movies.reviews

```python
movies.reviews(movie_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/reviews` · `public`

Legacy function · `fulltmdb.v3.movies.reviews`

### movies.similar

```python
movies.similar(movie_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/similar` · `public`

Legacy function · `fulltmdb.v3.movies.similar`

### movies.top_rated

```python
movies.top_rated(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, region: str | None = None) -> dict[str, Any]
```

`GET /3/movie/top_rated` · `public`

Legacy function · `fulltmdb.v3.movies.top_rated`

### movies.translations

```python
movies.translations(movie_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/translations` · `public`

Legacy function · `fulltmdb.v3.movies.translations`

### movies.upcoming

```python
movies.upcoming(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, region: str | None = None) -> dict[str, Any]
```

`GET /3/movie/upcoming` · `public`

Legacy function · `fulltmdb.v3.movies.upcoming`

### movies.videos

```python
movies.videos(movie_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/videos` · `public`

Legacy function · `fulltmdb.v3.movies.videos`

### movies.watch_providers

```python
movies.watch_providers(movie_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/movie/{movie_id}/watch/providers` · `public`


## networks

### networks.alternative_names

```python
networks.alternative_names(network_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/network/{network_id}/alternative_names` · `public`

Legacy function · `fulltmdb.v3.networks.alternative_names`

### networks.details

```python
networks.details(network_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/network/{network_id}` · `public`

Legacy function · `fulltmdb.v3.networks.details`

### networks.images

```python
networks.images(network_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/network/{network_id}/images` · `public`

Legacy function · `fulltmdb.v3.networks.images`


## people

### people.changes

```python
people.changes(person_id: int, *, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}/changes` · `public`

Legacy function · `fulltmdb.v3.people.changes`

### people.combined_credits

```python
people.combined_credits(person_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}/combined_credits` · `public`

Legacy function · `fulltmdb.v3.people.combined_credits`

### people.details

```python
people.details(person_id: int, *, disable_cache: bool = False, append_to_response: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}` · `public`

Legacy function · `fulltmdb.v3.people.details`

### people.external_ids

```python
people.external_ids(person_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/person/{person_id}/external_ids` · `public`

Legacy function · `fulltmdb.v3.people.external_ids`

### people.images

```python
people.images(person_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/person/{person_id}/images` · `public`

Legacy function · `fulltmdb.v3.people.images`

### people.latest

```python
people.latest(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/person/latest` · `public`

Legacy function · `fulltmdb.v3.people.latest`

### people.movie_credits

```python
people.movie_credits(person_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}/movie_credits` · `public`

Legacy function · `fulltmdb.v3.people.movie_credits`

### people.popular

```python
people.popular(*, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/person/popular` · `public`

Legacy function · `fulltmdb.v3.people.popular`

### people.tagged_images

```python
people.tagged_images(person_id: int, *, disable_cache: bool = False, page: int | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}/tagged_images` · `public`

Legacy function · `fulltmdb.v3.people.tagged_images`

### people.translations

```python
people.translations(person_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/person/{person_id}/translations` · `public`

Legacy function · `fulltmdb.v3.people.translations`

### people.tv_credits

```python
people.tv_credits(person_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/person/{person_id}/tv_credits` · `public`

Legacy function · `fulltmdb.v3.people.tv_credits`


## providers

### providers.available_regions

```python
providers.available_regions(*, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/watch/providers/regions` · `public`

Legacy function · `fulltmdb.v3.providers.available_regions`

### providers.movie_providers

```python
providers.movie_providers(*, disable_cache: bool = False, language: str | None = None, watch_region: str | None = None) -> dict[str, Any]
```

`GET /3/watch/providers/movie` · `public`

Legacy function · `fulltmdb.v3.providers.movie_providers`

### providers.tv_providers

```python
providers.tv_providers(*, disable_cache: bool = False, language: str | None = None, watch_region: str | None = None) -> dict[str, Any]
```

`GET /3/watch/providers/tv` · `public`

Legacy function · `fulltmdb.v3.providers.tv_providers`


## reviews

### reviews.details

```python
reviews.details(review_id: str, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/review/{review_id}` · `public`

Legacy function · `fulltmdb.v3.reviews.details`


## search

### search.collections

```python
search.collections(query: str, *, disable_cache: bool = False, include_adult: bool | None = None, language: str | None = None, page: int | None = None, region: str | None = None) -> dict[str, Any]
```

`GET /3/search/collection` · `public`

Legacy function · `fulltmdb.v3.search.collections`

### search.companies

```python
search.companies(query: str, *, disable_cache: bool = False, page: int | None = None) -> dict[str, Any]
```

`GET /3/search/company` · `public`

Legacy function · `fulltmdb.v3.search.companies`

### search.keywords

```python
search.keywords(query: str, *, disable_cache: bool = False, page: int | None = None) -> dict[str, Any]
```

`GET /3/search/keyword` · `public`

Legacy function · `fulltmdb.v3.search.keywords`

### search.movies

```python
search.movies(query: str, *, disable_cache: bool = False, include_adult: bool | None = None, language: str | None = None, primary_release_year: str | None = None, page: int | None = None, region: str | None = None, year: str | None = None) -> dict[str, Any]
```

`GET /3/search/movie` · `public`

Legacy function · `fulltmdb.v3.search.movies`

### search.multi

```python
search.multi(query: str, *, disable_cache: bool = False, include_adult: bool | None = None, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/search/multi` · `public`

Legacy function · `fulltmdb.v3.search.multi`

### search.people

```python
search.people(query: str, *, disable_cache: bool = False, include_adult: bool | None = None, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/search/person` · `public`

Legacy function · `fulltmdb.v3.search.people`

### search.tv

```python
search.tv(query: str, *, disable_cache: bool = False, first_air_date_year: int | None = None, include_adult: bool | None = None, language: str | None = None, page: int | None = None, year: int | None = None) -> dict[str, Any]
```

`GET /3/search/tv` · `public`

Legacy function · `fulltmdb.v3.search.tv`


## seasons

### seasons.account_states

```python
seasons.account_states(series_id: int, season_number: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/account_states` · `session_or_guest`

Legacy function · `fulltmdb.v3.seasons.account_states`

### seasons.aggregate_credits

```python
seasons.aggregate_credits(series_id: int, season_number: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/aggregate_credits` · `public`

### seasons.changes

```python
seasons.changes(season_id: int, *, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/tv/season/{season_id}/changes` · `public`

Legacy function · `fulltmdb.v3.seasons.changes`

### seasons.credits

```python
seasons.credits(series_id: int, season_number: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/credits` · `public`

Legacy function · `fulltmdb.v3.seasons.credits`

### seasons.details

```python
seasons.details(series_id: int, season_number: int, *, disable_cache: bool = False, append_to_response: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}` · `public`

Legacy function · `fulltmdb.v3.seasons.details`

### seasons.external_ids

```python
seasons.external_ids(series_id: int, season_number: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/external_ids` · `public`

Legacy function · `fulltmdb.v3.seasons.external_ids`

### seasons.images

```python
seasons.images(series_id: int, season_number: int, *, disable_cache: bool = False, include_image_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/images` · `public`

Legacy function · `fulltmdb.v3.seasons.images`

### seasons.translations

```python
seasons.translations(series_id: int, season_number: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/translations` · `public`

### seasons.videos

```python
seasons.videos(series_id: int, season_number: int, *, disable_cache: bool = False, include_video_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/videos` · `public`

Legacy function · `fulltmdb.v3.seasons.videos`

### seasons.watch_providers

```python
seasons.watch_providers(series_id: int, season_number: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/season/{season_number}/watch/providers` · `public`


## trending

### trending.all

```python
trending.all(time_window: Literal["day", "week"], *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/trending/all/{time_window}` · `public`

Legacy function · `fulltmdb.v3.trending.trending`

### trending.movie

```python
trending.movie(time_window: Literal["day", "week"], *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/trending/movie/{time_window}` · `public`

Legacy function · `fulltmdb.v3.trending.trending`

### trending.person

```python
trending.person(time_window: Literal["day", "week"], *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/trending/person/{time_window}` · `public`

Legacy function · `fulltmdb.v3.trending.trending`

### trending.tv

```python
trending.tv(time_window: Literal["day", "week"], *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/trending/tv/{time_window}` · `public`

Legacy function · `fulltmdb.v3.trending.trending`


## tv

### tv.account_states

```python
tv.account_states(series_id: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/account_states` · `session_or_guest`

Legacy function · `fulltmdb.v3.tv.account_states`

### tv.aggregate_credits

```python
tv.aggregate_credits(series_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/aggregate_credits` · `public`

### tv.airing_today

```python
tv.airing_today(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, timezone: str | None = None) -> dict[str, Any]
```

`GET /3/tv/airing_today` · `public`

Legacy function · `fulltmdb.v3.tv.airing_today`

### tv.alternative_titles

```python
tv.alternative_titles(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/alternative_titles` · `public`

Legacy function · `fulltmdb.v3.tv.alternative_titles`

### tv.changes

```python
tv.changes(series_id: int, *, disable_cache: bool = False, end_date: str | None = None, page: int | None = None, start_date: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/changes` · `public`

Legacy function · `fulltmdb.v3.tv.changes`

### tv.content_ratings

```python
tv.content_ratings(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/content_ratings` · `public`

Legacy function · `fulltmdb.v3.tv.content_ratings`

### tv.credits

```python
tv.credits(series_id: int, *, disable_cache: bool = False, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/credits` · `public`

Legacy function · `fulltmdb.v3.tv.credits`

### tv.delete_rating

```python
tv.delete_rating(series_id: int, session_id: str | None = None, *, guest_session_id: str | None = None) -> dict[str, Any]
```

`DELETE /3/tv/{series_id}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.tv.delete_rating`

### tv.details

```python
tv.details(series_id: int, *, disable_cache: bool = False, append_to_response: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}` · `public`

Legacy function · `fulltmdb.v3.tv.details`

### tv.episode_groups

```python
tv.episode_groups(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/episode_groups` · `public`

Legacy function · `fulltmdb.v3.tv.episode_groups`

### tv.external_ids

```python
tv.external_ids(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/external_ids` · `public`

Legacy function · `fulltmdb.v3.tv.external_ids`

### tv.images

```python
tv.images(series_id: int, *, disable_cache: bool = False, include_image_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/images` · `public`

Legacy function · `fulltmdb.v3.tv.images`

### tv.keywords

```python
tv.keywords(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/keywords` · `public`

Legacy function · `fulltmdb.v3.tv.keywords`

### tv.latest

```python
tv.latest(*, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/latest` · `public`

Legacy function · `fulltmdb.v3.tv.latest`

### tv.lists

```python
tv.lists(series_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/lists` · `public`

### tv.on_the_air

```python
tv.on_the_air(*, disable_cache: bool = False, language: str | None = None, page: int | None = None, timezone: str | None = None) -> dict[str, Any]
```

`GET /3/tv/on_the_air` · `public`

Legacy function · `fulltmdb.v3.tv.on_the_air`

### tv.popular

```python
tv.popular(*, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/popular` · `public`

Legacy function · `fulltmdb.v3.tv.popular`

### tv.rate_tv

```python
tv.rate_tv(series_id: int, session_id: str | None = None, *, value: float, guest_session_id: str | None = None) -> dict[str, Any]
```

`POST /3/tv/{series_id}/rating` · `session_or_guest`

Legacy function · `fulltmdb.v3.tv.rate_movie`

### tv.recommendations

```python
tv.recommendations(series_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/recommendations` · `public`

Legacy function · `fulltmdb.v3.tv.recommendations`

### tv.reviews

```python
tv.reviews(series_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/reviews` · `public`

Legacy function · `fulltmdb.v3.tv.reviews`

### tv.screened_theatrically

```python
tv.screened_theatrically(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/screened_theatrically` · `public`

Legacy function · `fulltmdb.v3.tv.screened_theatrically`

### tv.similar

```python
tv.similar(series_id: int, *, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/similar` · `public`

Legacy function · `fulltmdb.v3.tv.similar`

### tv.top_rated

```python
tv.top_rated(*, disable_cache: bool = False, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /3/tv/top_rated` · `public`

Legacy function · `fulltmdb.v3.tv.top_rated`

### tv.translations

```python
tv.translations(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/translations` · `public`

Legacy function · `fulltmdb.v3.tv.translations`

### tv.videos

```python
tv.videos(series_id: int, *, disable_cache: bool = False, include_video_language: str | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /3/tv/{series_id}/videos` · `public`

Legacy function · `fulltmdb.v3.tv.videos`

### tv.watch_providers

```python
tv.watch_providers(series_id: int, *, disable_cache: bool = False) -> dict[str, Any]
```

`GET /3/tv/{series_id}/watch/providers` · `public`


## v4.accounts

### v4.accounts.favorite_movies

```python
v4.accounts.favorite_movies(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/movie/favorites` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.favorite_movies`

### v4.accounts.favorite_tv

```python
v4.accounts.favorite_tv(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/tv/favorites` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.favorite_tv`

### v4.accounts.lists

```python
v4.accounts.lists(account_object_id: str, *, page: int | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/lists` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.lists`

### v4.accounts.movie_recommendations

```python
v4.accounts.movie_recommendations(account_object_id: str, *, page: int | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/movie/recommendations` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.movie_recommendations`

### v4.accounts.movie_watchlist

```python
v4.accounts.movie_watchlist(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/movie/watchlist` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.movie_watchlist`

### v4.accounts.rated_movies

```python
v4.accounts.rated_movies(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/movie/rated` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.rated_movies`

### v4.accounts.rated_tv

```python
v4.accounts.rated_tv(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/tv/rated` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.rated_tv`

### v4.accounts.tv_recommendations

```python
v4.accounts.tv_recommendations(account_object_id: str, *, page: int | None = None, language: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/tv/recommendations` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.tv_recommendations`

### v4.accounts.tv_watchlist

```python
v4.accounts.tv_watchlist(account_object_id: str, *, page: int | None = None, language: str | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`GET /4/account/{account_object_id}/tv/watchlist` · `optional_user`

Legacy function · `fulltmdb.v4.accounts.tv_watchlist`


## v4.auth

### v4.auth.create_access_token

```python
v4.auth.create_access_token(*, request_token: str) -> dict[str, Any]
```

`POST /4/auth/access_token` · `app`

Legacy function · `fulltmdb.v4.auth.create_access_token`

### v4.auth.create_request_token

```python
v4.auth.create_request_token(*, redirect_to: str | None = None) -> dict[str, Any]
```

`POST /4/auth/request_token` · `app`

Legacy function · `fulltmdb.v4.auth.create_request_token`

### v4.auth.delete_access_token

```python
v4.auth.delete_access_token(*, access_token: str) -> dict[str, Any]
```

`DELETE /4/auth/access_token` · `app`

Legacy function · `fulltmdb.v4.auth.delete_access_token`


## v4.lists

### v4.lists.add_items

```python
v4.lists.add_items(list_id: int, *, items: list[dict[str, Any]]) -> dict[str, Any]
```

`POST /4/list/{list_id}/items` · `user`

Legacy function · `fulltmdb.v4.lists.add_items`

### v4.lists.check_item_status

```python
v4.lists.check_item_status(list_id: int, media_id: int, media_type: str) -> dict[str, Any]
```

`GET /4/list/{list_id}/item_status` · `user`

Legacy function · `fulltmdb.v4.lists.check_item_status`

### v4.lists.clear_list

```python
v4.lists.clear_list(list_id: int, *, confirm: Literal[True]) -> dict[str, Any]
```

`GET /4/list/{list_id}/clear` · `user` · **Requires confirm=True**

Legacy function · `fulltmdb.v4.lists.clear_list`

### v4.lists.create_list

```python
v4.lists.create_list(*, name: str, iso_639_1: str, description: str | None = None, iso_3166_1: str | None = None, public: bool | None = None) -> dict[str, Any]
```

`POST /4/list` · `user`

Legacy function · `fulltmdb.v4.lists.create_list`

### v4.lists.delete_list

```python
v4.lists.delete_list(list_id: int, *, confirm: Literal[True]) -> dict[str, Any]
```

`DELETE /4/list/{list_id}` · `user` · **Requires confirm=True**

Legacy function · `fulltmdb.v4.lists.delete_list`

### v4.lists.details

```python
v4.lists.details(list_id: int, *, language: str | None = None, page: int | None = None) -> dict[str, Any]
```

`GET /4/list/{list_id}` · `optional_user`

Legacy function · `fulltmdb.v4.lists.list`

### v4.lists.remove_items

```python
v4.lists.remove_items(list_id: int, *, items: list[dict[str, Any]]) -> dict[str, Any]
```

`DELETE /4/list/{list_id}/items` · `user`

Legacy function · `fulltmdb.v4.lists.remove_items`

### v4.lists.update_items

```python
v4.lists.update_items(list_id: int, *, items: list[dict[str, Any]]) -> dict[str, Any]
```

`PUT /4/list/{list_id}/items` · `user`

Legacy function · `fulltmdb.v4.lists.update_items`

### v4.lists.update_list

```python
v4.lists.update_list(list_id: int, *, name: str | None = None, description: str | None = None, public: bool | None = None, sort_by: str | None = None) -> dict[str, Any]
```

`PUT /4/list/{list_id}` · `user`

Legacy function · `fulltmdb.v4.lists.update_list`
