#!/usr/bin/env python3
"""
Skill Validation Script

This script validates that the geoserver-admin skill
is properly installed and has all required components.
"""

import os
import sys
import json
from pathlib import Path
from typing import Dict, List, Any


SKILL_DIR = Path(__file__).parent.parent
REQUIRED_FILES = [
    "SKILL.md",
    "evals/evals.json",
    "references/api-quickref.md",
    "references/examples/basic-workflow.md",
    "references/examples/postgis-import.md",
    "references/examples/imagemosaic.md",
    "references/examples/gwc-seeding.md",
]


def check_file_exists(file_path: Path) -> bool:
    """Check if a file exists.

    Args:
        file_path: Path to check.

    Returns:
        True if file exists, False otherwise.
    """
    return file_path.exists() and file_path.is_file()


def check_skill_structure() -> List[str]:
    """Check the skill directory structure.

    Returns:
        List of missing files.
    """
    missing = []
    for file in REQUIRED_FILES:
        file_path = SKILL_DIR / file
        if not check_file_exists(file_path):
            missing.append(file)
    return missing


def check_skill_md() -> Dict[str, Any]:
    """Validate SKILL.md content.

    Returns:
        Dictionary with validation results.
    """
    result = {
        "valid": False,
        "name": None,
        "description": None,
        "has_connect": False,
        "has_workspace": False,
        "has_datastore": False,
        "has_layers": False,
        "has_styles": False,
        "has_gwc": False,
        "errors": [],
    }

    skill_md = SKILL_DIR / "SKILL.md"
    if not skill_md.exists():
        result["errors"].append("SKILL.md not found")
        return result

    content = skill_md.read_text(encoding="utf-8")

    if "---" in content:
        parts = content.split("---", 2)
        if len(parts) >= 2:
            try:
                frontmatter = parts[1]
                for line in frontmatter.split("\n"):
                    if line.startswith("name:"):
                        result["name"] = line.split(":", 1)[1].strip()
                    elif line.startswith("description:"):
                        result["description"] = line.split(":", 1)[1].strip()
            except Exception as e:
                result["errors"].append(f"Frontmatter parse error: {e}")

    result["has_connect"] = "GeoServer(" in content or "from geoserver" in content
    result["has_workspace"] = "create_workspace" in content
    result["has_datastore"] = "create_datastore" in content
    result["has_layers"] = "get_layer" in content
    result["has_styles"] = "upload_style" in content
    result["has_gwc"] = "GeoWebCache" in content

    result["valid"] = (
        result["name"] is not None
        and result["has_connect"]
        and result["has_workspace"]
    )

    return result


def check_evals() -> Dict[str, Any]:
    """Validate evals.json content.

    Returns:
        Dictionary with validation results.
    """
    result = {
        "valid": False,
        "count": 0,
        "errors": [],
    }

    evals_file = SKILL_DIR / "evals" / "evals.json"
    if not evals_file.exists():
        result["errors"].append("evals.json not found")
        return result

    try:
        evals = json.loads(evals_file.read_text(encoding="utf-8"))
        result["count"] = len(evals.get("evals", []))
        result["valid"] = result["count"] >= 5
    except Exception as e:
        result["errors"].append(f"JSON parse error: {e}")

    return result


def check_references() -> Dict[str, Any]:
    """Validate reference files.

    Returns:
        Dictionary with validation results.
    """
    result = {
        "valid": False,
        "count": 0,
        "errors": [],
    }

    ref_dir = SKILL_DIR / "references"
    if not ref_dir.exists():
        result["errors"].append("references directory not found")
        return result

    examples_dir = ref_dir / "examples"
    if not examples_dir.exists():
        result["errors"].append("examples directory not found")
        return result

    examples = list(examples_dir.glob("*.md"))
    result["count"] = len(examples)

    if examples:
        has_postgis = any("postgis" in f.name.lower() for f in examples)
        has_mosaic = any("mosaic" in f.name.lower() for f in examples)
        has_gwc = any("gwc" in f.name.lower() or "seeding" in f.name.lower() for f in examples)
        result["valid"] = has_postgis and has_mosaic and has_gwc

    return result


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Validate geoserver-admin skill"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show verbose output",
    )

    args = parser.parse_args()

    print("=" * 50)
    print("GeoServer Admin Skill Validation")
    print("=" * 50)

    print("\n[1/5] Checking skill structure...")
    missing = check_skill_structure()
    if missing:
        print(f"  [FAIL] Missing files:")
        for f in missing:
            print(f"    - {f}")
    else:
        print(f"  [OK] All required files present")

    print("\n[2/5] Checking SKILL.md...")
    skill_result = check_skill_md()
    if skill_result["valid"]:
        print(f"  [OK] Skill name: {skill_result['name']}")
        if args.verbose and skill_result["description"]:
            desc = skill_result["description"][:80] + "..."
            print(f"  Description: {desc}")
    else:
        print(f"  [FAIL] SKILL.md validation failed")
        for err in skill_result["errors"]:
            print(f"    - {err}")

    print("\n[3/5] Checking features...")
    features = []
    if skill_result["has_workspace"]:
        features.append("workspace")
    if skill_result["has_datastore"]:
        features.append("datastore")
    if skill_result["has_layers"]:
        features.append("layers")
    if skill_result["has_styles"]:
        features.append("styles")
    if skill_result["has_gwc"]:
        features.append("GWC")
    print(f"  Features: {', '.join(features)}")

    print("\n[4/5] Checking evals.json...")
    evals_result = check_evals()
    if evals_result["valid"]:
        print(f"  [OK] {evals_result['count']} test cases")
    else:
        print(f"  [FAIL] evals validation failed")
        for err in evals_result["errors"]:
            print(f"    - {err}")

    print("\n[5/5] Checking reference files...")
    ref_result = check_references()
    if ref_result["valid"]:
        print(f"  [OK] {ref_result['count']} example files")
    else:
        print(f"  [FAIL] reference validation failed")
        for err in ref_result["errors"]:
            print(f"    - {err}")

    print("\n" + "=" * 50)
    all_valid = (
        not missing
        and skill_result["valid"]
        and evals_result["valid"]
        and ref_result["valid"]
    )
    if all_valid:
        print("Result: VALID")
        return 0
    else:
        print("Result: INVALID")
        return 1


if __name__ == "__main__":
    sys.exit(main())