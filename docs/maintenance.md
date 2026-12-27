# Maintaining the generated clients

## Source of truth

- [TMDB v3](https://developer.themoviedb.org/openapi/tmdb-api.json) and
  [v4](https://developer.themoviedb.org/v4/openapi/tmdb-api.json) are pinned
  in `specs/lock.json`. The offline projection in `specs/operations.json`
  contains parameters, operation IDs, security metadata, response shape and
  schema hashes. Request examples supply field names only.
- `specs/routes.json` maps each reviewed verb and path to its Python name,
  authorization and replay policy, legacy function, body types and corrections.
  Add entries deliberately. Only `public` reads can use the cache and retries.
  The 20 request schemas describe RAW_BODY. Check field types and optionality
  against TMDB endpoint documentation when changing these rules.
- `tools/client.py.j2` emits both client variants. `tools/codegen.py` also
  emits the original module adapters using `tests/legacy.json`, and the API
  reference. Change the inputs and regenerate all three outputs together.
- Coverage is computed from HTTP operations. A dynamic legacy trending function
  spans four paths. The v4 Getting Started placeholder has no responses and
  is excluded. The dispatch suite checks the complete inventory against mocks.
  Selected independent fixtures catch wire-format errors. No live coverage
  is implied.

## Reviewed discrepancies

1. Use the documented v3 account ID path in the new client. Retain the older
   session-only /3/account path for the legacy function. Verify that alias
   with an authorized read before release.
2. The v4 list-item PUT template contains list_id but omits the parameter.
   Supply the integer path field and reject a stale override when TMDB adds it.
3. V4 list deletion is listed as DELETE /4/{list_id}. Retain /4/list/{list_id}
   based on 0.3.0 and the implementations in
   [TMDbAPIs](https://github.com/Kometa-Team/TMDbAPIs/blob/master/tmdbapis/api4.py)
   and [tmdbfusion](https://pypi.org/project/tmdbfusion/0.2.0/).
   This is a provisional correction. Confirm with TMDB before production use.
   Never probe both paths or retry a mutation.
4. Several numeric identifiers are marked string on individual endpoints.
   Use consistent integers for movie, person, series, keyword and episode numbers.
   V4 account object IDs, external IDs and opaque review and credit IDs stay strings.
5. V4 list clearing is a GET with destructive effects. Account, guest,
   authentication and list calls always bypass caching and retries.

## Update procedure

Run from a clean branch with development dependencies installed.

```sh
uv run --locked python -m tools.refresh /tmp/tmdb-review --fetch
uv run --locked python -m tools.refresh /tmp/tmdb-review --apply
uv run --locked python -m tools.codegen check
uv run --locked ty check
uv run --locked python -m pytest
uv build --no-sources
```

The first command downloads the two official documents to a staging directory
and writes review.md there. Inspect the raw documents as well as the report.
The second command uses the staged files offline. Optional query additions
and changes outside the normalized contract are eligible for a review PR.
An unchanged feed results in no tracked diff. New or missing endpoints,
schema changes and required parameters stop automatic application. Malformed
inputs and unsupported schema forms fail validation. The parser targets the
TMDB subset of OpenAPI 3.1 and is not a general OpenAPI validator.

For a blocked update, review the diff, amend routes and fixtures, then record
the new SHA-256 hashes in specs/lock.json. Run the following before the checks
above. Never copy tokens from raw examples.

```sh
uv run --locked python -m tools.codegen snapshot /tmp/tmdb-review/v3.json /tmp/tmdb-review/v4.json
uv run --locked python -m tools.codegen generate
```

Review the generated signature diff, security policy, migration notes and
mock expectations. Revert pins, metadata, mappings and outputs together if
an upstream change regresses the package.

The GitHub workflow runs Mondays at 06:27 UTC on the default branch after
merge. It also supports manual dispatch there. Inspect the Actions job summary
on a blocked update. Compatible changes run offline checks and propose a
separate PR. GitHub Actions must have permission to create pull requests.
GitHub may suppress downstream runs on bot-created PRs. Run the normal
matrix before merging. The workflow never merges or publishes.

## Read-only pre-release checks

Apply the `live-test` label to a trusted, same-repository pull request to
request live verification. Adding the label starts the offline matrix. Once
all four versions pass, a single Python 3.14 job waits for approval under
the `tmdb-testing` environment's required reviewer rule. Both the original
actor and anyone rerunning the job must be the repository owner. Forked PRs
and pushes to master do not request live verification.

Review the exact commit in Actions before approving the deployment. The job
builds and installs a wheel locally and runs a fixed set of read-only requests.
It never uploads a distribution. Keep the label for checks on subsequent
owner pushes or remove it to stop future requests. Cancel any pending runs
separately. GitHub evaluates labels from the triggering event.

Once the workflow is on the default branch, the owner can also start a manual
run on a trusted ref from **Actions → TMDB read-only verification**.
The same environment approval applies. No branch allowlist is needed.

In the `tmdb-testing` environment, configure `TMDB_READ_ACCESS_TOKEN` with
the API Read Access Token alone. The Build workflow must explicitly pass
each secret by name to the reusable workflow even when it exists only in the
environment. Keep the matching declarations under `on.workflow_call.secrets`
and the environment on the called job. See [GitHub's guidance](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows).
The approved job checks availability before checkout without logging values. A missing token or rejected request fails
the run. The optional `SESSION_ID` secret enables an additional comparison
between the legacy and current v3 account routes. If set, `ACCOUNT_ID` must
match that session. Use a dedicated test account. Never paste credentials in
issues, PRs or logs. The v4 public list check uses list 1 from the OpenAPI example.

Remove duplicate repository-level credentials after moving them to the environment.
GitHub can otherwise supply repository secrets to jobs outside the environment.

These checks do not exercise ratings, favorites, token creation, logout,
list clearing or deletion. In particular, successful reads do not establish
that the disputed v4 deletion route works. Keep the historical write suite
disabled. Review destructive tests separately against disposable data.
