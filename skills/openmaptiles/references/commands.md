# OpenMapTiles Makefile Commands Reference

## Database Commands

| Command | Description |
|---------|-------------|
| `make start-db` | Start PostgreSQL container |
| `make stop-db` | Stop PostgreSQL container |
| `make restart-db` | Restart PostgreSQL container |
| `make destroy-db` | Remove database and all data |
| `make psql` | Open interactive SQL console |
| `make list-tables` | List all database tables |
| `make list-views` | List all database views |
| `make vacuum-db` | VACUUM ANALYZE database |
| `make analyze-db` | ANALYZE database statistics |

## Data Import Commands

| Command | Description |
|---------|-------------|
| `make import-data` | Import Natural Earth data |
| `make import-osm` | Import OSM PBF data |
| `make import-wikidata` | Import Wikidata multilingual labels |
| `make import-sql` | Apply layer SQL functions |
| `make import-diff` | Apply incremental updates |

## Tile Generation Commands

| Command | Description |
|---------|-------------|
| `make generate-tiles-pg` | Generate tiles using PostGIS (recommended) |
| `make generate-tiles` | Generate tiles using Mapnik (deprecated) |
| `make generate-changed-tiles` | Generate only changed tiles |
| `make generate-bbox-file` | Compute bounding box from data |

## Download Commands

| Command | Description |
|---------|-------------|
| `make download area=<name>` | Download OSM PBF for region |
| `make list-geofabrik` | List available Geofabrik regions |
| `make list-bbbike` | List available BBBike regions |

## Server Commands

| Command | Description |
|---------|-------------|
| `make start-postserve` | Start dynamic tile server (:8090) |
| `make start-tileserver` | Start tileserver-gl (:8080) |
| `make start-maputnik` | Start Maputnik editor (:8088) |
| `make stop-servers` | Stop all servers |

## Build Commands

| Command | Description |
|---------|-------------|
| `make clean` | Clean build artifacts |
| `make` | Generate build files (mapping.yaml, SQL) |
| `make build-style` | Build map styles |
| `make generate-devdoc` | Generate documentation graphs |
| `make generate-qa` | Generate layer statistics |

## Development Commands

| Command | Description |
|---------|-------------|
| `make bash` | Open interactive container shell |
| `make test-sql` | Run SQL unit tests |
| `make docker-build` | Build Docker images locally |

## Update Commands

| Command | Description |
|---------|-------------|
| `make start-update-osm` | Start OSM replication service |
| `make stop-update-osm` | Stop OSM replication service |
| `make init-update-osm` | Initialize OSM replication |
| `make import-diff` | Import latest diff |

## Environment Variables

Set these in `.env` file:

```bash
PGDATABASE=openmaptiles     # Database name
PGUSER=openmaptiles         # Database user
PGPASSWORD=openmaptiles     # Database password
PGHOST=postgres            # Database host
PGPORT=5432                # Database port
MIN_ZOOM=0                 # Minimum zoom level
MAX_ZOOM=14                # Maximum zoom level
BBOX=-180.0,-85.0511,180.0,85.0511  # Bounding box
DIFF_MODE=false            # Enable diff mode
TOOLS_VERSION=7.2         # Tools version
```

## Quick Reference

```bash
# Complete workflow
make clean && make
make start-db
make import-data
make download area=albania
make import-osm
make import-wikidata
make import-sql
make generate-tiles-pg

# After modifying layers
make clean && make && make import-sql
```
