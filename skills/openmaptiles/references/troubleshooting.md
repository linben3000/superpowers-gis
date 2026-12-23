# OpenMapTiles Troubleshooting Guide

## Database Issues

### Database Connection Failed

**Symptom**: Cannot connect to PostgreSQL database

**Solutions**:
```bash
# Check if PostgreSQL is running
docker-compose ps

# Start PostgreSQL
make start-db

# Test connection
make psql

# Check logs
docker-compose logs postgres
```

### Database Out of Disk Space

**Symptom**: Import fails with disk space error

**Solutions**:
```bash
# Clean Docker volumes
docker-compose down -v

# Clean up old tiles
rm -f data/*.mbtiles

# Prune Docker system
docker system prune -a
```

### Database Lock Timeout

**Symptom**: Queries fail with "lock timeout" error

**Solutions**:
```bash
# Wait for concurrent operations to finish
# Or stop other make commands
make stop-db && make start-db
```

## Import Issues

### OSM Import Fails

**Symptom**: `make import-osm` fails

**Solutions**:
```bash
# Reset database
make destroy-db
make start-db

# Reimport data
make import-data
make import-osm
```

### PBF Download Fails

**Symptom**: Cannot download OSM extract

**Solutions**:
```bash
# Check available regions
make list-geofabrik

# Download manually
wget https://download.geofabrik.de/<region>.osm.pbf

# Place in data/ directory
mv <file>.osm.pbf data/
```

### Wikidata Import Fails

**Symptom**: `make import-wikidata` fails

**Solutions**:
```bash
# Skip if not needed (English labels only)
# Or retry after network issues resolve

# Check wikidata import
docker-compose logs import-wikidata
```

## Tile Generation Issues

### No Tiles Generated

**Symptom**: Empty or missing output files

**Solutions**:
```bash
# Check bounding box
cat bbox.txt

# Verify data exists
make list-tables

# Check logs
docker-compose logs generate-vectortiles

# Clean and regenerate
make clean && make generate-tiles-pg
```

### Out of Memory

**Symptom**: Tile generation crashes with OOM

**Solutions**:
```bash
# Reduce MAX_ZOOM in .env
# MAX_ZOOM=10

# Use smaller area
make download area=monaco
make import-osm

# Increase Docker memory
# Docker Desktop > Settings > Resources > Memory
```

### Slow Tile Generation

**Symptom**: Takes very long time to generate

**Solutions**:
```bash
# Reduce zoom range
# MIN_ZOOM=0, MAX_ZOOM=10

# Use smaller area
make download area=albania

# Parallelize (edit Makefile)
# -j4 for 4 parallel jobs
```

## Docker Issues

### Container Won't Start

**Symptom**: `docker-compose up` fails

**Solutions**:
```bash
# Pull latest images
docker-compose pull

# Rebuild locally
make docker-build

# Check Docker resources
docker system df
```

### Port Already in Use

**Symptom**: Cannot bind to port 5432, 8080, 8090, etc.

**Solutions**:
```bash
# Find what's using the port
netstat -ano | findstr :5432

# Stop conflicting service
# Or change port in docker-compose.yml
```

## Layer Modification Issues

### Changes Not Applied

**Symptom**: Modified layer SQL/mapping not taking effect

**Solutions**:
```bash
# Always rebuild after changes
make clean && make

# Reimport SQL
make import-sql

# Reimport data for mapping changes
make import-osm
```

### SQL Errors

**Symptom**: Layer SQL functions fail

**Solutions**:
```bash
# Test SQL syntax
make psql

# Run tests
make test-sql

# Check layer SQL file
cat layers/<layer>/*.sql
```

## Network Issues

### Slow Downloads

**Symptom**: OSM PBF download very slow

**Solutions**:
```bash
# Use faster mirror
# Edit Makefile to use different URL

# Resume interrupted download
wget -c <url>

# Use bbbike extracts (sometimes faster)
make list-bbbike
```

## Performance Tips

1. **Use SSD** for Docker volumes
2. **Allocate enough RAM** to Docker (8GB+ recommended)
3. **Use smaller regions** for testing
4. **Limit zoom levels** to needed range
5. **Clean before rebuild** with `make clean`

## Getting Help

- GitHub Issues: https://github.com/openmaptiles/openmaptiles/issues
- OpenMapTiles Discord: https://discord.gg/openmaptiles
- Documentation: https://openmaptiles.org/docs/
