# Testing Superpowers (GIS-focused fork)

This fork keeps two distinct kinds of tests:

- **`tests/`** — deterministic/static and host-integration checks (manifest wiring, plugin/bootstrap behavior, packaging scripts, utilities).
- **`evals/`** — real coding-agent behavior evals (LLM sessions). These are slower and require external harness/model setup.

## Default gate for this fork (current phase)

Use these as the default gate for GIS-conversion/runtime-manifest changes:

- `bash tests/opencode/run-tests.sh` (5 tests: plugin loading, bootstrap caching, session bootstrap, hook registration, skill registration)
- `node tests/opencode/test-bootstrap-caching.mjs .opencode/plugins/superpowers.js missing` (run with a temporary missing `skills/using-superpowers/SKILL.md`, then restore)
- `bash tests/hooks/test-session-start.sh` (hook JSON protocol)
- `node --test tests/pi/test-pi-extension.mjs`
- `py -3 -m pytest tests/hermes/test_bootstrap.py tests/hermes/test_plugin.py -q`
- `bash tests/kimi/test-plugin-manifest.sh` (when bash is available)
- `bash tests/codex/test-marketplace-manifest.sh` and `bash tests/codex/test-package-codex-plugin.sh` (requires `jq`, `zip`, `unzip`, `shasum`, `tar`, `gzip`)
- `bash tests/antigravity/test-plugin-manifest.sh` (when bash is available; `agy` CLI validation is skipped if not installed)
- `bash tests/devin/test-devin-plugin.sh` (when bash is available)
- `bash tests/skill-layout/test-no-dev-files-in-skills.sh`
- `bash tests/skill-size/test-skill-size.sh` (every `SKILL.md` under 20,000 bytes)
- `bash tests/deepseek/test-plugin.sh` (DeepSeek Harness bundle contract)
- `python tests/static/test-gis-contract.py` (frontmatter, links, manifests, runtime scope, versions)

The same default gate runs automatically in GitHub Actions (`.github/workflows/gate.yml`) on pushes to `master`, pull requests, and manual dispatch.

`tests/static/test-gis-contract.py` checks:

- every `skills/*/SKILL.md` has valid frontmatter with `name` and `description`, `name` matches its directory, is unique, and size is under 20,000 bytes
- relative Markdown links in `skills/*/SKILL.md` resolve to existing files
- `.muse-plugin/plugin.json` `capabilities.skills[].path` entries exist and cover all skills
- `.kimi-plugin/plugin.json` `sessionStart.skill` exists
- `.devin-plugin/plugin.json` skill names exist
- `.deepseek-plugin/package.json` and `cordis.patch.yml` describe a valid DSH bundle
- current runtime/manifest/install-doc scope contains no deleted workflow skill names or upstream-repo URLs
- install addresses point to `linben3000/superpowers-gis`, README install commands match the Claude/Cursor plugin name, and OpenCode `#vX.Y.Z` pins match `package.json`
- tracked text files are valid UTF-8 with no `U+FFFD` replacement characters or corrupted ASCII question-mark dash/arrow markers
- all files listed in `.version-bump.json` agree with `package.json` version

Optional host-specific validation when the corresponding CLI is installed:

- `claude plugin validate .`
- live host smoke sessions per `docs/host-smoke.md`

See `docs/gis-routing-smoke.md` for the GIS routing rule audit and `docs/host-smoke.md` for recorded host smoke results.

## Legacy / upstream workflow tests (not default gate)

The repository still contains upstream workflow-oriented tests and docs from the pre-GIS fork era. Treat them as **legacy/reference** for this GIS-focused fork unless a task explicitly migrates them.

Examples:
- `tests/claude-code/*` workflow behavior scripts
- `tests/explicit-skill-requests/*`
- `tests/skill-triggering/*` prompts/assertions tied to old workflow skills
- `tests/subagent-driven-dev/*`

If you modify those areas, update the tests deliberately; otherwise do not block GIS runtime/manifest work on them.

## Plugin tests (what exists now)

- `tests/opencode/` — OpenCode plugin/bootstrap behavior (Node + bash integration scripts)
- `tests/pi/` — Pi extension registration/bootstrap behavior
- `tests/hermes/` — Hermes bootstrap/plugin behavior
- `tests/kimi/` — Kimi plugin manifest checks
- `tests/codex/` — Codex marketplace/packaging checks
- `tests/devin/` — Devin manifest checks
- `tests/antigravity/` — Antigravity manifest/description checks
- `tests/deepseek/` — DeepSeek Harness bundle checks
- `tests/brainstorm-server/` — brainstorm server JS tests (legacy feature surface; run only when touching it)

## Skill behavior evals

LLM-behavior evals live in `evals/` (see `evals/README.md`). They are not part of the default static gate in this environment.

When changing skill routing/trigger behavior, prefer adding:

1. static/manifest/bootstrap checks (deterministic)
2. a short manual smoke checklist for target hosts
3. LLM eval scenarios only when the environment/harness is available
