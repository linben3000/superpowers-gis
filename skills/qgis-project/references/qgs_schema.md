# QGS/QGZ File Format Reference

## Overview

- **`.qgs`** - Plain XML project file (can be edited directly)
- **`.qgz`** - ZIP archive containing `.qgs` + optional `.qgd` (auxiliary data SQLite DB)

## QGZ Structure

```
project.qgz (ZIP archive)
├── project.qgs       # Main XML project file
└── project.qgd       # Auxiliary storage (optional, SQLite)
```

To extract: `unzip project.qgz -d unpacked/`

## QGS XML Structure

### Top-Level Elements

```xml
<qgis version="3.x" projectname="Project Title">
├── <qgis relativePaths="0" ...>        # Project settings
├── <projectlayers>                      # All map layers
│   └── <maplayer>                      # Individual layer
├── <layer-tree-group>                   # Layer panel hierarchy
├── <legend>                             # Legend settings
├── <mapcanvas>                          # Map view configuration
├── <projectlayers>                      # Layer definitions
├── <projectmetadata>                    # Project metadata
└── <relations>                          # Layer relationships
```

## Detailed Element Reference

### Root Element

```xml
<qgis version="3.28"                     # QGIS version (required)
      projectname="My Map Project"       # Project name
      relativePaths="0|1"               # Paths relative to project
      ...>
```

### Project Settings

```xml
<homePath path="C:/data/" />            # Project home directory
<title>Project Title</title>            # Display title
<author>Author Name</author>            # Author
<creationDate>2024-01-01</creationDate> # Creation date

<projectCrs>
  <spatialrefsys>
    <authid>EPSG:4326</authid>          # Authority:ID
    <description>WGS 84</description>    # CRS description
    <projectionauthid>epsg:4326</projectionauthid>
    <ellipsoidauthid>epsg:7030</ellipsoidauthid>
  </spatialrefsys>
</projectCrs>

<snaplist/>                              # Snapping settings
<relations/>                             # Layer relations
```

### Map Layer (`<maplayer>`)

Each layer has these sub-elements:

| Element | Required | Description |
|---------|----------|-------------|
| `<id>` | Yes | Unique layer ID |
| `<layername>` | Yes | Display name |
| `<datasource>` | Yes | Path or connection string |
| `<provider>` | Yes | Data provider type |
| `<srs>` | Yes | Spatial reference system |
| `<extent>` | No | Layer bounding box |
| `<geometry>` | No | Geometry type |
| `<renderer-v2>` | No | Symbology/renderer |

```xml
<maplayer type="vector"                  # vector, raster, plugin
          geometry="Polygon">            # Point, LineString, Polygon, None
  <id>layer_abc123</id>                 # Unique ID
  <layername>Districts</layername>       # Display name
  <datasource>/path/to/shapefile.shp</datasource>
  <provider encoding="UTF-8">ogr</provider>
  
  <srs>
    <spatialrefsys>
      <authid>EPSG:4326</authid>
      <proj4>+proj=longlat +datum=WGS84...</proj4>
      <srsid>3456</srsid>
    </spatialrefsys>
  </srs>
  
  <renderer-v2 type="singleSymbol" enabled="1">
    <!-- Symbology definition -->
  </renderer-v2>
</maplayer>
```

### Data Source Formats

#### Vector (OGR Provider)

```xml
<!-- ESRI Shapefile -->
<datasource>/path/to/file.shp</datasource>
<provider>ogr</provider>

<!-- GeoJSON -->
<datasource>/path/to/file.geojson</datasource>
<provider>ogr</provider>

<!-- PostgreSQL/PostGIS -->
<datasource>port=5432 host=localhost dbname='gis' user='user' sslmode=disable key='id' srid=4326 type=Polygon table="public"."districts" (geom)</datasource>
<provider>postgres</provider>
```

#### Raster (GDAL Provider)

```xml
<!-- GeoTIFF -->
<datasource>/path/to/raster.tif</datasource>
<provider>gdal</provider>

<!-- PNG/JPG with world file -->
<datasource>/path/to/image.png</datasource>
<provider>gdal</provider>
```

### Symbology (`<renderer-v2>`)

#### Single Symbol

```xml
<renderer-v2 type="singleSymbol" enabled="1" symbollevels="0">
  <symbols>
    <symbol type="fill" name="0">
      <layer pass="0" class="SimpleFill" enabled="1">
        <prop k="color" v="227,74,51,255"/>       # RGBA
        <prop k="outline_color" v="0,0,0,255"/>
        <prop k="outline_width" v="0.26"/>
        <prop k="outline_width_unit" v="MM"/>
        <prop k="style" v="solid"/>
      </layer>
    </symbol>
  </symbols>
</renderer-v2>
```

