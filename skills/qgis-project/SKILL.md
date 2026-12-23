---
name: qgis-project
description: "Use this skill whenever working with QGIS project files (.qgs, .qgz) or QGIS layer files (.qlr, .qml). Triggers include: 'QGIS project', '.qgs file', '.qgz file', 'QGIS layer', 'batch modify QGIS layers', 'extract layer list', 'QGIS symbology', 'layer styles', or any request to create, read, edit, or analyze QGIS project configurations. Also use when the user mentions GIS project management, layer datasource modification, or map project automation. Do NOT use for general GIS analysis, spatial queries, or QGIS plugins unless related to project file manipulation."
---

# QGIS Project File Operations

## Overview

QGIS project files store complete map project configurations including layers, styles, symbology, and map settings.

- **`.qgs`** - Plain XML project file
- **`.qgz`** - Compressed archive (ZIP) containing .qgs + optional .qgd (auxiliary SQLite database)

## Quick Reference

| Task | Command |
|------|---------|
| Unpack .qgz to .qgs | `python scripts/unpack.py project.qgz unpacked/` |
| Repack to .qgz | `python scripts/repack.py unpacked/ project.qgz` |
| Read layer info | `python scripts/list_layers.py project.qgs` |
| Validate XML | `python scripts/validate.py project.qgs` |
| Convert .qgs to .qgz | `python scripts/convert.py --to-qgz file.qgs` |
| Convert .qgz to .qgs | `python scripts/convert.py --to-qgs file.qgz` |

---

## Understanding QGS XML Structure

See `references/qgs_schema.md` for detailed schema reference.

### Key XML Elements

```xml
<qgis version="3.28">           <!-- Root with QGIS version -->
  <projectlayers>               <!-- All map layers -->
    <maplayer>                  <!-- Individual layer -->
      <id>layer_uuid</id>
      <datasource>path/to/data</datasource>
      <layername>Layer Name</layername>
      <provider>ogr</provider>
      <srs>                      <!-- Spatial reference -->
        <spatialrefsys>
          <authid>EPSG:4326</authid>
        </spatialrefsys>
      </srs>
    </maplayer>
  </projectlayers>
  <layer-tree-group>            <!-- Layer panel hierarchy -->
  <mapcanvas>                   <!-- Map view settings -->
  <legend>                      <!-- Layer visibility -->
  <projectmetadata>             <!-- Project info -->
</qgis>
```

### Common Layer Providers

| Provider | Data Type |
|----------|-----------|
| `ogr` | Vector (ESRI Shapefile, GeoJSON, GML, etc.) |
| `gdal` | Raster (GeoTIFF, JPG, PNG, etc.) |
| `postgres` | PostGIS database |
| `spatialite` | Spatialite database |
| `wfs` | Web Feature Service |
| `arcgismapserver` | ArcGIS Map Service |

---

## Reading QGIS Projects

### Extract All Layers

```python
import xml.etree.ElementTree as ET

tree = ET.parse('project.qgs')
root = tree.getroot()

ns = {'qgis': 'http://qgis.org/project/1.0'}

for layer in root.findall('.//qgis:maplayer', ns):
    layer_id = layer.find('qgis:id', ns).text
    name = layer.find('qgis:layername', ns).text
    datasource = layer.find('qgis:datasource', ns).text
    provider = layer.find('qgis:provider', ns).text
    print(f"{name} ({provider}): {datasource}")
```

### Get Project CRS and Extent

```python
# CRS
srs = root.find('.//qgis:srs/qgis:spatialrefsys', ns)
crs_authid = srs.find('qgis:authid', ns).text if srs is not None else "Unknown"

# Extent
extent = root.find('.//qgis:extent', ns)
if extent is not None:
    xmin = extent.find('qgis:xmin', ns).text
    ymin = extent.find('qgis:ymin', ns).text
    xmax = extent.find('qgis:xmax', ns).text
    ymax = extent.find('qgis:ymax', ns).text
    print(f"Extent: {xmin},{ymin} to {xmax},{ymax}")
```

---

## Editing QGIS Projects

### Workflow

1. **Unpack** the project (especially for .qgz)
2. **Edit** the .qgs XML directly
3. **Validate** the XML structure
4. **Repack** if working with .qgz

### Common Edits

#### Change Layer Data Source

```python
# Find and replace datasource
for layer in root.findall('.//qgis:datasource', ns):
    if 'old_path' in layer.text:
        layer.text = layer.text.replace('old_path', 'new_path')
```

#### Add New Layer

