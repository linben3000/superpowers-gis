#!/usr/bin/env python3
"""
Convert between QGS and QGZ formats.

Usage:
    python convert.py --to-qgz file.qgs output.qgz
    python convert.py --to-qgs file.qgz output.qgs
"""

import argparse
import zipfile
import shutil
import tempfile
from pathlib import Path


def qgs_to_qgz(qgs_path: str, output_qgz: str) -> None:
    """Convert QGS to QGZ."""
    qgs_path = Path(qgs_path)
    output_qgz = Path(output_qgz)

    if not qgs_path.exists():
        raise FileNotFoundError(f"File not found: {qgs_path}")

    with zipfile.ZipFile(output_qgz, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(qgs_path, qgs_path.name)

    print(f"Converted {qgs_path} -> {output_qgz}")


def qgz_to_qgs(qgz_path: str, output_qgs: str) -> None:
    """Extract QGS from QGZ."""
    qgz_path = Path(qgz_path)
    output_qgs = Path(output_qgs)

    if not qgz_path.exists():
        raise FileNotFoundError(f"File not found: {qgz_path}")

    with zipfile.ZipFile(qgz_path, "r") as zf:
        # Find .qgs file
        qgs_name = None
        for name in zf.namelist():
            if name.endswith(".qgs"):
                qgs_name = name
                break

        if not qgs_name:
            raise ValueError("No .qgs file found in QGZ archive")

        # Extract to same directory as output
        with zf.open(qgs_name) as src:
            with open(output_qgs, "wb") as dst:
                shutil.copyfileobj(src, dst)

    print(f"Converted {qgz_path} -> {output_qgs}")


def main():
    parser = argparse.ArgumentParser(description="Convert between QGS and QGZ formats")
    parser.add_argument("input", help="Input file")
    parser.add_argument("output", help="Output file")
    parser.add_argument("--to-qgz", action="store_true", help="Convert to QGZ format")
    parser.add_argument("--to-qgs", action="store_true", help="Convert to QGS format")

    args = parser.parse_args()

    input_path = Path(args.input)

    if args.to_qgz:
        qgs_to_qgz(args.input, args.output)
    elif args.to_qgs:
        qgz_to_qgs(args.input, args.output)
    else:
        # Auto-detect based on input
        if input_path.suffix.lower() == ".qgs":
            qgs_to_qgz(args.input, args.output)
        elif input_path.suffix.lower() == ".qgz":
            qgz_to_qgs(args.input, args.output)
        else:
            print("Error: Cannot auto-detect format. Use --to-qgz or --to-qgs")
            return 1

    return 0


if __name__ == "__main__":
    exit(main())
