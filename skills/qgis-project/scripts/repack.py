#!/usr/bin/env python3
"""
Repack directory to QGZ (compressed QGIS project).

Usage:
    python repack.py input_dir/ output.qgz
"""

import argparse
import zipfile
from pathlib import Path


def repack_qgz(input_dir: str, output_qgz: str) -> None:
    """Create QGZ archive from directory contents."""
    input_dir = Path(input_dir)
    output_qgz = Path(output_qgz)

    if not input_dir.exists():
        raise FileNotFoundError(f"Directory not found: {input_dir}")

    # Find .qgs file
    qgs_files = list(input_dir.glob("*.qgs"))
    if not qgs_files:
        raise ValueError(f"No .qgs file found in {input_dir}")

    if len(qgs_files) > 1:
        print(f"Warning: Multiple .qgs files found, using first: {qgs_files[0].name}")

    # Create QGZ (ZIP with deflate compression)
    with zipfile.ZipFile(output_qgz, "w", zipfile.ZIP_DEFLATED) as zf:
        # Add all files from input directory
        for file_path in input_dir.rglob("*"):
            if file_path.is_file():
                # Use relative path within archive
                arcname = file_path.relative_to(input_dir)
                zf.write(file_path, arcname)

    print(f"Repacked {input_dir} to {output_qgz}")


def main():
    parser = argparse.ArgumentParser(description="Repack directory to QGZ file")
    parser.add_argument("input", help="Input directory containing .qgs file")
    parser.add_argument("output", help="Output .qgz file")
    parser.add_argument("--original", help="Original QGZ for comparison (optional)")

    args = parser.parse_args()

    repack_qgz(args.input, args.output)
    return 0


if __name__ == "__main__":
    exit(main())
