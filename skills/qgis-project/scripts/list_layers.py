#!/usr/bin/env python3
"""
List all layers in a QGIS project.

Usage:
    python list_layers.py project.qgs
    python list_layers.py project.qgs --format csv
"""

import argparse
import csv
import xml.etree.ElementTree as ET
import sys
from pathlib import Path
from typing import List, Dict, Optional


class LayerInfo:
    def __init__(self):
        self.id: str = ""
        self.name: str = ""
        self.provider: str = ""
        self.datasource: str = ""
        self.crs: str = ""
        self.type: str = ""
        self.geometry: str = ""


def parse_layer(layer_elem, ns) -> Optional[LayerInfo]:
    """Parse a single maplayer element."""
    info = LayerInfo()

    # Basic info
    elem_id = layer_elem.find("qgis:id", ns)
    info.id = elem_id.text if elem_id is not None else ""

    elem_name = layer_elem.find("qgis:layername", ns)
    info.name = elem_name.text if elem_name is not None else ""

    elem_provider = layer_elem.find("qgis:provider", ns)
    info.provider = elem_provider.text if elem_provider is not None else ""

    elem_datasource = layer_elem.find("qgis:datasource", ns)
    info.datasource = elem_datasource.text if elem_datasource is not None else ""

    # CRS
    srs = layer_elem.find(".//qgis:spatialrefsys", ns)
    if srs is not None:
        authid = srs.find("qgis:authid", ns)
        info.crs = authid.text if authid is not None else ""

    # Layer type (vector, raster)
    info.type = layer_elem.get("type", "unknown")

    # Geometry type
    geom_type = layer_elem.find(".//qgis:geometryType", ns)
    if geom_type is not None:
        info.geometry = geom_type.text or ""

    return info


def list_layers(qgs_path: str, output_format: str = "text") -> List[LayerInfo]:
    """Extract layer information from QGS file."""
    qgs_path = Path(qgs_path)

    if not qgs_path.exists():
        raise FileNotFoundError(f"File not found: {qgs_path}")

    tree = ET.parse(qgs_path)
    root = tree.getroot()

    # Try QGIS namespace first
    ns = {"qgis": "http://qgis.org/project/1.0"}

    layers = []
    for layer in root.findall(".//qgis:maplayer", ns):
        info = parse_layer(layer, ns)
        if info:
            layers.append(info)

    # If no namespace found, try without
    if not layers:
        ns_simple = {}
        for layer in root.findall(".//maplayer"):
            info = parse_layer(layer, ns_simple)
            if info:
                layers.append(info)

    return layers


def print_text(layers: List[LayerInfo]) -> None:
    """Print layers in text format."""
    print(f"{'Name':<30} {'Type':<10} {'Provider':<12} {'CRS':<15} {'Datasource'}")
    print("-" * 100)

    for layer in layers:
        datasource = (
            layer.datasource[:40] + "..."
            if len(layer.datasource) > 40
            else layer.datasource
        )
        print(
            f"{layer.name:<30} {layer.type:<10} {layer.provider:<12} {layer.crs:<15} {datasource}"
        )


def print_csv(layers: List[LayerInfo], output_file: str = None) -> None:
    """Print layers in CSV format."""
    fieldnames = ["name", "id", "type", "geometry", "provider", "crs", "datasource"]

    if output_file:
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for layer in layers:
                writer.writerow(
                    {
                        "name": layer.name,
                        "id": layer.id,
                        "type": layer.type,
                        "geometry": layer.geometry,
                        "provider": layer.provider,
                        "crs": layer.crs,
                        "datasource": layer.datasource,
                    }
                )
        print(f"CSV written to: {output_file}")
    else:
        writer = csv.writer(sys.stdout)
        writer.writerow(fieldnames)
        for layer in layers:
            writer.writerow(
                [
                    layer.name,
                    layer.id,
                    layer.type,
                    layer.geometry,
                    layer.provider,
                    layer.crs,
                    layer.datasource,
                ]
            )


def print_json(layers: List[LayerInfo]) -> None:
    """Print layers in JSON format."""
    import json

    data = []
    for layer in layers:
        data.append(
            {
                "name": layer.name,
                "id": layer.id,
                "type": layer.type,
                "geometry": layer.geometry,
                "provider": layer.provider,
                "crs": layer.crs,
                "datasource": layer.datasource,
            }
        )

    print(json.dumps(data, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="List layers in QGIS project")
    parser.add_argument("input", help="Input .qgs or .qgz file")
    parser.add_argument(
        "--format",
        choices=["text", "csv", "json"],
        default="text",
        help="Output format",
    )
    parser.add_argument("--output", help="Output file (for CSV)")

    args = parser.parse_args()

    # Handle QGZ by extracting first
    input_path = Path(args.input)
    if input_path.suffix.lower() == ".qgz":
        import zipfile
        import tempfile

        with zipfile.ZipFile(input_path, "r") as zf:
            # Find .qgs
            qgs_name = None
            for name in zf.namelist():
                if name.endswith(".qgs"):
                    qgs_name = name
                    break

            if not qgs_name:
                print("Error: No .qgs file found in QGZ")
                return 1

            # Extract to temp file
            with tempfile.NamedTemporaryFile(suffix=".qgs", delete=False) as tmp:
                tmp.write(zf.read(qgs_name))
                input_path = tmp.name

    try:
        layers = list_layers(input_path)

        print(f"Found {len(layers)} layer(s):\n")

        if args.format == "text":
            print_text(layers)
        elif args.format == "csv":
            print_csv(layers, args.output)
        elif args.format == "json":
            print_json(layers)

        # Summary
        print(f"\n--- Summary ---")
        providers = {}
        crs_set = set()
        for layer in layers:
            providers[layer.provider] = providers.get(layer.provider, 0) + 1
            if layer.crs:
                crs_set.add(layer.crs)

        print(f"Providers: {providers}")
        print(f"CRS used: {sorted(crs_set)}")

    finally:
        # Clean up temp file if created
        if str(input_path).startswith(tempfile.gettempdir()):
            Path(input_path).unlink()

    return 0


if __name__ == "__main__":
    sys.exit(main())
