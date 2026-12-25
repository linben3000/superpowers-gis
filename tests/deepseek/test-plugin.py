#!/usr/bin/env python3
"""Deterministic contract checks for the DeepSeek Harness bundle."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def main() -> int:
    bundle = ROOT / ".deepseek-plugin"
    manifest = json.loads((bundle / "package.json").read_text(encoding="utf-8"))
    patch = (bundle / "cordis.patch.yml").read_text(encoding="utf-8")
    index = (bundle / "index.js").read_text(encoding="utf-8")

    if manifest.get("name") != "dsh-superpowers-gis":
        fail("package name must be dsh-superpowers-gis")
    if manifest.get("version") != json.loads((ROOT / "package.json").read_text())["version"]:
        fail("bundle version must match package.json")
    if manifest.get("dsh", {}).get("bundle", {}).get("patch") != "./cordis.patch.yml":
        fail("manifest must point dsh.bundle.patch at cordis.patch.yml")
    if manifest.get("engines", {}).get("dsh") != ">=0.3.0-rc.4 <0.4.0":
        fail("bundle must declare the supported dsh engine range")
    if "- id: superpowers-gis" not in patch or "name: dsh-superpowers-gis" not in patch:
        fail("patch must insert the superpowers-gis plugin")
    for text in ("export const name", "export const inject", "registerProvider", "systemPrompt.section"):
        if text not in index:
            fail(f"index.js missing {text}")
    if "toDshSkillName" not in index:
        fail("index.js must normalize legacy non-kebab skill names")

    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skill_files) != 25:
        fail(f"expected 25 skill files, found {len(skill_files)}")
    for skill in skill_files:
        content = skill.read_text(encoding="utf-8")
        if not re.search(r"^name:\s*\S+", content, re.MULTILINE):
            fail(f"{skill}: missing name frontmatter")
        if not re.search(r"^description:\s*\S+", content, re.MULTILINE):
            fail(f"{skill}: missing description frontmatter")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: DeepSeek Harness bundle contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
