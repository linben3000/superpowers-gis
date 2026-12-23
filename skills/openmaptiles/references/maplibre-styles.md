# MapLibre GL Styles Guide

Creating and configuring MapLibre GL styles for vector tile rendering.

## Style Structure

```json
{
    "version": 8,
    "name": "My Map Style",
    "metadata": {},
    "sources": {},
    "sprite": "",
    "glyphs": "",
    "layers": []
}
```

| Property | Type | Description |
|----------|------|-------------|
| version | number | Style spec version (8) |
| name | string | Style name |
| metadata | object | Custom metadata |
| sources | object | Data sources |
| sprite | string | Sprite sheet URL |
| glyphs | string | Font glyph URL |
| layers | array | Render layers |

---

## Sources

### Vector Source

```json
{
    "type": "vector",
    "url": "mbtiles://data/map.mbtiles"
}
```

### TileJSON Source

```json
{
    "type": "vector",
    "tiles": [
        "https://example.com/{z}/{x}/{y}.pbf"
    ],
    "minzoom": 0,
    "maxzoom": 14,
    "bounds": [-180, -85, 180, 85]
}
```

### Raster Source

```json
{
    "type": "raster",
    "tiles": [
        "https://example.com/{z}/{x}/{y}.png"
    ],
    "tileSize": 256
}
```

---

## Layer Types

### Background

```json
{
    "id": "background",
    "type": "background",
    "paint": {
        "background-color": "#ffffff"
    }
}
```

### Fill (Polygon)

```json
{
    "id": "water-fill",
    "type": "fill",
    "source": "osm",
    "source-layer": "water",
    "paint": {
        "fill-color": "#a0c8f0"
    }
}
```

### Line

```json
{
    "id": "roads",
    "type": "line",
    "source": "osm",
    "source-layer": "transportation",
    "paint": {
        "line-color": "#333333",
        "line-width": 2,
        "line-opacity": 0.8
    }
}
```

### Symbol (Labels)

```json
{
    "id": "place-labels",
    "type": "symbol",
    "source": "osm",
    "source-layer": "place",
    "layout": {
        "text-field": "{name}",
        "text-size": 12,
        "text-font": ["Open Sans Regular"]
    },
    "paint": {
        "text-color": "#333333",
        "text-halo-color": "#ffffff",
        "text-halo-width": 1
    }
}
```

### Circle (Points)

```json
{
    "id": "poi-points",
    "type": "circle",
    "source": "osm",
    "source-layer": "poi",
    "paint": {
        "circle-radius": 4,
        "circle-color": "#ff0000"
    }
}
```

---

## Paint Properties

### Fill Paint

| Property | Type | Description |
|----------|------|-------------|
| fill-color | color | Fill color |
| fill-opacity | number | Opacity 0-1 |
| fill-pattern | string | Pattern image |
| fill-antialias | boolean | Anti-aliasing |

### Line Paint

| Property | Type | Description |
|----------|------|-------------|
| line-color | color | Line color |
| line-width | number | Line width |
| line-opacity | number | Opacity |
| line-dasharray | array | Dash pattern |
| line-cap | enum | butt/round/square |
| line-join | enum | round/bevel/miter |

### Symbol Paint

| Property | Type | Description |
|----------|------|-------------|
| text-color | color | Text color |
| text-halo-color | color | Halo/border |
| text-halo-width | number | Halo width |
| text-halo-blur | number | Halo blur |

---

## Data Expressions

### Conditional Filtering

```json
{
    "id": "roads",
    "type": "line",
    "source": "osm",
    "source-layer": "road",
    "filter": ["==", "highway", "motorway"],
    "paint": {
        "line-color": "#fc8",
        "line-width": 6
    }
}
```

### Zoom-based Styling

```json
{
    "id": "roads",
    "type": "line",
    "source": "osm",
    "paint": {
        "line-width": [
            "interpolate", ["linear"], ["zoom"],
            5, 1,
            10, 3,
            15, 8
        ]
    }
}
```

### Property-based Styling

```json
{
    "paint": {
        "line-color": [
            "match", ["get", "highway"],
            "motorway", "#fc8",
            "primary", "#feb",
            "#ccc"
        ],
        "line-width": [
            "case",
            ["==", ["get", "lanecount"], 4], 4,
            2
        ]
    }
}
```

---

## Common Styles

### OSM Bright Style

```json
{
    "version": 8,
    "name": "OSM Bright",
    "sources": {
        "osm": {
            "type": "vector",
            "url": "mbtiles://data/osm.mbtiles"
        }
    },
    "layers": [
        {
            "id": "background",
            "type": "background",
            "paint": { "background-color": "#f8f4f0" }
        },
        {
            "id": "water",
            "type": "fill",
            "source": "osm",
            "source-layer": "water",
            "paint": { "fill-color": "#a0c8f0" }
        },
        {
            "id": "landcover-park",
            "type": "fill",
            "source": "osm",
            "source-layer": "park",
            "paint": { "fill-color": "#d8f0d8" }
        },
        {
            "id": "roads",
            "type": "line",
            "source": "osm",
            "source-layer": "transportation",
            "paint": {
                "line-color": "#ffffff",
                "line-width": {
                    "base": 1.2,
                    "stops": [[5, 0.5], [10, 2], [15, 8]]
                }
            }
        },
        {
            "id": "place-labels",
            "type": "symbol",
            "source": "osm",
            "source-layer": "place",
            "layout": {
                "text-field": "{name}",
                "text-size": 12,
                "text-font": ["Noto Sans Regular"]
            }
        }
    ]
}
```

### Dark Matter Style

```json
{
    "version": 8,
    "name": "Dark Matter",
    "sources": {
        "osm": {
            "type": "vector",
            "url": "mbtiles://data/osm.mbtiles"
        }
    },
    "layers": [
        {
            "id": "background",
            "type": "background",
            "paint": { "background-color": "#1a1a1a" }
        },
        {
            "id": "water",
            "type": "fill",
            "source": "osm",
            "source-layer": "water",
            "paint": { "fill-color": "#2d2d2d" }
        },
        {
            "id": "roads",
            "type": "line",
            "source": "osm",
            "source-layer": "transportation",
            "paint": {
                "line-color": "#3d3d3d",
                "line-width": 2
            }
        },
        {
            "id": "place-labels",
            "type": "symbol",
            "source": "osm",
            "source-layer": "place",
            "layout": {
                "text-field": "{name}",
                "text-size": 14,
                "text-font": ["Noto Sans Regular"]
            },
            "paint": {
                "text-color": "#888888"
            }
        }
    ]
}
```

---

## Using with GeoServer

### Register in GeoServer

1. Go to Styles > Add new style
2. Select format: MapLibre
3. Paste JSON style
4. Save

### Associate with Layer

1. Go to Layer > Select layer
2. Settings > Add style
3. Preview in Layer Preview

---

## External Resources

### Fonts (Glyphs)

Use pre-generated fontstacks:
- MapTiler fonts
- OpenMapTiles fonts
- Generate with kosmtik

### Sprites

```json
{
    "sprite": "https://example.com/sprites/sprite"
}
```

Creates requests for:
- `sprite.png` (sprite sheet)
- `sprite.json` (sprite positions)
