#!/usr/bin/env python3
"""
GeoServer Extension Downloader

Downloads GeoServer extensions matching a specific version.
"""

import sys
import os
import zipfile
import tempfile
from pathlib import Path
from typing import Dict, List, Optional


STABLE_EXTENSIONS = {
    "vectortiles": "Vector Tiles output format",
    "wps-download": "WPS data download",
    "geopkg": "GeoPackage support",
    "monitor": "Request monitoring",
    "importer": "Data importer",
    "netcdf": "NetCDF raster support",
    "kml": "KML output",
    "grib": "GRIB raster support",
    "geofence": "GeoFence access control",
    "css": "CSS styling",
    "jp2k": "JPEG2000 support",
    "libjpeg-turbo": "JPEG acceleration",
    "inspire": "INSPIRE service",
    "dxf": "DXF output format",
    "excel": "Excel output format",
    "mapml": "MapML support",
    "controlflow": "Request flow control",
    "authkey": "Key authentication",
}


def get_geoserver_version(url: str, username: str = "admin", password: str = "geoserver") -> Optional[str]:
    """Get GeoServer version from REST API.

    Args:
        url: GeoServer base URL
        username: Admin username
        password: Admin password

    Returns:
        Version string or None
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
            data = response.json()
            return data.get("about", {}).get("version", {}).get("version", "unknown")

    except Exception as e:
        print(f"Error fetching version: {e}", file=sys.stderr)

    return None


def download_extension(
    version: str,
    extension: str,
    output_dir: Optional[str] = None
) -> Optional[str]:
    """Download a GeoServer extension.

    Args:
        version: GeoServer version
        extension: Extension name
        output_dir: Output directory

    Returns:
        Path to downloaded file or None
    """
    import requests

    filename = f"geoserver-{version}-{extension}-plugin.zip"
    url = f"https://build.geoserver.org/geoserver/{version}/release/{filename}"

    output_path = output_dir or tempfile.gettempdir()
    filepath = Path(output_path) / filename

    print(f"Downloading: {url}")
    print(f"To: {filepath}")

    try:
        response = requests.get(url, timeout=60)
        if response.ok:
            filepath.write_bytes(response.content)
            return str(filepath)
        else:
            print(f"Download failed: {response.status_code}", file=sys.stderr)
            return None

    except requests.exceptions.RequestException as e:
        print(f"Download error: {e}", file=sys.stderr)
        return None


def install_extension(
    filepath: str,
    geoserver_home: str
) -> bool:
    """Install extension to GeoServer.

    Args:
        filepath: Path to downloaded extension zip
        geoserver_home: GeoServer installation directory

    Returns:
        True if successful
    """
    lib_dir = Path(geoserver_home) / "webapps" / "geoserver" / "WEB-INF" / "lib"

    if not lib_dir.exists():
        print(f"GeoServer installation not found: {lib_dir}", file=sys.stderr)
        return False

    print(f"Extracting to: {lib_dir}")

    try:
        with zipfile.ZipFile(filepath, 'r') as zf:
            zf.extractall(lib_dir)

        print(f"Extension installed successfully")
        return True

    except zipfile.BadZipFile as e:
        print(f"Invalid zip file: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Installation error: {e}", file=sys.stderr)
        return False


def list_extensions() -> None:
    """List available extensions."""
    print("\nAvailable Extensions:")
    print("-" * 50)
    for name, desc in STABLE_EXTENSIONS.items():
        print(f"  {name:20} - {desc}")
    print("-" * 50)


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Download and install GeoServer extensions"
    )
    parser.add_argument(
        "extension",
        nargs="?",
        help="Extension name (e.g., vectortiles, monitor)"
    )
    parser.add_argument(
        "--version", "-v",
        default="2.28.3",
        help="GeoServer version (default: 2.28.3)"
    )
    parser.add_argument(
        "--url", "-u",
        default="http://localhost:8080/geoserver",
        help="GeoServer URL"
    )
    parser.add_argument(
        "--geoserver-home", "-g",
        help="GeoServer installation directory"
    )
    parser.add_argument(
        "--list", "-l",
        action="store_true",
        help="List available extensions"
    )
    parser.add_argument(
        "--install", "-i",
        action="store_true",
        help="Install after download"
    )

    args = parser.parse_args()

    if args.list:
        list_extensions()
        return 0

    if not args.extension:
        print("Error: extension name required")
        print("Use --list to see available extensions")
        return 1

    if args.extension == "all":
        extensions = list(STABLE_EXTENSIONS.keys())
    elif args.extension not in STABLE_EXTENSIONS:
        print(f"Unknown extension: {args.extension}")
        print("Use --list to see available extensions")
        return 1
    else:
        extensions = [args.extension]

    print("=" * 50)
    print(f"GeoServer Extension Downloader")
    print("=" * 50)
    print(f"Version: {args.version}")

    for ext in extensions:
        print(f"\n[{ext}]")
        filepath = download_extension(args.version, ext)

        if filepath and args.install and args.geoserver_home:
            install_extension(filepath, args.geoserver_home)

    print("=" * 50)
    return 0


if __name__ == "__main__":
    sys.exit(main())