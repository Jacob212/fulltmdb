# Releasing fulltmdb

Only a published GitHub Release triggers publication. Pushing a tag alone
does nothing. Both pre-releases and stable releases are public on
PyPI after approval through the same `pypi` environment. Configure the
protections below before the first release. Use a commit containing the new workflow, since older
tags can still contain the legacy uploader.

## One-time configuration

1. Open [GitHub environments](https://github.com/Jacob212/fulltmdb/settings/environments).
   Create `pypi` and enable **Required reviewers**,
   add `Jacob212`, and leave **Prevent self-review** unchecked for a solo
   maintainer. Disable administrator bypass where available. Under **Deployment
   branches and tags**, choose **Selected branches and tags** and add only
   a **Tag** rule with pattern `v*`. Save each protection. Leave secrets empty.
2. In [repository rulesets](https://github.com/Jacob212/fulltmdb/settings/rules),
   protect tags matching `v*` from updates and deletion. Limit creation to
   trusted maintainers if multiple users have write access. Review changes
   to workflows and ensure the default branch requires review as appropriate.
   Keep default Actions permissions read-only. If restricting allowed actions,
   allow actions/checkout, actions/setup-python, actions/upload-artifact,
   actions/download-artifact, astral-sh/setup-uv and pypa/gh-action-pypi-publish.
   Update required status checks if they still refer to the old offline job names.
3. Sign in with 2FA as an owner of the existing
   [PyPI project](https://pypi.org/manage/project/fulltmdb/settings/publishing/).
   Add a GitHub trusted publisher using the table below.

| GitHub publisher field | Value |
| --- | --- |
| Owner | Jacob212 |
| Repository | fulltmdb |
| Workflow filename | pythonpublish.yml |
| Environment | pypi |

Enter the bare filename and always specify the environment. After switching
over, remove unused `PYPI_USERNAME` and `PYPI_PASSWORD` Actions secrets and
revoke any superseded API tokens on PyPI.

## Dry run

PRs and default-branch builds run the shared offline checks. Once the workflow
is on the default branch, **Actions → Publish Python package → Run workflow**
runs those checks on the selected ref, even for development versions. Download
the distributions from the run's Artifacts section. Manual runs skip the
release-only tag and index checks, OIDC exchange, publication and release assets.

## Release checklist

1. Review compatibility changes and live-test results separately. Publishing
   uses no TMDB credentials. For a preview, run `uv version 0.4.0rc1` on a
   release branch, review and commit `pyproject.toml` and `uv.lock`, and merge
   through a reviewed PR. Substitute the desired version throughout.
2. In [Releases](https://github.com/Jacob212/fulltmdb/releases), draft a new
   release. Create tag `v0.4.0rc1` targeting the reviewed default-branch commit.
   Select **Generate release notes** and edit them. Categories follow
   [release.yml](../.github/release.yml). Create and apply relevant PR labels
   before generating notes. Check **Set as a pre-release** for preview versions.
3. Publish the GitHub Release when ready. This makes the release public
   immediately. The environment approval controls package upload. The workflow
   checks tag, version, commit ancestry, pre-release status and version
   availability. It builds one sdist and wheel, checks metadata with Twine,
   and tests the wheel on Python 3.11–3.14.
4. Review the run, commit, artifact and target under **Review deployments**.
   Approve only the `pypi` environment. The PyPA action obtains a short-lived
   token via OIDC and publishes with attestations. A separate job attaches
   those same files to the GitHub Release. Verify the files and provenance on
   the index and compare SHA-256 digests with the GitHub assets.
5. For a stable release, repeat from step 1 with `uv version 0.4.0`, a fresh tag
   `v0.4.0` and the pre-release checkbox **cleared**. Approve `pypi`. Editing
   the preview in place cannot promote its files to a stable version.

Versions must be X.Y.Z with an optional aN, bN or rcN suffix. If publication
fails, inspect the index before retrying. Never replace a published file or
move a tag. If only attachment failed, rerun the failed job while the artifact
is available. For partial uploads, compare hashes and reconcile missing files
before retrying. Use a new version for corrected distributions.

## Correcting a published version

To test a preview explicitly, install its exact version in a clean environment
with `python -m pip install fulltmdb==0.4.0rc1`. Normal pip installs generally
prefer stable releases.

If a release is broken, open [PyPI release management](https://pypi.org/manage/project/fulltmdb/releases/),
choose **Options → Yank** for that version and explain why. Exact pins can
still install a yanked release. Publish a fix under a new version such as
`0.4.0rc2`. Deleting files can break pinned installs and PyPI will still
reject uploads using those filenames.
