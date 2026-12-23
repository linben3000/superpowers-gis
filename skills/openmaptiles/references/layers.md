# OpenMapTiles Layers Reference

## Table of Contents
1. [Transportation](#transportation)
2. [Building](#building)
3. [Water](#water)
4. [Place](#place)
5. [POI](#poi)
6. [Other Layers](#other-layers)

---

## Transportation

The transportation layer is one of the most important layers, containing roads, railways, and related features.

### Files
- `layers/transportation/layer.yaml` - Layer definition
- `layers/transportation/mapping.yaml` - OSM tag mapping
- `layers/transportation/*.sql` - SQL transformations

### OSM Tags Mapped
- `highway` - Roads (motorway, trunk, primary, secondary, tertiary, residential, etc.)
- `railway` - Railways (rail, narrow_gauge, tram, etc.)
- `aeroway` - Airport infrastructure (runway, taxiway)
- `aerialway` - Cable cars and gondolas

### Output Fields
- `class` - Road/railway type (motorway, primary, residential, etc.)
- `oneway` - One-way direction
- `brunnel` - Bridge/tunnel/culvert indicator
- `service` - Service type (driveway, parking_aisle, etc.)
- `access` - Access restrictions
- `layer` - Vertical layer for overpasses
- `name` - Road name
- `ref` - Road reference number
- `network` - Road network type

---

## Building

Buildings from OSM with height information when available.

### Files
- `layers/building/layer.yaml` - Layer definition
- `layers/building/mapping.yaml` - OSM tag mapping
- `layers/building/*.sql` - SQL transformations

### OSM Tags Mapped
- `building=yes` and specific types (`house`, `residential`, `industrial`, etc.)

### Output Fields
- `id` - Building ID
- `height` - Building height in meters
- `min_height` - Minimum height (for elevated buildings)
- `levels` - Number of levels
- `colour` or `color` - Building color if specified

---

## Water

Oceans, lakes, rivers, and other water bodies.

### Files
- `layers/water/layer.yaml` - Layer definition
- `layers/water/mapping.yaml` - OSM tag mapping
- `layers/water/*.sql` - SQL transformations

### OSM Tags Mapped
- `natural=water` with types (lake, reservoir, ocean, etc.)
- `waterway=riverbank`
- `landuse=reservoir`
- Marineosm boundaries

### Output Fields
- `class` - Water type
- `intermittent` - Whether the water is intermittent

---

## Place

Cities, towns, villages, and other populated places.

### Files
- `layers/place/layer.yaml` - Layer definition
- `layers/place/mapping.yaml` - OSM tag mapping
- `layers/place/*.sql` - SQL transformations

### OSM Tags Mapped
- `place=*` (city, town, village, hamlet, suburb, etc.)
- `capital` - National capital
- `admin_level` - Administrative level

### Output Fields
- `class` - Place type
- `name` - Place name
- `name:xx` - Localized names
- `population` - Population count
- `capital` - Capital status
- `iso3166-1` - Country code

---

## POI (Points of Interest)

Various points of interest including shops, restaurants, schools, hospitals, etc.

### Files
- `layers/poi/layer.yaml` - Layer definition
- `layers/poi/mapping.yaml` - OSM tag mapping
- `layers/poi/*.sql` - SQL transformations

### OSM Tags Mapped
- `amenity=*` - Amenities (restaurant, school, hospital, etc.)
- `shop=*` - Shops
- `tourism=*` - Tourist attractions
- `leisure=*` - Leisure facilities
- `office=*` - Offices
- `sport=*` - Sports facilities
- `healthcare=*` - Healthcare facilities

### Output Fields
- `class` - POI category
- `subclass` - Specific POI type
- `name` - POI name
- `name:xx` - Localized names
- `access` - Access restrictions
- `operator` - Operator name

---

## Other Layers

### Landcover
Vegetation, snow, ice, and other land cover.

### Landuse
Urban areas, forests, agricultural land, etc.

### Mountain Peak
Peaks and summits with elevation.

### Park
Parks and protected areas.

### Boundary
Administrative boundaries.

### Aeroway
Airport runways and taxiways.

### Water Name
Lake and river names.

### Transportation Name
Road names and labels.

### Housenumber
Building house numbers.

### Aerodrome Label
Airport labels.
