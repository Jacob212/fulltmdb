"""Explicit read-only checks against an installed wheel. Print no response data."""

import argparse
import asyncio
import os
import sys

from fulltmdb import TMDB, Accounts, AsyncTMDB, movies


def check(name, valid):
    if not valid:
        raise ValueError(name)
    print(f"PASS {name}", flush=True)


async def public_reads(token):
    with TMDB(token, max_retries=0) as client:
        check(
            "v3 application authentication",
            client.authentication.validate_key().get("success") is True,
        )
        check("movie details", client.movies.details(550).get("id") == 550)
        check("TV details", client.tv.details(1399).get("id") == 1399)
        check("configuration array", isinstance(client.configuration.languages(), list))
        check("watch providers", "results" in client.movies.watch_providers(550))
        page = client.discover.movie(vote_average_gte=7.5, vote_count_gte=500)
        check(
            "dotted discovery filters",
            bool(page.get("results"))
            and all(movie["vote_average"] >= 7.5 for movie in page["results"]),
        )
    check("legacy movie details", movies.details(550).get("id") == 550)
    async with AsyncTMDB(token, max_retries=0) as client:
        check(
            "async search", bool((await client.search.movies("Alien")).get("results"))
        )
        check(
            "async trending", bool((await client.trending.movie("day")).get("results"))
        )
        check("v4 public list", (await client.v4.lists.details(1)).get("id") == 1)


def account_reads(token):
    session = os.getenv("SESSION_ID")
    if not session:
        print("SKIP v3 account comparison requires SESSION_ID")
        return
    account_id = Accounts.details(session).get("id")
    check("legacy session-only account", type(account_id) is int and account_id > 0)
    expected = os.getenv("ACCOUNT_ID")
    if expected:
        check("configured account matches", str(account_id) == expected)
    with TMDB(token, session_id=session, max_retries=0) as client:
        check(
            "v3 account routes agree",
            client.accounts.details(account_id).get("id") == account_id,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--account", action="store_true")
    args = parser.parse_args()
    token = os.getenv("TMDB_READ_ACCESS_TOKEN")
    if not token:
        sys.exit("Missing GitHub Actions secret TMDB_READ_ACCESS_TOKEN")
    try:
        if args.account:
            account_reads(token)
        else:
            asyncio.run(public_reads(token))
    except Exception as exc:  # noqa: BLE001 - prevent leaking credential-bearing exceptions
        # Transport exception strings may include a session-bearing URL.
        status = getattr(exc, "status_code", None)
        sys.exit(f"Read check failed: {type(exc).__name__}, HTTP {status}")


if __name__ == "__main__":
    main()
