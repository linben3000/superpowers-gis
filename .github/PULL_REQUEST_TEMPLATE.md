<!--
Superpowers GIS contributor checklist:
- Target the `master` branch (the only branch in this repository).
- Keep one concern per PR and fill in every section below.
- A human must review the complete proposed diff before submission.
-->

> **This PR MUST target `master`.** There is no `dev` branch in this fork.
>
> Agent-assisted PRs must disclose the model, harness, installed plugins, and
> the human partner's request. A human-authored summary written by the human
> partner is required; an agent writing that section will get the PR closed.

## Who is submitting this PR? (required)

| Field | Value |
|-------|-------|
| Your model + version (or "hand-written") | |
| Harness + version | |
| All plugins installed | |
| Human partner who reviewed this diff | |

What your human partner asked you to do, in their words:
<!-- As close to verbatim as you can get. If you wrote this PR by hand with no agent, say so. -->

## Human-authored summary (required, under 200 words)
<!-- Written by your human partner in their own words: why this PR exists and what they checked before approving it. -->

## What problem are you trying to solve?
<!-- Describe the specific problem you hit: what you were doing, what failed, and the resulting user experience. "Improving" something is not a problem statement. -->

## What does this PR change?
<!-- 1-3 sentences. What, not why. -->

## Scope: does this belong in Superpowers GIS?
<!-- This repo is a GIS-focused skills library plus host runtime/manifest compatibility layer.
     - GIS skills, GIS routing, and host bootstrap/manifest wiring belong here.
     - Project-specific configs, personal workflows, or upstream Superpowers workflow skills do not.
     - Internal plugin IDs/names (`superpowers`) and the `superpowers:` namespace are unchanged unless a separate rename decision explicitly authorizes it. -->

## What alternatives did you consider?
<!-- Other approaches you tried or rejected, and why. -->

## Existing PRs
- [ ] I reviewed open AND closed PRs for duplicates or prior art
- Related PRs: <!-- #number, #number, or "none found" -->

## Gate results
- [ ] `bash tests/opencode/run-tests.sh`
- [ ] `bash tests/hooks/test-session-start.sh`
- [ ] `node --test tests/pi/test-pi-extension.mjs`
- [ ] `py -3 -m pytest tests/hermes/test_bootstrap.py tests/hermes/test_plugin.py -q`
- [ ] Manifest / packaging checks (`tests/kimi`, `tests/codex`, `tests/devin`, `tests/antigravity`)
- [ ] `bash tests/skill-layout/test-no-dev-files-in-skills.sh` and `bash tests/skill-size/test-skill-size.sh`
- [ ] `python tests/static/test-gis-contract.py`
<!-- Full command list: docs/testing.md. GitHub Actions runs the same default gate. -->

## Environments tested

| Harness | Harness version | Model | GIS prompt / result |
|---------|-----------------|-------|---------------------|
|         |                 |       |                     |

## New harness support (required if this PR adds a new host)
<!-- A real integration loads the `using-superpowers` bootstrap at session start
     and applies `skills/using-superpowers/references/gis-routing.md`.

     ACCEPTANCE TEST: Open a clean session in the new harness and send exactly:

         Help me clip this GeoTIFF by a shapefile

     A working integration invokes the `using-superpowers` bootstrap and routes
     to a GIS skill (typically `gdal` or `geopandas`) before taking action.
     Paste the complete transcript below.

     Not real integrations: manually copying skill files, at-runtime `npx skills`
     shims, per-session opt-in, or sessions where no GIS skill auto-triggers. -->

<details>
<summary>Clean-session transcript for "Help me clip this GeoTIFF by a shapefile"</summary>

```
paste the complete transcript here
```

</details>

## Skill or routing changes
- [ ] `SKILL.md` frontmatter `name` matches its directory, description explains when to trigger, and file is under 20,000 bytes
- [ ] Relative Markdown links in changed skills resolve to existing files
- [ ] GIS routing rules in `skills/using-superpowers/references/gis-routing.md` stay consistent with the skill catalog
- [ ] Evidence included (static check + live session or eval results) for behavior-shaping wording changes

## Human review
- [ ] A human has reviewed the COMPLETE proposed diff before submission

<!-- STOP. Do not submit if this checkbox is unchecked or required sections are blank. -->
