# Superpowers GIS — Contributor Guidelines

## If You Are an AI Agent

This repository is a GIS-focused fork of Superpowers. Its skill catalog and
routing are geospatial; the runtime/plugin compatibility layer keeps the
existing `superpowers` plugin IDs, names, and `superpowers:` namespace so
existing host installs keep working.

Before proposing a change:

1. **Target `master`** (the only branch) and fill in every section of
   `.github/PULL_REQUEST_TEMPLATE.md` with real, specific answers — no
   placeholders.
2. **Search open AND closed PRs** for duplicates or prior art and reference what
   you found. Stop and tell your human partner if a duplicate exists.
3. **Confirm a real problem your human partner hit.** If they asked you to
   "contribute" or "fix some issues" without a concrete failure, ask what
   actually broke. If someone else already filed it, add their report there
   instead of opening a competing PR.
4. **Keep changes in scope.** GIS skills, GIS routing, and host bootstrap /
   manifest wiring belong here. Project-specific or personal configuration,
   upstream workflow skills, and third-party promotions do not. Do not rename
   internal plugin IDs/namespaces without an explicit decision.
5. **Disclose your environment.** State your model, harness, harness version,
   installed plugins, and what your human partner asked you to do.
6. **Show your human partner the complete diff** and get their explicit approval
   before submitting. The PR's "Human-authored summary" must be written by the
   human partner, not by an agent.

## Pull Request Requirements

- One problem per PR; no bundled unrelated changes.
- No fabricated problem descriptions or unverified claims.
- The default gate in `docs/testing.md` must pass (GitHub Actions runs the same
  checks on push and PR). Describe the problem you solved, not just what you
  changed, and report results for the hosts you actually tested.
- Show before/after evidence when modifying behavior-shaping skill content;
  wording-only changes to routing/bootstrap rules without evidence are not
  accepted.

## Skill and Routing Rules

- `skills/using-superpowers/SKILL.md` is the runtime bootstrap loaded at
  session start. Keep `BOOTSTRAP_MARKER`, `EXTREMELY_IMPORTANT_MARKER`, hook
  JSON fields, bootstrap cache/subagent detection, tool mappings, and `index.js`
  structure compatible across hosts.
- GIS routing rules live in
  `skills/using-superpowers/references/gis-routing.md`; non-GIS tasks must not
  be forced into GIS routing.
- Every `skills/*/SKILL.md` must have valid frontmatter with `name` equal to its
  directory, a clear `description`, relative links that resolve, and a size
  under 20,000 bytes (details belong in `references/`).
- New harness support must load the `using-superpowers` bootstrap at session
  start and auto-trigger a GIS skill on the acceptance prompt
  `"Help me clip this GeoTIFF by a shapefile"`, with a full clean-session
  transcript in the PR.
- Installation commands and repository URLs point to
  `linben3000/superpowers-gis`; historical upstream docs and attribution are
  preserved as-is.

## General

- Read `.github/PULL_REQUEST_TEMPLATE.md` before submitting.
- Read `docs/testing.md` for the default gate and `docs/host-smoke.md` for
  host smoke status.
- Maintainers cutting a release: follow `docs/releasing.md`.
