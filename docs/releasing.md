# Releasing Superpowers GIS

This fork releases from `master` only. There is no `dev`/`main` two-branch flow
and no external marketplace repository to bump: `.claude-plugin/marketplace.json`
and the other host manifests live in this repository.

## Versioning

Superpowers GIS uses semver `MAJOR.MINOR.PATCH` and annotated tags `vX.Y.Z`.

- **Patch:** fixes and skill tuning that does not change how you use the skills.
- **Minor:** new GIS skills, new host support, or new behavior.
- **Major:** breaking changes to skills, routing, or host runtime compatibility.

Internal plugin IDs/names and the `superpowers:` namespace stay `superpowers`
unless a separate internal-rename decision is made (Phase 8). Display naming is
`Superpowers GIS`.

## Before you start

1. Check `git status` and `git log --oneline -10`; confirm no open release PR or tag for `X.Y.Z`.
2. Run the default gate first (see [testing.md](testing.md)) so the release branch is green before bumping.

## 1. Version bump

`.version-bump.json` declares the 12 version-bearing files (host manifests,
marketplaces, `package.json`, `gemini-extension.json`, `.hermes-plugin/plugin.yaml`).

```bash
./scripts/bump-version.sh --check     # current versions, flags drift
./scripts/bump-version.sh X.Y.Z       # bump every declared file, then audit
```

The script requires `jq` and `yq`. It does not update the two OpenCode version
pin examples; update `#vOLD` to `#vX.Y.Z` in `.opencode/INSTALL.md` and
`docs/README.opencode.md` by hand. Review the audit output (the OpenCode pins
are always listed as undeclared, which is expected).

Commit the bump before packaging: `tests/codex/test-package-codex-plugin.sh`
packages from `HEAD`.

## 2. Release notes

`RELEASE-NOTES.md` is historical upstream content and is not rewritten for
fork releases. Write the release notes for `vX.Y.Z` directly in the GitHub
Release body, grouped by GIS skill area or host:

- Lead with the biggest user-visible change.
- One bullet per change, stating what works now and what was broken before.
- Note any host smoke or default-gate results, and call out environment-limited checks honestly.

## 3. Test

Run the full default gate from [testing.md](testing.md), plus optional
host-specific checks when the CLI is installed:

```bash
bash tests/opencode/run-tests.sh
bash tests/hooks/test-session-start.sh
node --test tests/pi/test-pi-extension.mjs
py -3 -m pytest tests/hermes/test_bootstrap.py tests/hermes/test_plugin.py -q
bash tests/kimi/test-plugin-manifest.sh
bash tests/codex/test-marketplace-manifest.sh
bash tests/codex/test-package-codex-plugin.sh
bash tests/devin/test-devin-plugin.sh
bash tests/antigravity/test-plugin-manifest.sh
bash tests/skill-layout/test-no-dev-files-in-skills.sh
bash tests/skill-size/test-skill-size.sh
python tests/static/test-gis-contract.py
claude plugin validate .        # when Claude Code CLI is available
```

`tests/codex/test-package-codex-plugin.sh` needs `jq`, `zip`, `unzip`,
`shasum`, `tar`, and `gzip`. GitHub Actions runs the default gate on every push
and pull request (`.github/workflows/gate.yml`).

## 4. Tag and GitHub Release

From `master`:

```bash
git tag -a vX.Y.Z -m "Release vX.Y.Z"
git push origin vX.Y.Z
gh release create vX.Y.Z --title "vX.Y.Z" --notes-file <notes-file>
```

## 5. Verify

- `git ls-remote --tags origin vX.Y.Z` shows the tag.
- `gh release view vX.Y.Z` shows the right notes and is marked Latest.
- `./scripts/bump-version.sh --check` reports `X.Y.Z` everywhere.
- `.claude-plugin/marketplace.json` lists `X.Y.Z`.

## Never

- Delete, move, or force-push a tag. If a release is broken, ship a patch release.
- Use a lightweight tag.
- Change internal plugin IDs/namespaces without an explicit decision.
