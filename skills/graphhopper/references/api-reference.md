# GraphHopper Web API Reference

Complete reference for GraphHopper's REST API endpoints.

## Base URL

```
http://localhost:8989
```

## Endpoints Overview

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/route` | GET | Calculate route between points |
| `/matrix` | GET | Calculate time/distance matrix |
| `/isochrone` | GET | Calculate reachable area |
| `/match` | POST | Snap GPX to roads |
| `/nearest` | GET | Find nearest road point |
| `/info` | GET | Get server info |

---

## Route API

Calculate a route between two or more points.

### Request

```
GET /route?point=start&point=end&profile=car
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `point` | string[] | Yes | Array of point coordinates (lat,lon) |
| `profile` | string | Yes | Routing profile (car, bike, foot, etc.) |
| `locale` | string | No | Response locale (default: en) |
| `instructions` | boolean | No | Include turn-by-turn instructions (default: true) |
| `points_encoded` | boolean | No | Use polyline encoding (default: true) |
| `calc_points` | boolean | No | Calculate route geometry (default: true) |
| `elevation` | boolean | No | Include elevation data (default: false) |
| `alternative_route` | object | No | Request alternative routes |
| `custom_model` | object | No | Custom routing model |
| `ignore_waypoint_distance` | boolean | No | Ignore distance to waypoints |

### Response

```json
{
  "paths": [
    {
      "distance": 1250.5,
      "time": 45678,
      "ascend": 12.5,
      "descend": 8.3,
      "points": {
        "coordinates": [[13.4, 52.5], [13.41, 52.51]],
        "type": "LineString"
      },
      "bbox": [13.39, 52.49, 13.42, 52.52],
      "instructions": [
        {
          "text": "Head east on Main Street",
          "distance": 150.2,
          "time": 15000,
          "interval": [0, 5],
          "type": 11,
          "modifier": "straight"
        }
      ],
      "legs": [],
      "details": {}
    }
  ],
  "hints": {
    "visited_nodes": {" Sum": 45 },
    "total_time": 45678
  }
}
```

### Instruction Types

| Type | Description |
|------|-------------|
| 0 | Roundabout |
| 1 | Turn left |
| 2 | Turn right |
| 3 | Sharp left |
| 4 | Sharp right |
| 5 | Slight left |
| 6 | Slight right |
| 7 | Continue |
| 8 | Depart |
| 9 | Arrived |
| 10 | Via reached |
| 11 | Head |
| 12 | Waypoint reached |

### Alternative Routes

```python
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "car",
    "alternative_route": {
        "max_points": 2000,
        "max_weight": 1.4,
        "max_alternatives": 2,
        "filter_factor": 1.2,
        "weight_factor": 1.1
    }
}
```

---

## Matrix API

Calculate time and/or distance between multiple points.

### Request

```
GET /matrix?from_point=lat1,lon1&from_point=lat2,lon2&to_point=lat3,lon3
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `from_point` | string[] | Yes* | Source points |
| `to_point` | string[] | Yes* | Destination points |
| `profile` | string | Yes | Routing profile |
| `type` | string | No | Response type: `json` (default) or `gpx` |
| `out_array` | string | No | What to return: `times`, `distances`, `weights` |
| `skip_index_generator` | boolean | No | Skip index generation |

*Either `from_point` and `to_point`, or `point` must be provided.

### Response

```json
{
  "times": [[0, 120], [115, 0]],
  "distances": [[0, 850], [800, 0]],
  "weights": [[0, 780], [720, 0]],
  "updated_at": "2025-01-15T10:30:00Z"
}
```

### Full Matrix Example

```python
params = {
    "from_point": ["52.5,13.4", "52.51,13.41", "52.52,13.42"],
    "to_point": ["52.5,13.4", "52.51,13.41", "52.52,13.42"],
    "profile": "car",
    "out_array": "times,distances"
}
```

---

## Isochrone API

Calculate the area reachable within a given time or distance.

### Request

```
GET /isochrone?point=lat,lon&profile=foot&time_limit=900
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `point` | string | Yes | Center point (lat,lon) |
| `profile` | string | Yes | Routing profile |
| `time_limit` | integer | No | Time limit in seconds |
| `distance_limit` | integer | No | Distance limit in meters |
| `reverse_flow` | boolean | No | Calculate reverse isochrone |
| `zone_type` | string | No | `time` or `distance` |
| `response_type` | string | No | `json`, `geojson`, or `point_hull` |
| `n_bins` | integer | No | Number of isochrone rings |
| `buckets` | integer | No | Alternative to n_bins for multiple zones |

### Response (GeoJSON)

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Polygon",
        "coordinates": [[[13.4, 52.5], ...]]
      },
      "properties": {
        "bucket": 0,
        "time": 300
      }
    }
  ]
}
```

### Multiple Buckets Example

```python
params = {
    "point": "52.509,13.4",
    "profile": "foot",
    "time_limit": 1800,
    "buckets": 3  # Returns 5min, 10min, 15min zones
}
```

---

## Map Matching API

Snap GPS traces to the road network.

### Request

```
POST /match
Content-Type: multipart/form-data

profile: car
file: @track.gpx
```

Or with JSON:

```
POST /match
Content-Type: application/json

{
  "points": [[lat, lon], ...],
  "profile": "car"
}
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `profile` | string | Yes | Routing profile |
| `file` | file | No* | GPX file |
| `points` | array | No* | Array of [lat, lon] pairs |
| `type` | string | No | Response type: `json` or `gpx` |
| `gpx_accuracy` | integer | No | GPS accuracy in meters |

*Either `file` or `points` must be provided.

### GPX File Format

```xml
<?xml version="1.0" encoding="UTF-8"?>
<gpx>
  <trk>
    <trkseg>
      <trkpt lat="52.5" lon="13.4">
        <time>2025-01-15T10:30:00Z</time>
      </trkpt>
    </trkseg>
  </trk>
</gpx>
```

### Response

```json
{
  "matchings": [
    {
      "confidence": 0.95,
      "geometry": "...",
      "weight": 1.0,
      "duration": 3600000,
      "distance": 15000,
      "trace_points": [...],
      "waypoints": [...]
    }
  ]
}
```

---

## Nearest Point API

Find the nearest point on the road network.

### Request

```
GET /nearest?point=lat,lon&profile=car
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `point` | string | Yes | Query point (lat,lon) |
| `profile` | string | Yes | Routing profile |
| `timeout` | integer | No | Request timeout in ms |

### Response

```json
{
  "lat": 52.5095,
  "lon": 13.4015,
  "snapped_distance": 5.2,
  "nodes": [123456789, 123456790]
}
```

---

## Info API

Get information about the GraphHopper installation.

### Request

```
GET /info
```

### Response

```json
{
  "service_url": "http://localhost:8989",
  "version": "11.0",
  "bbox": [-180, -85, 180, 85],
  "supported_profile_names": ["car", "bike", "foot"],
  "features": {
    "raster_service": true,
    "matrix": true,
    "isochrone": true
  }
}
```

---

## Error Responses

```json
{
  "message": "Profile 'unknown' not found",
  "hints": [
    {
      "message": "Supported profiles: car, bike, foot"
    }
  ],
  "type": "榆"
}
```

### HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad request |
| 404 | Resource not found |
| 500 | Internal server error |
