# Branch policy

This repo uses a simple trunk-based flow. `main` is the only shared top-level branch.
All work branches should live under a user namespace.

## Branches

- `main`: stable branch. Keep it releasable.
- `user/<username>/feat/<short-name>`: new user-facing behavior.
- `user/<username>/fix/<short-name>`: bug fixes.
- `user/<username>/docs/<short-name>`: documentation-only changes.
- `user/<username>/chore/<short-name>`: packaging, tooling, cleanup, or repo maintenance.
- `user/<username>/release/<version>`: release prep when PyPI publishing needs a short freeze.
- `user/<username>/hotfix/<short-name>`: urgent fixes after there are real published releases.

Examples:

```text
user/aditya/feat/local-queue
user/aditya/chore/pypi-package-setup
user/aditya/release/0.1.0
user/aditya/hotfix/package-metadata
```

## Rules for `main`

- Changes should land through pull requests.
- Require at least one approving review before merge.
- Resolve conversations before merge.
- Keep history linear.
- Do not force-push or delete `main`.
- Require CI once the workflow exists on GitHub.
- Require the `Branch name` check to keep PR branches under `user/<username>/<type>/<short-name>`.

## Merge style

Prefer squash merges for small feature branches. Use a normal merge only when the branch history is intentionally useful.

## Release tags

Use signed or annotated tags for published versions when `tokenq` starts releasing to PyPI:

```bash
git tag -a v0.1.0 -m "tokenq 0.1.0"
git push origin v0.1.0
```