#### Categorized Symbol

```xml
<renderer-v2 type="categorizedSymbol" enabled="1" attr="region">
  <categories>
    <category symbol="1" value="North" label="North Region"/>
    <category symbol="2" value="South" label="South Region"/>
  </categories>
  <symbols>
    <symbol type="fill" name="1">
      <layer class="SimpleFill" .../>
    </symbol>
  </symbols>
</renderer-v2>
```

#### Graduated Symbol

```xml
<renderer-v2 type="graduatedSymbol" enabled="1" attr="population">
  <ranges>
    <range symbol="0" lower="0" upper="10000" label="0 - 10,000"/>
    <range symbol="1" lower="10000" upper="50000" label="10,000 - 50,000"/>
  </ranges>
  <symbols>
    <!-- symbol definitions -->
  </symbols>
</renderer-v2>
```

### Map Canvas (`<mapcanvas>`)

```xml
<mapcanvas name="mapcanvas" annotationsActive="0">
  <units>degrees</units>                    # meters, feet, degrees
  <extent>
    <xmin>100.0</xmin>
    <ymin>30.0</ymin>
    <xmax>110.0</xmax>
    <ymax>40.0</ymax>
  </extent>
  <rotation>0</rotation>
  <scale>50000</scale>
  <magnificationFactor>1.0</magnificationFactor>
  <destinationsrs>
    <spatialrefsys>
      <authid>EPSG:4326</authid>
    </spatialrefsys>
  </destinationsrs>
</mapcanvas>
```

### Layer Tree (`<layer-tree-group>`)

```xml
<layer-tree-group expanded="1" checked="Qt::Checked" name="My Group">
  <layer-tree-layer id="layer1" name="Layer 1" source="path/to/data"/>
  <layer-tree-layer id="layer2" name="Layer 2" source="path/to/data"/>
  
  <!-- Nested group -->
  <layer-tree-group name="Subgroup">
    <layer-tree-layer id="layer3" name="Layer 3"/>
  </layer-tree-group>
</layer-tree-group>
```

### Legend (`<legend>`)

```xml
<legend updateDrawingOrder="true">
  <legendlayer drawingOrder="-1" open="true" checked="Qt::Checked" name="Layer Name">
    <filegroup open="true" hidden="false">
      <legendlayerfile isInOverview="0" layerid="layer_id"/>
    </filegroup>
  </legendlayer>
</legend>
```

### Project Metadata

```xml
<projectmetadata>
  <metadata>
    <title>Project Title</title>
    <author>Author Name</author>
    <abstract>Project description...</abstract>
    <creationdate>2024-01-01</creationdate>
    <keywords>
      <keyword>GIS</keyword>
      <keyword>Map</keyword>
    </keywords>
  </metadata>
</projectmetadata>
```

## Common Operations

### Add Vector Layer

```xml
<maplayer type="vector" geometry="LineString">
  <id>new_layer_id</id>
  <layername>Roads</layername>
  <datasource>/path/to/roads.shp</datasource>
  <provider>ogr</provider>
  <srs>
    <spatialrefsys>
      <authid>EPSG:4326</authid>
    </spatialrefsys>
  </srs>
</maplayer>
```

### Change Data Source

Find and replace in `<datasource>` elements:

```python
# Python example
for datasource in root.findall('.//qgis:datasource', ns):
    if 'old_path' in datasource.text:
        datasource.text = datasource.text.replace('old_path', 'new_path')
```

### Modify CRS

Update the `<srs>` element within each layer.

## Provider Types Summary

| Provider | Description | Example Datasource |
|----------|-------------|-------------------|
| `ogr` | Vector formats | .shp, .geojson, .gml |
| `gdal` | Raster formats | .tif, .png, .jpg |
| `postgres` | PostgreSQL/PostGIS | connection string |
| `spatialite` | Spatialite DB | path to .sqlite |
| `wfs` | Web Feature Service | WFS URL |
| `wms` | Web Map Service | WMS URL |
| `arcgismapserver` | ArcGIS Map Service | URL |

## EPSG CRS Codes

Common coordinate systems:

| EPSG | Name | Type |
|------|------|------|
| 4326 | WGS 84 | Geographic |
| 3857 | Web Mercator | Projected |
| 4490 | China Geodetic CS 2000 | Geographic |
| 2433 | Beijing 1954 / Gaode | Projected |
| 2434 | Beijing 1954 / 3-degree GK | Projected |
