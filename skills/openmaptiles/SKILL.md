---
name: openmaptiles
description: |
  OpenMapTiles skill for generating vector map tiles from OpenStreetMap data.
  Use this skill whenever working with OpenMapTiles, including:
  - Generating vector tiles (MBTiles) from OSM data
  - Importing or managing OSM/Natural Earth geographic data
  - Customizing or creating map layers (modifying mapping.yaml, SQL files)
  - Configuring multi-language support with Wikidata
  - Starting or configuring tile servers (postserve, tileserver-gl, maputnik)
  - Debugging data import or tile generation issues
  - Using Makefile commands for build automation
  - Working with docker-compose services for OpenMapTiles
  - Any question about OpenMapTiles schema, layers, or workflows
  Make sure to use this skill for any OpenMapTiles-related task, even if not explicitly requested.
---

# OpenMapTiles Skill

## Project Overview

OpenMapTiles is an open-source vector tile schema based on OpenStreetMap data. It provides a complete pipeline for generating vector tiles (.mbtiles) from OSM data with multi-language support (100+ languages).

## Project Structure

```
openmaptiles/
├── .env                    # Environment configuration (DB, zoom, bbox)
├── Makefile                # Main build automation (all make targets)
├── docker-compose.yml      # Docker services definition
├── openmaptiles.yaml       # Tileset definition with 16 layers
├── quickstart.sh           # Automated tile generation script
├── layers/                 # Map layers directory
│   ├── transportation/    # Roads, railways
│   ├── building/          # Buildings
│   ├── water/            # Oceans, lakes, rivers
│   ├── landcover/        # Vegetation, snow
│   ├── place/            # Cities, towns, villages
│   ├── poi/              # Points of interest
│   └── ...               # Other layers
├── style/                  # Map styling files
└── tests/                  # SQL unit tests
```

## Key Configuration

### Environment Variables (.env)
```
PGDATABASE=openmaptiles     # Database name
PGUSER=openmaptiles         # Database user
PGPASSWORD=openmaptiles     # Database password
PGHOST=postgres            # Database host
PGPORT=5432                # Database port
MIN_ZOOM=0                 # Minimum zoom level
MAX_ZOOM=14                # Maximum zoom level
BBOX=-180.0,-85.0511,180.0,85.0511  # Bounding box
DIFF_MODE=false            # Incremental update mode
```

### Docker Services
| Service | Port | Purpose |
|---------|------|---------|
| postgres | 5432 | PostgreSQL with PostGIS |
| openmaptiles-tools | - | Main tools container |
| generate-vectortiles | - | Tile generation |
| postserve | 8090 | Dynamic tile server |
| tileserver-gl | 8080 | Full tile server |
| maputnik_editor | 8088 | Visual map editor |

## Common Workflows

### 1. Complete Tile Generation Pipeline

```bash
# Full pipeline
make clean                  # Clean build artifacts
make                        # Generate build files (mapping.yaml, SQL)
make start-db               # Start PostgreSQL container
make import-data            # Import Natural Earth data
make download area=<region> # Download OSM PBF file (e.g., albania, monaco)
make import-osm             # Import OSM data
make import-wikidata        # Import multilingual labels
make import-sql             # Apply layer SQL functions
make generate-bbox-file     # Compute bounding box
make generate-tiles-pg      # Generate MBTiles using ST_MVT
```

### 2. Quickstart (Automated)
```bash
./quickstart.sh             # Default: Albania
./quickstart.sh monaco     # Monaco
./quickstart.sh berlin     # Berlin
./quickstart.sh europe     # Europe (large!)
./quickstart.sh planet     # Planet (very large!)
```

### 3. Database Management
```bash
make start-db              # Start PostgreSQL
make stop-db               # Stop PostgreSQL
make destroy-db            # Remove database and data
make psql                  # Interactive SQL console
make list-tables           # List all tables
make list-views            # List all views
make vacuum-db             # VACUUM ANALYZE
make analyze-db            # ANALYZE
```

