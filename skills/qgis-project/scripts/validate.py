#!/usr/bin/env python3
"""
Validate QGIS project XML structure.

Usage:
    python validate.py project.qgs
"""

import argparse
import xml.etree.ElementTree as ET
import sys
from pathlib import Path
from typing import List, Tuple


class QGSValidator:
    def __init__(self, qgs_path: str):
        self.qgs_path = Path(qgs_path)
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.layer_ids: set = set()

        # QGIS namespace
        self.ns = {"qgis": "http://qgis.org/project/1.0"}

    def validate(self) -> bool:
        """Run all validation checks."""
        print(f"Validating: {self.qgs_path}")

        # Check file exists
        if not self.qgs_path.exists():
            self.errors.append(f"File not found: {self.qgs_path}")
            return False

        # Parse XML
        try:
            self.tree = ET.parse(self.qgs_path)
            self.root = self.tree.getroot()
        except ET.ParseError as e:
            self.errors.append(f"XML parse error: {e}")
            return False

        # Run checks
        self._check_root_element()
        self._check_projectlayers()
        self._check_layer_ids()
        self._check_required_layer_fields()
        self._check_crs()
        self._check_datasources()

        # Print results
        self._print_results()

        return len(self.errors) == 0

    def _check_root_element(self):
        """Check root qgis element."""
        tag = self.root.tag
        if not tag.startswith("{"):
            # No namespace - might work but unusual
            self.warnings.append("No QGIS namespace found in root element")
        elif "qgis.org" not in tag:
            self.errors.append(f"Unexpected namespace: {tag}")

        version = self.root.get("version")
        if version:
            print(f"  QGIS version: {version}")

    def _check_projectlayers(self):
        """Check projectlayers element."""
        layers = self.root.find(".//qgis:projectlayers", self.ns)
        if layers is None:
            # Try without namespace
            layers = self.root.find(".//projectlayers")

        if layers is None:
            self.warnings.append("No <projectlayers> element found")

    def _check_layer_ids(self):
        """Check for duplicate layer IDs."""
        for layer in self.root.findall(".//qgis:maplayer", self.ns):
            layer_id = layer.find("qgis:id", self.ns)
            if layer_id is not None and layer_id.text:
                if layer_id.text in self.layer_ids:
                    self.errors.append(f"Duplicate layer ID: {layer_id.text}")
                self.layer_ids.add(layer_id.text)

    def _check_required_layer_fields(self):
        """Check each layer has required fields."""
        required_fields = ["id", "layername", "datasource", "provider"]

        for i, layer in enumerate(self.root.findall(".//qgis:maplayer", self.ns)):
            layer_name = layer.find("qgis:layername", self.ns)
            name = layer_name.text if layer_name is not None else f"Layer {i + 1}"

            for field in required_fields:
                elem = layer.find(f"qgis:{field}", self.ns)
                if elem is None:
                    self.errors.append(f"{name}: Missing required field <{field}>")
                elif not elem.text:
                    self.warnings.append(f"{name}: Empty <{field}>")

    def _check_crs(self):
        """Check CRS definitions."""
        for layer in self.root.findall(".//qgis:maplayer", self.ns):
            layer_name = layer.find("qgis:layername", self.ns)
            name = layer_name.text if layer_name is not None else "Unknown"

            srs = layer.find(".//qgis:spatialrefsys", self.ns)
            if srs is not None:
                authid = srs.find("qgis:authid", self.ns)
                if authid is None or not authid.text:
                    self.warnings.append(f"{name}: Missing CRS authid")

    def _check_datasources(self):
        """Check data sources for common issues."""
        for layer in self.root.findall(".//qgis:maplayer", self.ns):
            datasource = layer.find("qgis:datasource", self.ns)
            if datasource is not None and datasource.text:
                # Check for Windows paths in Unix context or vice versa
                path = datasource.text
                if "/" in path and "\\" in path:
                    self.warnings.append(f"Mixed path separators in: {path[:50]}...")

    def _print_results(self):
        """Print validation results."""
        print()

        if self.warnings:
            print("Warnings:")
            for w in self.warnings:
                print(f"  - {w}")
            print()

        if self.errors:
            print("Errors:")
            for e in self.errors:
                print(f"  - {e}")
            print()

        if not self.errors and not self.warnings:
            print("Validation passed!")

        print(f"Total layers: {len(self.layer_ids)}")


def main():
    parser = argparse.ArgumentParser(description="Validate QGIS project file")
    parser.add_argument("input", help="Input .qgs file")
    parser.add_argument(
        "--strict", action="store_true", help="Treat warnings as errors"
    )

    args = parser.parse_args()

    validator = QGSValidator(args.input)
    is_valid = validator.validate()

    if not is_valid:
        return 1

    if args.strict and validator.warnings:
        print("\nStrict mode: treating warnings as errors")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
