#!/usr/bin/env python3
"""
Java Version Checker

Checks if Java is installed and meets GeoServer requirements.
Requires Java 17 or Java 21.
"""

import sys
import subprocess
import re
from typing import Dict, List, Optional, Tuple


def get_java_version() -> Optional[Dict[str, str]]:
    """Get Java version information.

    Returns:
        Dictionary with version info or None if Java not found.
    """
    try:
        result = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stderr or result.stdout
        version_match = re.search(r'version "?(\d+)\.(\d+)\.(\d+)', output)
        build_match = re.search(r'build (\S+)', output)

        if version_match:
            major = int(version_match.group(1))
            minor = int(version_match.group(2))
            patch = int(version_match.group(3))
            build = build_match.group(1) if build_match else "unknown"

            return {
                "major": str(major),
                "minor": str(minor),
                "patch": str(patch),
                "full": f"{major}.{minor}.{patch}",
                "build": build,
                "raw": output.strip()
            }

    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None
    except Exception:
        return None

    return None


def check_java_version() -> Tuple[bool, List[str]]:
    """Check if Java version meets requirements.

    Returns:
        Tuple of (meets_requirement, error_messages)
    """
    errors = []
    java_info = get_java_version()

    if java_info is None:
        errors.append("Java not found. Please install Java 17 or Java 21.")
        return False, errors

    version = int(java_info["major"])

    if version < 17:
        errors.append(
            f"Java {java_info['full']} found. GeoServer requires Java 17 or Java 21."
        )
        return False, errors

    if version > 21:
        errors.append(
            f"Java {java_info['full']} found. Version 17 or 21 recommended."
        )
        return True, errors

    return True, []


def check_java_home() -> Tuple[bool, Optional[str]]:
    """Check if JAVA_HOME is set.

    Returns:
        Tuple of (is_set, java_home_value)
    """
    import os

    java_home = os.environ.get("JAVA_HOME")

    if java_home:
        java_exe = f"{java_home}/bin/java"
        if sys.platform == "win32":
            java_exe = f"{java_home}\\bin\\java.exe"

        if os.path.exists(java_exe):
            return True, java_home

    return False, None


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Check Java installation for GeoServer"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed output"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with error if requirements not met"
    )

    args = parser.parse_args()

    print("=" * 50)
    print("Java Version Check for GeoServer")
    print("=" * 50)

    java_info = get_java_version()

    if java_info is None:
        print("\n[FAIL] Java not found")
        print("Required: Java 17 or Java 21")
        print("\nInstallation:")
        print("  Ubuntu/Debian: sudo apt-get install openjdk-17-jdk")
        print("  Windows: https://adoptium.net/temurin/releases/")
        return 1

    print(f"\n[INFO] Java Version: {java_info['full']}")
    if args.verbose:
        print(f"[INFO] Build: {java_info['build']}")
        print(f"[INFO] Raw: {java_info['raw'][:100]}...")

    version = int(java_info["major"])
    meets_req, errors = check_java_version()

    if meets_req:
        if version == 17 or version == 21:
            print(f"[OK] Java {java_info['major']} meets requirement")
        else:
            print(f"[WARN] Java {java_info['major']} - use 17 or 21 if issues")
    else:
        for error in errors:
            print(f"[FAIL] {error}")
        return 1

    is_set, java_home = check_java_home()

    if is_set:
        print(f"[OK] JAVA_HOME: {java_home}")
    else:
        print("[WARN] JAVA_HOME not set")
        if args.verbose:
            print("[INFO] Recommended for some configurations")

    print("=" * 50)

    if args.strict and not meets_req:
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())