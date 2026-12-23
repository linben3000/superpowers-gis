#!/usr/bin/env python3
"""
Unpack QGZ (compressed QGIS project) to directory structure.

Usage:
    python unpack.py input.qgz output_dir/
"""

import argparse
import zipfile
import os
import shutil
from pathlib import Path


def unpack_qgz(qgz_path: str, output_dir: str) -> None:
    """Extract QGZ archive contents."""
    qgz_path = Path(qgz_path)
    output_dir = Path(output_dir)

    if not qgz_path.exists():
        raise FileNotFoundError(f"File not found: {qgz_path}")

    if qgz_path.suffix.lower() != ".qgz":
        raise ValueError(f"Expected .qgz file, got: {qgz_path.suffix}")

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(qgz_path, "r") as zf:
        for member in zf.namelist():
            # Skip __MACOSX metadata folders
            if member.startswith("__MACOSX/"):
                continue

            # Extract member
            target = output_dir / member
            if member.endswith("/"):
                # Directory
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as source:
                    with open(target, "wb") as dest:
                        shutil.copyfileobj(source, dest)

    print(f"Unpacked {qgz_path.name} to {output_dir}")
    print(f"Contents: {', '.join([f.name for f in output_dir.iterdir()])}")


def main():
    parser = argparse.ArgumentParser(description="Unpack QGZ file to directory")
    parser.add_argument("input", help="Input .qgz file")
    parser.add_argument("output", help="Output directory")
    parser.add_argument(
        "--overwrite", action="store_true", help="Overwrite existing output"
    )

    args = parser.parse_args()

    output_path = Path(args.output)
    if output_path.exists() and not args.overwrite:
        print(f"Error: Output directory exists: {output_path}")
        print("Use --overwrite to replace")
        return 1

    unpack_qgz(args.input, args.output)
    return 0


if __name__ == "__main__":
    exit(main())
