# Testing Superpowers (GIS-focused fork)

This fork keeps two distinct kinds of tests:

- **`tests/`** ? deterministic/static and host-integration checks (manifest wiring, plugin/bootstrap behavior, packaging scripts, utilities).
- **`evals/`** ? real coding-agent behavior evals (LLM sessions). These are slower and require external harness/model setup.

## Default gate for this fork (current phase)

Use these as the default gate for GIS-conversion/runtime-manifest changes:

- `node tests/opencode/test-bootstrap-caching.mjs .opencode/plugins/superpowers.js present`
- `node tests/opencode/test-bootstrap-caching.mjs .opencode/plugins/superpowers.js missing` (run with a temporary missing `skills/using-superpowers/SKILL.md`, then restore)
- `node tests/opencode/test-session-bootstrap.mjs .opencode/plugins/superpowers.js`
- `node --test tests/pi/test-pi-extension.mjs`
- `py -3 -m pytest tests/hermes/test_bootstrap.py tests/hermes/test_plugin.py -q`
- `bash tests/kimi/test-plugin-manifest.sh` (when bash is available)
- `bash tests/codex/test-marketplace-manifest.sh` and `bash tests/codex/test-package-codex-plugin.sh` (when bash is available)
- `bash tests/antigravity/test-plugin-manifest.sh` (when bash is available)
- `bash tests/devin/test-devin-plugin.sh` (when bash is available)

Also run targeted static checks after skill/manifest edits:

- every `skills/*/SKILL.md` has valid frontmatter with `name` and `description`
- every `name` matches its directory name
- `.muse-plugin/plugin.json` skill paths exist on disk
- `.kimi-plugin/plugin.json` `sessionStart.skill` exists

## Legacy / upstream workflow tests (not default gate)

The repository still contains upstream Superpowers workflow-oriented tests and docs (TDD/brainstorming/subagent workflow era). Treat them as **legacy/reference** for this GIS-focused fork unless a task explicitly migrates them.

Examples:
- `tests/claude-code/*` workflow behavior scripts
- `tests/explicit-skill-requests/*`
- `tests/skill-triggering/*` prompts/assertions tied to old workflow skills
- `tests/subagent-driven-dev/*`

If you modify those areas, update the tests deliberately; otherwise do not block GIS runtime/manifest work on them.

## Plugin tests (what exists now)

- `tests/opencode/` ? OpenCode plugin/bootstrap behavior (Node + bash integration scripts)
- `tests/pi/` ? Pi extension registration/bootstrap behavior
- `tests/hermes/` ? Hermes bootstrap/plugin behavior
- `tests/kimi/` ? Kimi plugin manifest checks
- `tests/codex/` ? Codex marketplace/packaging checks
- `tests/devin/` ? Devin manifest checks
- `tests/antigravity/` ? Antigravity manifest/description checks
- `tests/brainstorm-server/` ? brainstorm server JS tests (legacy feature surface; run only when touching it)

## Skill behavior evals

LLM-behavior evals live in `evals/` (see `evals/README.md`). They are not part of the default static gate in this environment.

When changing skill routing/trigger behavior, prefer adding:

1. static/manifest/bootstrap checks (deterministic)
2. a short manual smoke checklist for target hosts
3. LLM eval scenarios only when the environment/harness is available
