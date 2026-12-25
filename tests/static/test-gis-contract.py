#!/usr/bin/env python3
"""Static contract checks for the Superpowers GIS fork.

Covers skill frontmatter/links/size, host manifest skill references,
deleted-skill/URL scope, UTF-8 corruption, install addresses, and version
consistency. Run from anywhere:

    python tests/static/test-gis-contract.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_SIZE_LIMIT = 20000
REPO_SLUG = "linben3000/superpowers-gis"
INSTALL_DOCS = [".opencode/INSTALL.md", "docs/README.opencode.md"]
DOC_SURFACES = [
    "README.md",
    "AGENTS.md",
    "docs/testing.md",
    "docs/README.opencode.md",
    "docs/README.kimi.md",
    "docs/porting-to-a-new-harness.md",
    "docs/host-smoke.md",
    "docs/gis-routing-smoke.md",
    "docs/releasing.md",
]
SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".idea",
    ".worktrees",
    ".private-journal",
    "evals",
}
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".zip", ".woff", ".woff2"}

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
    ".deepseek-plugin/index.js",
    ".deepseek-plugin/package.json",
    ".deepseek-plugin/cordis.patch.yml",
    ".deepseek-plugin/README.md",
    "docs/README.opencode.md",
    "docs/README.kimi.md",
    "docs/testing.md",
    "docs/porting-to-a-new-harness.md",
    "docs/host-smoke.md",
    "docs/gis-routing-smoke.md",
    ".github/ISSUE_TEMPLATE/config.yml",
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
    ".deepseek-plugin/*.json",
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

    deepseek = load_json(ROOT / ".deepseek-plugin/package.json")
    if deepseek.get("name") != "dsh-superpowers-gis":
        fail(".deepseek-plugin/package.json: unexpected bundle name")
    if deepseek.get("dsh", {}).get("bundle", {}).get("patch") != "./cordis.patch.yml":
        fail(".deepseek-plugin/package.json: missing dsh.bundle.patch")
    if deepseek.get("engines", {}).get("dsh") != ">=0.3.0-rc.4 <0.4.0":
        fail(".deepseek-plugin/package.json: unexpected engines.dsh")
    patch = read_text(ROOT / ".deepseek-plugin/cordis.patch.yml")
    if "- id: superpowers-gis" not in patch or "name: dsh-superpowers-gis" not in patch:
        fail(".deepseek-plugin/cordis.patch.yml: missing bundle plugin row")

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


def runtime_paths() -> list[Path]:
    paths = [ROOT / rel for rel in RUNTIME_FILES]
    for pattern in RUNTIME_GLOBS:
        paths.extend(sorted(ROOT.glob(pattern)))
    seen: set[Path] = set()
    result: list[Path] = []
    for path in paths:
        if path.is_file() and path not in seen:
            seen.add(path)
            result.append(path)
    return result


def check_runtime_scope() -> None:
    for path in runtime_paths():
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


def check_install_addresses() -> None:
    for path in runtime_paths():
        rel = path.relative_to(ROOT).as_posix()
        try:
            text = read_text(path)
        except UnicodeDecodeError:
            continue
        for match in re.finditer(r"linben3000/([A-Za-z0-9_.-]+)", text):
            repo = match.group(1).rstrip(".")
            if repo not in ("superpowers-gis", "superpowers-gis.git"):
                fail(f"{rel}: unexpected repo reference '{match.group(0)}' (expected {REPO_SLUG})")

    readme = read_text(ROOT / "README.md")
    if f"/plugin marketplace add {REPO_SLUG}" not in readme:
        fail(f"README.md: Claude Code install must use '/plugin marketplace add {REPO_SLUG}'")

    marketplace = load_json(ROOT / ".claude-plugin/marketplace.json")
    plugin = load_json(ROOT / ".claude-plugin/plugin.json")
    plugin_name = plugin["name"]
    if marketplace["plugins"][0]["name"] != plugin_name:
        fail(f".claude-plugin/marketplace.json: plugin name != .claude-plugin/plugin.json name '{plugin_name}'")
    install_cmd = f"/plugin install {plugin_name}@{marketplace['name']}"
    if install_cmd not in readme:
        fail(f"README.md: Claude Code install must use '{install_cmd}'")
    if f"/add-plugin {plugin_name}" not in readme:
        fail(f"README.md: Cursor install must use '/add-plugin {plugin_name}'")

    expected = load_json(ROOT / "package.json")["version"]
    for rel in INSTALL_DOCS:
        path = ROOT / rel
        if not path.is_file():
            continue
        for match in re.finditer(r"linben3000/superpowers-gis(?:\.git)?#v(\d+\.\d+\.\d+)", read_text(path)):
            if match.group(1) != expected:
                fail(f"{rel}: pinned version v{match.group(1)} != package.json version {expected}")


def check_utf8_clean() -> None:
    scanned = 0
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts) or path.suffix.lower() in BINARY_SUFFIXES:
            continue
        raw = path.read_bytes()
        if b"\0" in raw[:8192]:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            fail(f"{rel.as_posix()}: invalid UTF-8 ({exc})")
            continue
        scanned += 1
        if "\ufffd" in text:
            fail(f"{rel.as_posix()}: contains {text.count(chr(0xFFFD))} U+FFFD replacement character(s)")

    for rel in DOC_SURFACES:
        path = ROOT / rel
        if path.is_file() and " ? " in read_text(path):
            fail(f"{rel}: corrupted dash/arrow ' ? ' (encoding damage)")

    if scanned == 0:
        fail("no text files scanned for UTF-8 corruption")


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
    check_install_addresses()
    check_utf8_clean()
    check_versions()

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        print(f"{len(errors)} static contract error(s)", file=sys.stderr)
        return 1
    print(f"PASS: {len(skills)} skills, manifests, install addresses, UTF-8, and versions are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
