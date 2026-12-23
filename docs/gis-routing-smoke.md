# GIS Routing Smoke Checks (Phase 6)

Date: 2026-12-23
Method: static routing audit against `skills/using-superpowers/SKILL.md`, `skills/using-superpowers/references/gis-routing.md`, and current `skills/*/SKILL.md` frontmatter. No live LLM host session was available in this environment; these are rule-level checks, not transcript captures.

| # | Prompt | Host/context | Expected primary skill | Optional helper | Actual routed skill (by rule) | Result | Notes |
|---|---|---|---|---|---|---|---|
| 1 | "Use GDAL to clip this GeoTIFF by a shapefile and reproject to EPSG:4326." | any (routing rule) | `gdal` | — | `gdal` | PASS | Raster clip/reproject is an explicit GDAL case. |
| 2 | "Join parcel polygons to points and calculate area in square meters in Python." | any | `geopandas` | `pysal` if spatial stats follow | `geopandas` | PASS | Vector file/geoprocessing in Python. |
| 3 | "Design a PostGIS schema for parcels and write an ST_Intersects query." | any | `postgis` | `geopandas` | `postgis` | PASS | DB schema + spatial SQL/indexing. |
| 4 | "Publish a GeoTIFF to GeoServer and create an SLD style." | any | `geoserver-admin` | `geoserver-install` only for install issues | `geoserver-admin` | PASS | Publish/style/admin, not installation. |
| 5 | "Install GeoServer on Ubuntu and enable the vector tiles extension." | any | `geoserver-install` | `geoserver-admin` | `geoserver-install` | PASS | Install/config/extension boundary. |
| 6 | "Download OSM data for Sichuan and extract highways with osmium." | any | `osm-download` | `osmium-tool` | `osm-download`, then `osmium-tool` | PASS | Multi-step chain; primary is download. |
| 7 | "Build a MapLibre web map with a GeoJSON source and popup." | any | `maplibre-docs` | — | `maplibre-docs` | PASS | Explicit MapLibre web map task. |
| 8 | "Convert a CityGML/3D tileset and validate tileset.json structure." | any | `3d-tiles-tools` | `cesium` | `3d-tiles-tools` | PASS | Tileset transform/inspect, not scene app. |
| 9 | "Analyze GPS tracks, detect stops, and compute speed." | any | `movingpandas_skill` | `geopandas` | `movingpandas_skill` | PASS | Trajectory-specific workflow. |
| 10 | "Inspect this raster in Python with windowed reads and masking." | any | `rasterio` | `gdal` | `rasterio` | PASS | Python raster IO/window/mask boundary favors rasterio. |
| 11 | "Refactor a React button component to use TypeScript props." | any | none (non-GIS) | — | none | PASS | Fallback rule: do not force a GIS skill. |
| 12 | "Write a unit test for a string parsing helper in Python." | any | none (non-GIS) | — | none | PASS | Fallback rule: do not force a GIS skill. |

## Summary
- GIS primary-skill hit rate (by routing rules): **10/10 (100%)** (passes ≥80% criterion)
- Non-GIS negative controls with no forced GIS skill: **2/2**
- Deleted/legacy workflow skills selected: **0**
- Severe misroutes observed: **0**
- Notes: Static rule audit only; live host smoke sessions (OpenCode/Claude/Codex/Kimi/Pi/Hermes/etc.) still need to be run in environments where those CLIs are installed.
