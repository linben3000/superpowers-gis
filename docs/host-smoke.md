# Host Smoke Results (2026-12-25)

Environment: Windows, Git Bash, Node 22, Python 3.11, Claude Code CLI 2.1.101 installed; `opencode` 1.19.6 and DeepSeek Harness `0.3.0-rc.4` installed into isolated prefixes for smoke; the remaining host CLIs were installed under `D:\program\agent\bin`. Outbound Anthropic API requests fail with `ECONNREFUSED`; the DeepSeek API key used for headless execution is invalid, so live LLM routing sessions could not be completed.

| Priority | Host | Check | Result | Notes |
|---|---|---|---|---|
| 1 | OpenCode | `bash tests/opencode/run-tests.sh` (plugin loading, bootstrap caching, session bootstrap, hook registration, 25-skills registration) | PASS | Plugin loaded by Node harness. |
| 1 | OpenCode | real `opencode 1.19.6 serve` with isolated `OPENCODE_CONFIG_DIR` + `GET /api/skill` | PASS | All 25 skills discovered (`using-superpowers`, `gdal`, `geopandas`, `postgis`, `geoserver-admin`, `maplibre-docs`, ...), 0 deleted skills, no plugin errors in server logs. Live LLM session still pending (no reachable model provider). |
| 2 | Claude Code | `claude plugin validate .` | PASS | Found and fixed a preexisting upstream schema error: root `description` is unrecognized by Claude Code 2.1.101; moved it to `metadata.description`. |
| 2 | Claude Code | `claude -p "Reply with exactly OK." --plugin-dir . --output-format json --no-session-persistence` | PARTIAL | Plugin/hook startup produced no stderr errors; API call failed with `ECONNREFUSED` (network restriction, not a plugin error). |
| 3 | Codex | `bash tests/codex/test-marketplace-manifest.sh` + `bash tests/codex/test-package-codex-plugin.sh` | PASS | Package test ran with local `jq`/`zip`/`shasum`/`python3` shims (not committed). No real `codex` CLI on PATH. |
| 3 | Kimi | `bash tests/kimi/test-plugin-manifest.sh` | PASS | Manifest/entry skill checks only; no `kimi` CLI on PATH. |
| 3 | Muse | static check of `.muse-plugin/plugin.json` (`capabilities.skills[].path`, hook command) | PASS | 25/25 skill paths and `hooks/session-start` exist; no `muse` CLI on PATH. |
| 4 | Pi | `node --test tests/pi/test-pi-extension.mjs` | PASS | 8/8 extension/bootstrap tests; no `pi` CLI on PATH. |
| 4 | Hermes | `py -3 -m pytest tests/hermes/test_bootstrap.py tests/hermes/test_plugin.py -q` | PASS | 28/28 bootstrap/plugin tests; no `hermes` CLI on PATH. |
| 5 | Antigravity | `bash tests/antigravity/test-plugin-manifest.sh` | PASS | `agy` CLI validation skipped (`agy` not installed). |
| 5 | Devin | `bash tests/devin/test-devin-plugin.sh` | PASS | Manifest/skill-name checks; no `devin` CLI on PATH. |
| 5 | Gemini | static check of `gemini-extension.json` + `GEMINI.md` includes | PASS | No `gemini` CLI on PATH. |
| 5 | DeepSeek Harness | `dsh --profile web --dump-default-config` after installing `.deepseek-plugin` | PASS | Bundle layer loads under `0.3.0-rc.4`; `dsh web` returns HTTP 200. Headless routing reaches the API and fails only with the configured invalid-key 401. |

## Remaining live-session checks
Run in an environment with network access and the target host CLI installed:
1. OpenCode: list and load `using-superpowers` and `gdal` in a fresh session.
2. Claude Code: `claude -p "Use gdal to clip a GeoTIFF..." --plugin-dir .` and confirm the `using-superpowers` bootstrap is injected once and `gdal` is selected.
3. Codex / Kimi / Muse: install from local manifest/marketplace and verify skill discovery.
4. Pi / Hermes: verify single bootstrap injection in a real session.
5. Antigravity / Devin / Gemini: verify skill discovery and no startup errors.
6. DeepSeek Harness: install `.deepseek-plugin` into a clean profile and confirm the bootstrap and GIS skill catalog in a valid-key headless session.

Rule-level GIS routing checks (10 GIS prompts + 2 non-GIS negative controls) are recorded in `docs/gis-routing-smoke.md`.
