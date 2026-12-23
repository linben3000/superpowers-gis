# MBTiles & Vector Tiles Guide

Working with MBTiles format for vector tile storage.

## What is MBTiles?

MBTiles is a specification for storing map tiles in a SQLite database. Commonly used for:
- Offline map caches
- Mobile apps
- Map tile distribution
- Vector tiles storage

## MBTiles Structure

```sql
-- Metadata table
CREATE TABLE metadata (
    name TEXT UNIQUE NOT NULL,
    value TEXT
);

-- Tiles table
CREATE TABLE tiles (
    zoom_level INTEGER,
    tile_column INTEGER,
    tile_row INTEGER,
    tile_data BLOB,
    UNIQUE(zoom_level, tile_column, tile_row)
);

-- Index for fast lookup
CREATE UNIQUE INDEX tile_index ON tiles (zoom_level, tile_column, tile_row);
```

## Common Metadata

| Name | Value | Description |
|------|-------|-------------|
| name | "OpenMapTiles" | Dataset name |
| type | "baselayer" | Layer type |
| version | "3.13.0" | Schema version |
| description | "..." | Description |
| attribution | "OpenStreetMap contributors" | Attribution |
| minzoom | 0 | Minimum zoom |
| maxzoom | 14 | Maximum zoom |
| bounds | "-180,-85,180,85" | Bounding box |
| center | "0,0,0" | Center point |

---

## Creating MBTiles

### Using Tippecanoe (PBF to MBTiles)

```bash
# Basic conversion
tippecanoe -o output.mbtiles input.osm.pbf

# With zoom levels
tippecanoe -o output.mbtiles \
    --minimum-zoom=0 \
    --maximum-zoom=14 \
    input.osm.pbf

# Preserve all attributes
tippecanoe -o output.mbtiles \
    --drop-densest-as-needed \
    --extend-zooms-if-still-dropping \
    input.osm.pbf

# With specific layer name
tippecanoe -o output.mbtiles \
    --layer=osm \
    input.osm.pbf
```

### Using ogr2ogr

```bash
# From GeoPackage to MBTiles
ogr2ogr -f MBTiles output.mbtiles input.gpkg

# With zoom level
ogr2ogr -f MBTiles -doo ZOOM_LEVEL=10 output.mbtiles input.gpkg
```

### Using Python

```python
import sqlite3

conn = sqlite3.connect('output.mbtiles')
cursor = conn.cursor()

# Create tables
cursor.executescript('''
    CREATE TABLE IF NOT EXISTS metadata (name TEXT, value TEXT);
    CREATE TABLE IF NOT EXISTS tiles (
        zoom_level INTEGER,
        tile_column INTEGER,
        tile_row INTEGER,
        tile_data BLOB
    );
    CREATE UNIQUE INDEX idx ON tiles (zoom_level, tile_column, tile_row);
''')

# Add metadata
cursor.execute("INSERT INTO metadata VALUES ('name', 'My Map')")
cursor.execute("INSERT INTO metadata VALUES ('version', '1.0')")
cursor.execute("INSERT INTO metadata VALUES ('minzoom', '0')")
cursor.execute("INSERT INTO metadata VALUES ('maxzoom', '14')")

conn.commit()
conn.close()
```

---

## Reading MBTiles

### Python with sqlite3

```python
import sqlite3
import zlib

def get_tile(zoom, x, y):
    """Get tile from MBTiles (TMS coordinates)"""
    conn = sqlite3.connect('map.mbtiles')
    cursor = conn.cursor()
    
    # Flip Y for TMS to XYZ conversion
    tile_row = (2 ** zoom) - 1 - y
    
    cursor.execute('''
        SELECT tile_data FROM tiles 
        WHERE zoom_level=? AND tile_column=? AND tile_row=?
    ''', (zoom, x, tile_row))
    
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return result[0]
    return None

# Query metadata
conn = sqlite3.connect('map.mbtiles')
cursor = conn.cursor()
cursor.execute("SELECT name, value FROM metadata")
for name, value in cursor.fetchall():
    print(f"{name}: {value}")
conn.close()
```

### Using mbutil

```bash
# Install mbutil
pip install mbutil

# Extract tiles
mb-util map.mbtiles output_directory/

# Create from directory
mb-util input_directory/ output.mbtiles
```

---

## Vector Tiles vs Raster Tiles

| Feature | Vector Tiles | Raster Tiles |
|---------|-------------|---------------|
| Format | Protobuf (pbf) | PNG/JPEG |
| Size | Smaller | Larger |
| Styling | Client-side | Pre-rendered |
| Interactivity | Full | None |
| Rendering | MapLibre/Mapbox | Static image |

---

## Vector Tile Layers

Common layers in OpenMapTiles:

| Layer | Geometry | Content |
|-------|----------|---------|
| water | Polygon | Lakes, rivers |
| landcover | Polygon | Forest, grass |
| landuse | Polygon | Parks, urban |
| mountain_peak | Point | Mountain peaks |
| place | Point | Cities, towns |
| country | Polygon | Country boundaries |
| marine | Polygon | Oceans, seas |
| transport | Line | Roads, paths |
| building | Polygon | Buildings |
| waterway | Line | Rivers, canals |
| park | Polygon | Parks, forests |
| boundary | Line | Administrative |
| aeroway | Line | Airport runways |
| rail | Line | Railways |
| road | Line | All roads |
| bridge | Line | Bridges |
| tunnel | Line | Tunnels |
| housenumber | Point | House numbers |
| highway | Line | Highway labels |

---

## Tile Coordinate Conversion

### XYZ to TMS

```python
def xyz_to_tms(x, y, z):
    """Convert XYZ to TMS coordinates"""
    tms_y = (2 ** z) - 1 - y
    return x, tms_y, z

# Example
x, y, z = 523, 379, 10
tms_x, tms_y, tms_z = xyz_to_tms(x, y, z)
```

### Bounds Calculation

```python
def tile_bounds(x, y, z):
    """Calculate tile bounding box"""
    n = 2 ** z
    lon_min = x / n * 360 - 180
    lon_max = (x + 1) / n * 360 - 180
    lat_max = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    lat_min = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + 1) / n))))
    return lon_min, lat_min, lon_max, lat_max
```

---

## Optimization Tips

1. **Index tiles** - Create indexes on zoom_level, tile_column, tile_row
2. **Compress** - Enable SQLite compression
3. **Vacuum** - Periodically run `VACUUM`
4. **Batch insert** - Use transactions for bulk inserts

```python
# Optimize MBTiles
conn.execute("PRAGMA synchronous = OFF")
conn.execute("PRAGMA journal_mode = WAL")
conn.execute("PRAGMA cache_size = 10000")
```
