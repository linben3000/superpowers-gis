#!/usr/bin/env python3
"""Static contract checks for the Superpowers GIS fork.

Covers skill frontmatter/links/size, host manifest skill references,
deleted-skill/URL scope, and version consistency. Run from anywhere:

    python tests/static/test-gis-contract.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_SIZE_LIMIT = 20000

DELETED_SKILLS = {
    "agent-browser",
    "awesome-gis",
    "darwin-skill",
    "find-skills",
    "geonode-guide",
    "geo-database",
    "sample-skill",
    "som-tsp-solver",
    "brainstorming",
    "brainstorm-server",
    "subagent-driven-development",
    "writing-plans",
    "executing-plans",
    "test-driven-development",
    "systematic-debugging",
    "dispatching-parallel-agents",
    "using-git-worktrees",
    "finishing-a-development-branch",
    "receiving-code-review",
    "requesting-code-review",
    "verification-before-completion",
    "writing-skills",
}

# Current runtime, manifest, and install-doc surface. Historical docs
# (docs/plans/**, docs/superpowers/**, RELEASE-NOTES.md, docs/releasing.md,
# AGENTS.md), legacy tests, and upstream attribution are intentionally excluded.
RUNTIME_FILES = [
    "README.md",
    "GEMINI.md",
    "index.js",
    "package.json",
    "gemini-extension.json",
    ".opencode/INSTALL.md",
    ".opencode/plugins/superpowers.js",
    ".pi/extensions/superpowers.ts",
    ".hermes-plugin/__init__.py",
    ".hermes-plugin/plugin.yaml",
    "docs/README.opencode.md",
    "docs/README.kimi.md",
    "docs/testing.md",
    "docs/porting-to-a-new-harness.md",
    "docs/host-smoke.md",
    "docs/gis-routing-smoke.md",
    "hooks/run-hook.cmd",
]
RUNTIME_GLOBS = [
    ".claude-plugin/*.json",
    ".agents/plugins/*.json",
    ".antigravity-plugin/*.json",
    ".codex-plugin/*.json",
    ".cursor-plugin/*.json",
    ".devin-plugin/*.json",
    ".kimi-plugin/*.json",
    ".muse-plugin/*.json",
]

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def load_json(path: Path) -> dict:
    return json.loads(read_text(path))


def check_skills() -> list[str]:
    skill_root = ROOT / "skills"
    skills = sorted(p.name for p in skill_root.iterdir() if (p / "SKILL.md").is_file())
    names: set[str] = set()

    for name in skills:
        path = skill_root / name / "SKILL.md"
        raw = path.read_bytes()
        if len(raw) >= SKILL_SIZE_LIMIT:
            fail(f"{path.relative_to(ROOT)}: {len(raw)} bytes >= {SKILL_SIZE_LIMIT}")

        text = read_text(path)
        match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not match:
            fail(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        frontmatter = match.group(1)
        fm_name = re.search(r"^name:\s*['\"]?([^\s'\"]+)['\"]?\s*$", frontmatter, re.M)
        fm_desc = re.search(r"^description:\s*(\S.*)$", frontmatter, re.M)
        parsed_name = fm_name.group(1) if fm_name else None
        if parsed_name != name:
            fail(f"{path.relative_to(ROOT)}: frontmatter name must be '{name}'")
        elif parsed_name in names:
            fail(f"duplicate skill name: {name}")
        else:
            names.add(parsed_name)
        if not fm_desc:
            fail(f"{path.relative_to(ROOT)}: missing frontmatter description")

        for link in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = link.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "skill:")):
                continue
            if (path.parent / target).exists() or (ROOT / target).exists():
                continue
            fail(f"{path.relative_to(ROOT)}: broken link {target}")

    if not skills:
        fail("no skills found")
    return skills


def check_manifests(skills: list[str]) -> None:
    skill_set = set(skills)

    muse = load_json(ROOT / ".muse-plugin/plugin.json")
    muse_paths = [entry["path"] for entry in muse["capabilities"]["skills"]]
    for rel in muse_paths:
        if not (ROOT / rel).exists():
            fail(f".muse-plugin/plugin.json: missing skill path {rel}")
    if set(Path(p).parent.name for p in muse_paths) != skill_set:
        fail(".muse-plugin/plugin.json: skill list differs from skills/ directory")

    kimi = load_json(ROOT / ".kimi-plugin/plugin.json")
    entry = kimi.get("sessionStart", {}).get("skill", "")
    if not (ROOT / entry).exists() and not (ROOT / "skills" / entry / "SKILL.md").exists():
        fail(f".kimi-plugin/plugin.json: missing sessionStart.skill {entry}")

    devin = load_json(ROOT / ".devin-plugin/plugin.json")
    for name in devin.get("skills", []):
        if name not in skill_set:
            fail(f".devin-plugin/plugin.json: unknown skill {name}")


def check_runtime_scope() -> None:
    paths = [ROOT / rel for rel in RUNTIME_FILES]
    for pattern in RUNTIME_GLOBS:
        paths.extend(sorted(ROOT.glob(pattern)))

    seen: set[Path] = set()
    for path in paths:
        if not path.is_file() or path in seen:
            continue
        seen.add(path)
        try:
            text = read_text(path)
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(ROOT).as_posix()
        # Ignore mentions of legacy test directories (e.g. tests/brainstorm-server/).
        skill_scope_text = re.sub(r"tests/[A-Za-z0-9_./-]+", "", text)
        for skill in DELETED_SKILLS:
            if re.search(r"(?<![A-Za-z0-9_-])" + re.escape(skill) + r"(?![A-Za-z0-9_-])", skill_scope_text, re.I):
                fail(f"{rel}: references deleted/legacy skill '{skill}'")
        if "obra/superpowers" in text:
            fail(f"{rel}: references upstream repo 'obra/superpowers'")


def check_versions() -> None:
    config = load_json(ROOT / ".version-bump.json")
    expected = load_json(ROOT / "package.json")["version"]
    for item in config["files"]:
        path = ROOT / item["path"]
        if not path.is_file():
            fail(f".version-bump.json: missing file {item['path']}")
            continue
        if path.suffix == ".yaml":
            match = re.search(r"^version:\s*['\"]?([\d.]+)", read_text(path), re.M)
            actual = match.group(1) if match else None
        else:
            data = load_json(path)
            node = data
            try:
                for part in item["field"].split("."):
                    node = node[int(part)] if part.isdigit() else node[part]
                actual = node
            except (KeyError, IndexError, TypeError):
                actual = None
        if actual != expected:
            fail(f"{item['path']}: version {actual!r} != {expected!r}")


def main() -> int:
    skills = check_skills()
    check_manifests(skills)
    check_runtime_scope()
    check_versions()

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        print(f"{len(errors)} static contract error(s)", file=sys.stderr)
        return 1
    print(f"PASS: {len(skills)} skills, manifests, runtime scope, and versions are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