```xml
<maplayer type="vector" geometry="Polygon">
  <id>new_layer_id</id>
  <datasource>/path/to/shapefile.shp</datasource>
  <layername>New Layer</layername>
  <provider>ogr</provider>
  <srs>
    <spatialrefsys>
      <authid>EPSG:4326</authid>
    </spatialrefsys>
  </srs>
</maplayer>
```

#### Remove Layer

```python
for layer in root.findall('.//qgis:maplayer', ns):
    if layer.find('qgis:id', ns).text == 'layer_to_remove':
        layer.getparent().remove(layer)
```

#### Change Layer Style (Renderer)

QGIS uses different renderer types:
- `singleSymbol` - All features same style
- `categorizedSymbol` - Based on attribute values
- `graduatedSymbol` - Numeric ranges
- `ruleBased` - Custom rule definitions

```xml
<renderer-v2 type="singleSymbol" enabled="1">
  <symbols>
    <symbol type="fill">
      <layer>
        <prop k="color" v="255,0,0,255"/>
        <prop k="outline_color" v="0,0,0,255"/>
      </layer>
    </symbol>
  </symbols>
</renderer-v2>
```

---

## Creating New QGIS Projects

### Minimal QGS Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<qgis version="3.28" projectname="My Project">
  <homePath path=""/>
  <title>My Project</title>
  <autotransaction active="0"/>
  <evaluateDefaultValues active="0"/>
  <trustActiveLayer active="0"/>
  
  <projectCrs>
    <spatialrefsys>
      <authid>EPSG:4326</authid>
      <description>WGS 84</description>
      <projectionauthid>epsg:4326</projectionauthid>
      <ellipsoidauthid>epsg:7030</ellipsoidauthid>
    </spatialrefsys>
  </projectCrs>
  
  <layer-tree-group expanded="1" checked="Qt::Checked" name="">
    <custom-order enabled="0"/>
  </layer-tree-group>
  
  <legend updateDrawingOrder="true"/>
  
  <mapcanvas name="mapcanvas" annotationsActive="0">
    <units>degrees</units>
    <extent>
      <xmin>100</xmin>
      <ymin>30</ymin>
      <xmax>110</xmax>
      <ymax>40</ymax>
    </extent>
    <rotation>0</rotation>
    <destinationsrs>
      <spatialrefsys>
        <authid>EPSG:4326</authid>
      </spatialrefsys>
    </destinationsrs>
  </mapcanvas>
  
  <projectmetadata>
    <projectlayers/>
  </projectmetadata>
</qgis>
```

### Generate Unique Layer ID

```python
import uuid
layer_id = f"layer_{uuid.uuid4().hex[:8]}"
```

---

## Batch Operations

### Batch Replace Data Sources

```python
# Replace all occurrences of a path prefix
old_prefix = "/old/server/path/"
new_prefix = "D:/Data/GIS/"

for datasource in root.findall('.//qgis:datasource', ns):
    if datasource.text and old_prefix in datasource.text:
        datasource.text = datasource.text.replace(old_prefix, new_prefix)
```

### List All Unique CRS Used

```python
crs_set = set()
for srs in root.findall('.//qgis:spatialrefsys', ns):
    authid = srs.find('qgis:authid', ns)
    if authid is not None:
        crs_set.add(authid.text)
print(f"Unique CRS: {sorted(crs_set)}")
```

### Export Layer List to CSV

```python
import csv

with open('layers.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Name', 'ID', 'Provider', 'Source', 'CRS'])
    
    for layer in root.findall('.//qgis:maplayer', ns):
        name = layer.find('qgis:layername', ns)
        layer_id = layer.find('qgis:id', ns)
        provider = layer.find('qgis:provider', ns)
        datasource = layer.find('qgis:datasource', ns)
        srs = layer.find('.//qgis:authid', ns)
        
        writer.writerow([
            name.text if name is not None else '',
            layer_id.text if layer_id is not None else '',
            provider.text if provider is not None else '',
            datasource.text if datasource is not None else '',
            srs.text if srs is not None else ''
        ])
```

---

## Validation

Always validate after editing:

```bash
python scripts/validate.py project.qgs
```

Common issues:
- Missing required elements (`id`, `layername`, `datasource`)
- Invalid XML syntax
- Duplicate layer IDs
- Broken CRS references

---

## Script Reference

Scripts are in `scripts/` directory:

| Script | Purpose |
|--------|---------|
| `unpack.py` | Extract .qgz to folder |
| `repack.py` | Repack folder to .qgz |
| `validate.py` | Validate QGS XML structure |
| `convert.py` | Convert between .qgs and .qgz |
| `list_layers.py` | List all layers in project |

Run scripts from skill directory:
```bash
cd "C:/Users/linbe/.config/opencode/skills/qgis-project"
python scripts/unpack.py input.qgz output/
```
