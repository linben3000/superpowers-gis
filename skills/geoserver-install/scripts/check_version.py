#!/usr/bin/env python3
"""
GeoServer Version Checker

Checks GeoServer version and installed extensions.
"""

import sys
import json
from typing import Dict, Optional


def check_version(
    url: str,
    username: str = "admin",
    password: str = "geoserver",
    verbose: bool = False
) -> Optional[Dict]:
    """Check GeoServer version and status.

    Args:
        url: GeoServer base URL
        username: Admin username
        password: Admin password

    Returns:
        Version information dictionary
    """
    try:
        import requests
        from requests.auth import HTTPBasicAuth

        response = requests.get(
            f"{url}/rest/about/version.json",
            auth=HTTPBasicAuth(username, password),
            timeout=10
        )

        if response.ok:
            return response.json()

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)

    return None


def check_extensions(
    url: str,
    username: str = "admin",
    password: str = "geoserver"
) -> Optional[list]:
    """Get list of installed extensions.

    Args:
        url: GeoServer base URL
        username: Admin username
        password: Admin password

    Returns:
        List of installed extensions
    """
    try:
        import requests
        from requests.auth import HTTPBasicAuth

        response = requests.get(
            f"{url}/rest/about/manifest.json",
            auth=HTTPBasicAuth(username, password),
            timeout=10
        )

        if response.ok:
            manifest = response.json()
            libs = manifest.get("manifest", {}).get("library", [])
            plugins = [
                lib for lib in libs
                if "plugin" in lib.get("name", "").lower()
            ]
            return plugins

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)

    return None


def check_status(
    url: str,
    username: str = "admin",
    password: str = "geoserver"
) -> Optional[Dict]:
    """Check GeoServer status.

    Args:
        url: GeoServer base URL
        username: Admin username
        password: Admin password

    Returns:
        Status information
    """
    try:
        import requests
        from requests.auth import HTTPBasicAuth

        response = requests.get(
            f"{url}/rest/about/status.json",
            auth=HTTPBasicAuth(username, password),
            timeout=10
        )

        if response.ok:
            return response.json()

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)

    return None


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Check GeoServer version"
    )
    parser.add_argument(
        "--url", "-u",
        default="http://localhost:8080/geoserver",
        help="GeoServer URL"
    )
    parser.add_argument(
        "--username", "-U",
        default="admin",
        help="Admin username"
    )
    parser.add_argument(
        "--password", "-P",
        default="geoserver",
        help="Admin password"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show verbose output"
    )
    parser.add_argument(
        "--extensions", "-e",
        action="store_true",
        help="Show installed extensions"
    )
    parser.add_argument(
        "--status", "-s",
        action="store_true",
        help="Show status"
    )

    args = parser.parse_args()

    print("=" * 50)
    print("GeoServer Version Check")
    print("=" * 50)
    print(f"URL: {args.url}")

    version = check_version(args.url, args.username, args.password)

    if version:
        about = version.get("about", {})
        version_info = about.get("version", {})

        print(f"\n[OK] GeoServer is running")

        print(f"\nVersion Information:")
        print(f"  Version: {version_info.get('version', 'unknown')}")
        print(f"  Build: {version_info.get('build-date', 'unknown')}")
        print(f"  Git: {version_info.get('git', 'unknown')[:8]}...")

        if args.verbose:
            print(f"\n  API Version: {version_info.get('api-version', 'unknown')}")
            print(f"  State: {version_info.get('state', 'unknown')}")

    else:
        print(f"\n[FAIL] Could not connect to GeoServer")
        print(f"Check if GeoServer is running at {args.url}")
        return 1

    if args.extensions or args.verbose:
        extensions = check_extensions(args.url, args.username, args.password)

        print(f"\nInstalled Extensions:")
        if extensions:
            for ext in extensions:
                name = ext.get("name", "unknown")
                print(f"  - {name}")
        else:
            print("  None found")

    if args.status or args.verbose:
        status = check_status(args.url, args.username, args.password)

        if status:
            about = status.get("about", {})
            print(f"\nStatus:")
            print(f"  State: {about.get('Up', 'unknown')}")
            print(f"  Uptime: {about.get('Uptime', 'unknown')}")
            print(f"  Memory: {about.get('Memory', 'unknown')}")

    print("=" * 50)
    return 0


if __name__ == "__main__":
    sys.exit(main())