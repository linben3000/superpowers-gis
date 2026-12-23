#!/usr/bin/env python3
"""
GeoServer Connection Test Script

This script tests the connection to a GeoServer instance
and provides diagnostic information.
"""

import sys
from typing import Optional, Dict, Any


def test_connection(
    service_url: str,
    username: Optional[str] = None,
    password: Optional[str] = None,
) -> Dict[str, Any]:
    """Test connection to GeoServer.

    Args:
        service_url: GeoServer service URL.
        username: Optional username for authentication.
        password: Optional password for authentication.

    Returns:
        Dictionary with test results.
    """
    try:
        from geoserver import GeoServer

        kwargs = {"service_url": service_url}
        if username:
            kwargs["username"] = username
        if password:
            kwargs["password"] = password

        gs = GeoServer(**kwargs)

        result = {
            "connected": False,
            "version": None,
            "status": None,
            "workspaces": [],
            "error": None,
        }

        try:
            version = gs.get_version()
            result["version"] = version
            result["connected"] = True
            print(f"[OK] Connected to GeoServer")
        except Exception as e:
            result["error"] = f"Version check failed: {e}"
            print(f"[FAIL] {result['error']}")
            return result

        try:
            status = gs.get_status()
            result["status"] = status
            print(f"[OK] GeoServer status: {status.get('about', {}).get('Up', 'unknown')}")
        except Exception as e:
            print(f"[WARN] Status check failed: {e}")

        try:
            workspaces = gs.get_workspaces()
            result["workspaces"] = workspaces.get("workspace", [])
            print(f"[OK] Found {len(result['workspaces'])} workspace(s)")
        except Exception as e:
            print(f"[WARN] Failed to list workspaces: {e}")

        return result

    except ImportError as e:
        print(f"[FAIL] geoserver-py not installed: {e}")
        return {"connected": False, "error": f"Import error: {e}"}
    except Exception as e:
        print(f"[FAIL] Connection test failed: {e}")
        return {"connected": False, "error": str(e)}


def check_service_running(url: str) -> bool:
    """Check if a service is running at the given URL.

    Args:
        url: Service URL to check.

    Returns:
        True if service is running, False otherwise.
    """
    try:
        import requests
        response = requests.get(url, timeout=5)
        return response.ok
    except Exception:
        return False


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Test GeoServer connection"
    )
    parser.add_argument(
        "--url", "-u",
        default="http://localhost:8080/geoserver",
        help="GeoServer URL (default: http://localhost:8080/geoserver)",
    )
    parser.add_argument(
        "--username", "-U",
        default="admin",
        help="GeoServer username (default: admin)",
    )
    parser.add_argument(
        "--password", "-P",
        default="geoserver",
        help="GeoServer password (default: geoserver)",
    )

    args = parser.parse_args()

    print(f"Testing connection to: {args.url}")
    print(f"Username: {args.username}")
    print("-" * 50)

    result = test_connection(
        service_url=args.url,
        username=args.username,
        password=args.password,
    )

    print("-" * 50)
    if result["connected"]:
        print(f"Result: SUCCESS")
        if result["version"]:
            print(f"Version: {result['version']}")
        sys.exit(0)
    else:
        print(f"Result: FAILED")
        if result.get("error"):
            print(f"Error: {result['error']}")
        sys.exit(1)


if __name__ == "__main__":
    main()