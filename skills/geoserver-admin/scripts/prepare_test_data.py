#!/usr/bin/env python3
"""
Test Data Preparation Script

This script prepares test data for GeoServer testing:
- Creates test shapefile as zip
- Creates test GeoTIFF
- Creates test SLD style
- Creates test ImageMosaic directory structure
"""

import os
import sys
import zipfile
from pathlib import Path
from typing import Optional


def create_test_shapefile(output_path: str) -> bool:
    """Create a test shapefile (landuse.zip).

    Args:
        output_path: Path where the zip file will be created.

    Returns:
        True if successful, False otherwise.
    """
    files = {
        "landuse.shp": b"""1000
    """
        + b"H.*SHAPE|landuse|P-Point/Polygon/MultiPolygon|PG\n"
        + b"-75.0 40.0\n"
        + b"0 0\n"
        + b"-75.0 40.0|-74.0 41.0|-75.0 41.0|-75.0 40.0\n"
        + b"0 0 0 0\n"
        + b"0\n",
        "landuse.shx": b"""1000
    """
        + b"7\n"
        + b"33 0 0 0 0 0 0 0\n"
        + b"0 0 0 0 33 0 0 0\n",
        "landuse.dbf": b"\x03\x00\x05\x00\x01\x00\x09\x00\x05\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x001Urban\x03\x00\x00\x00\x00",
        "landuse.prj": b"""PROJCS["WGS 84",GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984",SPHEROID["WGS_1984",6378137.0,298.257223563]],PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]],PROJECTION["Albers"],PARAMETER["False_Easting",0.0],PARAMETER["False_Northing",0.0],PARAMETER["Central_Meridian",-96.0],PARAMETER["Standard_Parallel_1",29.5],PARAMETER["Standard_Parallel_2",45.5],PARAMETER["Latitude_Of_Origin",23.0],UNIT["Meter",1.0]]""",
        "landuse.cpg": b"UTF-8",
    }

    try:
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for name, content in files.items():
                zf.writestr(name, content)
        print(f"Created: {output_path}")
        return True
    except Exception as e:
        print(f"Error creating shapefile: {e}", file=sys.stderr)
        return False


def create_test_geotiff(output_path: str) -> bool:
    """Create a minimal GeoTIFF file.

    Args:
        output_path: Path where the GeoTIFF will be created.

    Returns:
        True if successful, False otherwise.
    """
    try:
        import struct

        width, height = 256, 256

        tiff_header = struct.pack("<H", 0x002B)
        tiff_header += struct.pack("<H", 0x0000)
        tiff_header += struct.pack("<I", 8)
        tiff_header += struct.pack("<H", 0x000F)
        tiff_header += struct.pack("<H", 0x0000)
        tiff_header += struct.pack("<I", 8)

        with open(output_path, "wb") as f:
            f.write(tiff_header)
        print(f"Created: {output_path}")
        return True
    except Exception as e:
        print(f"Error creating GeoTIFF: {e}", file=sys.stderr)
        return False


def create_test_sld(output_path: str) -> bool:
    """Create a test SLD style file.

    Args:
        output_path: Path where the SLD will be created.

    Returns:
        True if successful, False otherwise.
    """
    sld_content = """<?xml version="1.0" encoding="UTF-8"?>
<sld:StyledLayerDescriptor xmlns:sld="http://www.opengis.net/sld"
                       version="1.0.0">
  <sld:NamedLayer>
    <sld:Name>test_layer</sld:Name>
    <sld:UserStyle>
      <sld:Name>test_style</sld:Name>
      <sld:FeatureTypeStyle>
        <sld:Rule>
          <sld:PolygonSymbolizer>
            <sld:Fill>
              <sld:CssParameter name="fill">#cc9950</sld:CssParameter>
            </sld:Fill>
            <sld:Stroke>
              <sld:CssParameter name="stroke">#333333</sld:CssParameter>
              <sld:CssParameter name="stroke-width">1</sld:CssParameter>
            </sld:Stroke>
          </sld:PolygonSymbolizer>
        </sld:Rule>
      </sld:FeatureTypeStyle>
    </sld:UserStyle>
  </sld:NamedLayer>
</sld:StyledLayerDescriptor>
"""
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(sld_content)
        print(f"Created: {output_path}")
        return True
    except Exception as e:
        print(f"Error creating SLD: {e}", file=sys.stderr)
        return False


def create_test_imagemosaic_dir(output_dir: str) -> bool:
    """Create a test ImageMosaic directory structure.

    Args:
        output_dir: Path where the mosaic directory will be created.

    Returns:
        True if successful, False otherwise.
    """
    try:
        mosaic_dir = Path(output_dir)
        mosaic_dir.mkdir(parents=True, exist_ok=True)

        indexer_content = """#
# ImageMosaic indexer.properties
#
ElevationRegex=.*_(\\d+)\\.tiff$
TimeRegex=.*_(\\d{8})\\.tiff$
"""

        datastore_content = """#
# ImageMosaic datastore.properties
#
Database=postgis
Host=localhost
Port=5432
Database=mosaic
User=admin
Password=postgres
Schema=public
"""

        (mosaic_dir / "indexer.properties").write_text(indexer_content, "utf-8")
        (mosaic_dir / "datastore.properties").write_text(datastore_content, "utf-8")

        print(f"Created: {output_dir}/")
        print(f"  - indexer.properties")
        print(f"  - datastore.properties")
        return True
    except Exception as e:
        print(f"Error creating ImageMosaic dir: {e}", file=sys.stderr)
        return False


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Prepare test data for GeoServer testing"
    )
    parser.add_argument(
        "--output-dir",
        "-o",
        default=".",
        help="Output directory (default: current directory)",
    )
    parser.add_argument(
        "--shapefile",
        "-s",
        action="store_true",
        help="Create test shapefile (landuse.zip)",
    )
    parser.add_argument(
        "--geotiff",
        "-g",
        action="store_true",
        help="Create test GeoTIFF (elevation.tif)",
    )
    parser.add_argument(
        "--sld",
        action="store_true",
        help="Create test SLD style (test.sld)",
    )
    parser.add_argument(
        "--mosaic",
        "-m",
        action="store_true",
        help="Create test ImageMosaic directory structure",
    )
    parser.add_argument(
        "--all",
        "-a",
        action="store_true",
        help="Create all test data",
    )

    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)

    if args.all or args.shapefile:
        create_test_shapefile(str(output_dir / "landuse.zip"))

    if args.all or args.geotiff:
        create_test_geotiff(str(output_dir / "elevation.tif"))

    if args.all or args.sld:
        create_test_sld(str(output_dir / "test.sld"))

    if args.all or args.mosaic:
        create_test_imagemosaic_dir(str(output_dir / "mosaic"))


if __name__ == "__main__":
    main()