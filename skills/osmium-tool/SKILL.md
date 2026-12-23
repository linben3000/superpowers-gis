---
name: osmium-tool
description: |
  Command-line tool for working with OpenStreetMap (OSM) data files. Use this skill whenever you need to:
  - Filter OSM data by tags (extract highways, buildings, POIs)
  - Convert between OSM file formats (PBF, XML, O5M)
  - Create geographic extracts from PBF files
  - Get OSM objects by ID
  - Merge or split OSM files
  - Check data quality (reference integrity)
  - Work with OSM history files and change files
  
  Keywords that trigger this skill: "osmium", "osm", "pbf", "openstreetmap", "tags-filter", "file extract", "map data processing"
---

# osmium-tool Skill

Osmium is a versatile command-line tool for working with OpenStreetMap data. It is based on the libosmium C++ library and provides fast, efficient processing of OSM files.

## Installation

### Linux/macOS
```bash
# Debian/Ubuntu
sudo apt-get install osmium-tool

# macOS (Homebrew)
brew install osmium-tool

# From source
git clone https://github.com/osmcode/osmium-tool
cd osmium-tool && mkdir build && cd build
cmake .. && make
sudo make install
```

### Windows
Download pre-built binaries from: https://osmcode.org/osmium-tool/

## Core Commands

### osmium fileinfo
Get information about an OSM file:
```bash
osmium fileinfo input.osm.pbf
osmium fileinfo -e input.osm.pbf  # Extended info (reads entire file)
osmium fileinfo -e -g data.timestamp.last input.osm.pbf  # Get specific field
```

### osmium tags-filter
Filter OSM objects by tags (most commonly used command):
```bash
# Filter ways with highway tag
osmium tags-filter input.pbf w/highway -o highways.pbf

# Filter specific highway types
osmium tags-filter input.pbf w/highway=primary,secondary,tertiary -o main_roads.pbf

# Filter all nodes, ways, relations with a tag
osmium tags-filter input.pbf wr/building -o buildings.pbf

# Filter restaurants (nodes, ways, relations)
osmium tags-filter input.pbf nwr/amenity=restaurant -o restaurants.pbf

# Exclude certain values
osmium tags-filter input.pbf r/type!=multipolygon,route -o non-multipolygons.pbf

# Prefix matching
osmium tags-filter input.pbf n/addr:* -o addresses.pbf

# Substring matching
osmium tags-filter input.pbf nw/name=*school -o schools.pbf

# Inverse filter (exclude matching objects)
osmium tags-filter -i input.pbf wr/building -o no_buildings.pbf

# Don't include referenced nodes/ways
osmium tags-filter -R input.pbf w/highway -o ways_only.pbf
```

### osmium extract
Create geographic extracts from OSM files:
```bash
# Extract by bounding box
osmium extract -b 9.47,47.04,9.64,47.27 input.pbf -o region.pbf

# Extract by GeoJSON polygon
osmium extract -p boundary.geojson input.pbf -o region.pbf

# Extract by POLY polygon file
osmium extract -p boundary.poly input.pbf -o region.pbf

# Create multiple extracts from config file
osmium extract -c extracts.json input.pbf
```

**Extract strategies:**
- `simple`: Fast, single pass (may not be reference-complete)
- `complete_ways`: All ways complete, reads file twice
- `smart` (default): Includes multipolygon relations, reads file three times

```bash
# Use specific strategy
osmium extract --strategy complete_ways -p boundary.poly input.pbf -o region.pbf
```

### osmium cat
Convert between formats and concatenate files:
```bash
# Convert PBF to XML
osmium cat input.pbf -o output.osm

# Convert PBF to compressed XML
osmium cat input.pbf -o output.osm.bz2

# Convert and strip metadata
osmium cat input.pbf -o output.pbf -f pbf,add_metadata=false

# Concatenate multiple files
osmium cat file1.pbf file2.pbf -o merged.pbf

# Copy only nodes
osmium cat input.pbf -t node -o nodes_only.pbf
```

### osmium getid
Get OSM objects by ID:
```bash
# Get specific objects
osmium getid input.pbf n17 n18 w42 r3 -o output.pbf

# Get objects from ID file (one per line)
osmium getid input.pbf -i ids.txt -o output.pbf

# Include referenced objects (nodes for ways, members for relations)
osmium getid -r input.pbf w222 -o output.pbf

# Read IDs from stdin
echo "r123" | osmium getid input.pbf -i - -f debug
```

### osmium sort
Sort OSM files (nodes → ways → relations by ID):
```bash
osmium sort input.pbf -o sorted.pbf
```

### osmium merge
Merge multiple OSM files:
```bash
osmium merge file1.pbf file2.pbf -o merged.pbf
```

### osmium check-refs
Check referential integrity:
```bash
# Check node references in ways
osmium check-refs input.pbf

# Also check relation members
osmium check-refs -r input.pbf
```

## Filter Expression Syntax

| Expression | Description |
|------------|-------------|
| `n/key` | Nodes with tag key |
| `w/key=value` | Ways with exact tag |
| `r/key=value1,value2` | Relations with any of the values |
| `wr/key` | Ways and relations |
| `nwr/key` | Nodes, ways, and relations |
| `key=value` | Any object type (short form) |
| `r/type!=multipolygon` | Exclude specific value |
| `n/addr:*` | Prefix match (any addr:* tag) |
| `nw/name=*school` | Substring match |

## Common Workflows

### Extract road network from region
```bash
# 1. Get file info first
osmium fileinfo -e region.osm.pbf

# 2. Extract highways
osmium tags-filter region.osm.pbf w/highway -o highways.pbf

# 3. Optionally filter to specific types
osmium tags-filter highways.pbf w/highway=motorway,trunk,primary,secondary -o major_roads.pbf
```

### Create extract by city boundary
```bash
# 1. Get boundary relation from OSM API
curl "https://www.openstreetmap.org/api/0.6/relation/CITY_ID/full" > boundary.osm

# 2. Extract boundary ways and nodes
osmium getid -r -t region.osm.pbf rCITY_ID -o boundary.osm

# 3. Create extract
osmium extract -p boundary.osm region.osm.pbf -o city_extract.pbf
```

### Process OSM data in pipeline
```bash
# Chain operations
osmium tags-filter input.pbf w/highway | osmium sort -o highways_sorted.pbf

# Convert format
osmium cat input.pbf -f o5m | other_tool | osmium cat -o output.pbf -F o5m
```

## Troubleshooting

### "File exists" error
Use `-O` / `--overwrite` to overwrite existing files:
```bash
osmium cat input.pbf -o output.pbf -O
```

### Need verbose output
Add `-v` / `--verbose` for progress information:
```bash
osmium tags-filter -v input.pbf w/highway -o output.pbf
```

### Memory issues
For large files, use streaming with `-s` / `--output-format=stream` where supported, or process in chunks.

### File not sorted
Some operations require sorted files. Sort first:
```bash
osmium sort unsorted.pbf -o sorted.pbf
```

## Quick Reference

```bash
# Most common operations
osmium fileinfo FILE          # Show file info
osmium tags-filter FILE EXPR  # Filter by tags
osmium extract FILE           # Geographic extract
osmium cat FILE               # Convert/merge
osmium getid FILE IDS         # Get by ID
osmium sort FILE              # Sort file
osmium check-refs FILE        # Check references

# Get help
osmium help COMMAND
osmium COMMAND -h
```