### 4. Data Import
```bash
make import-data           # Natural Earth + OSM water
make import-osm            # Import OSM PBF
make import-wikidata       # Wikidata labels
make import-sql            # Apply layer SQL
make import-diff           # Apply updates (DIFF_MODE=true)
```

### 5. Tile Generation
```bash
make generate-tiles-pg     # Generate using PostGIS (recommended)
make generate-tiles        # Legacy Mapnik method (deprecated)
make generate-changed-tiles # Generate only changed tiles
```

### 6. Server Management
```bash
make start-postserve       # Start dynamic tile server (:8090)
make start-tileserver      # Start full tile server (:8080)
make start-maputnik        # Start visual editor (:8088)
```

### 7. Layer Modification Workflow
```bash
# After modifying mapping.yaml (OSM tags)
make clean && make
make import-osm

# After modifying layer SQL
make clean && make
make import-sql

# After modifying styles
make build-style
```

### 8. Update/Replication Workflow
```bash
# Enable DIFF_MODE in .env: DIFF_MODE=true
make start-update-osm       # Start continuous update service
make import-diff           # Apply incremental updates
make generate-changed-tiles # Regenerate only changed tiles
```

## Layer Structure

Each layer in `layers/` contains:

1. **`layer.yaml`** - Layer definition with:
   - `id`: Unique layer identifier
   - `description`: Documentation
   - `fields`: Output fields
   - `datasource.query`: SQL query for tile generation
   - `schema`: SQL files to run

2. **`mapping.yaml`** - OSM tag mapping for Imposm3:
   - Defines which OSM features to extract
   - Specifies column mappings
   - Includes generalization tables

3. **`*.sql`** - PostgreSQL functions:
   - Data transformation
   - Layer-specific logic
   - Zoom-based filtering

4. **`style.json`** - Cartographic styling

## Available Layers

| Layer | Description |
|-------|-------------|
| water | Oceans, lakes, rivers |
| waterway | Rivers, streams |
| landcover | Vegetation, snow, ice |
| landuse | Urban areas, forests |
| mountain_peak | Peaks and summits |
| park | Parks and protected areas |
| boundary | Administrative boundaries |
| aeroway | Airport runways, taxiways |
| transportation | Roads, railways (main layer) |
| building | Buildings |
| water_name | Lake/river names |
| transportation_name | Road names |
| place | Cities, towns, villages |
| housenumber | House numbers |
| poi | Points of interest |
| aerodrome_label | Airport labels |

## Troubleshooting

### Common Issues

1. **Database connection failed**
   ```bash
   make start-db
   make psql  # Test connection
   ```

2. **Import fails**
   ```bash
   make destroy-db && make start-db
   make import-data
   make import-osm
   ```

3. **Tiles not generating**
   ```bash
   # Check bounding box
   cat bbox.txt
   # Verify data exists
   make list-tables
   # Check logs
   docker-compose logs generate-vectortiles
   ```

4. **Out of memory during tile generation**
   ```bash
   # Reduce MAX_ZOOM in .env
   # Or use area= flag for smaller region
   ```

### Debug Commands
```bash
make bash                  # Interactive container shell
make list-tables           # List database tables
make list-views            # List database views
make test-sql              # Run SQL unit tests
make generate-qa           # Layer statistics
```

## Data Sources

1. **OpenStreetMap** - Primary data source (PBF extracts)
2. **Natural Earth** - Low-zoom boundaries, countries
3. **OSM Lake Labels** - Lake name labels
4. **Wikidata** - Multilingual name translations

## Key Technologies

| Component | Technology |
|-----------|------------|
| Database | PostgreSQL + PostGIS |
| OSM Import | Imposm3 |
| Tile Generation | PostGIS ST_MVT() |
| Vector Format | Mapbox MVT (.mbtiles) |
| Container | Docker + Docker Compose |
| Build System | Make |

## Best Practices

1. **Always run `make clean && make`** after modifying layer definitions
2. **Use `make import-sql`** after modifying SQL functions
3. **Start with sm
