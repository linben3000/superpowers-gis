# Superpowers GIS

Superpowers GIS is a GIS-focused skills library for coding agents, built on the Superpowers plugin/runtime structure. It provides a `using-superpowers` bootstrap plus domain skills for geospatial data processing, spatial databases, web maps, 3D geospatial visualization, OSM/routing, and GeoServer/GeoNode workflows.

> Note: This fork keeps the existing Superpowers runtime/plugin compatibility layer for now (internal plugin IDs/names remain `superpowers` until a separate rename phase). The display name, skill set, and routing are GIS-focused.

## How it works

1. **Bootstrap** - the `using-superpowers` skill is injected/loaded at session start (host-dependent) and tells the agent to check for relevant skills before acting.
2. **GIS routing** - for GIS/map/remote-sensing/spatial-data tasks, the agent uses `skills/using-superpowers/references/gis-routing.md` to pick the right GIS skill first.
3. **Skill execution** - the selected skill's workflow is followed (for example `gdal`, `geopandas`, `postgis`, `geoserver-admin`, `maplibre-docs`).
4. **Host-native tools** - the same skill content is used across hosts, while tool names are mapped per host/runtime (OpenCode, Claude/Cursor, Codex/Kimi/Muse, Pi/Hermes, Gemini, DeepSeek Harness, etc.).

## Included GIS skills

- **Vector / tabular geo**: `geopandas`, `pysal`, `postgis`, `qgis-project`
- **Raster / DEM**: `gdal`, `rasterio`, `whitebox-python`
- **Web mapping / 3D**: `maplibre-docs`, `openlayers`, `cesium`, `cartopy`, `3d-tiles-tools`
- **OSM / routing / tiles**: `osm-download`, `osmium-tool`, `graphhopper`, `openmaptiles`
- **Server / platform**: `geoserver-install`, `geoserver-admin`, `geonode`
- **Data / domain workflows**: `gis-data`, `movingpandas_skill`, `satellite-instance-detection`, `cli-anything-geoai`, `geomaster`
- **Bootstrap**: `using-superpowers`

## Installation

Installation differs by harness. If you use more than one, install separately for each one.

### Claude Code

Superpowers GIS is available via plugin marketplace flows supported by Claude Code.

- Register marketplace (this repo marketplace manifest):

  ```bash
  /plugin marketplace add linben3000/superpowers-gis
  ```

- Install plugin:

  ```bash
  /plugin install superpowers-gis@superpowers-dev
  ```

### Antigravity

```bash
agy plugin install https://github.com/linben3000/superpowers-gis
```

### Codex CLI

Open plugin UI:

```bash
/plugins
```

Then search for `superpowers-gis` and install. (Use this repo's Codex plugin metadata when installing from source/dev flows.)

### Cursor

In Cursor Agent chat:

```text
/add-plugin superpowers-gis
```

### Devin CLI

```bash
devin plugins install linben3000/superpowers-gis
```

### Gemini CLI

```bash
gemini extensions install https://github.com/linben3000/superpowers-gis
```

### Kimi Code

```text
/plugins
```

Then install Superpowers GIS from marketplace, or install from this repository:

```text
/plugins install https://github.com/linben3000/superpowers-gis
```

### OpenCode

See `docs/README.opencode.md` and `.opencode/INSTALL.md` for OpenCode V1/V2 setup.

### Pi

```bash
pi install git:github.com/linben3000/superpowers-gis
```

Then run `pi` in a fresh process.

### Hermes Agent

```bash
hermes plugins install linben3000/superpowers-gis
```

### DeepSeek Harness

From a local checkout:

```bash
dsh plugin --profile web add ./.deepseek-plugin
```

The bundle supports DeepSeek Harness `0.3.x` and exposes the repository's
GIS skills plus the `using-superpowers` bootstrap.

### Muse

Install the plugin and approve hooks as required by Muse, then restart active sessions.

## Typical GIS prompts

- `Use gdal to clip this GeoTIFF by a shapefile and reproject to EPSG:4326.`
- `Use geopandas to join parcels to points and calculate area in square meters.`
- `Use postgis to design a spatial table and write an ST_Intersects query.`
- `Use geoserver-admin to publish a GeoTIFF layer and configure an SLD style.`
- `Use maplibre-docs to add a GeoJSON source and popup to a web map.`

## Known limitations

- Installation commands, repository URLs, and plugin manifest names use `linben3000/superpowers-gis` / `superpowers-gis`, while runtime plugin IDs, the `superpowers:` skill namespace, and cache paths remain `superpowers` for compatibility with existing host installs.
- Some upstream workflow-oriented tests and docs remain as legacy/reference and are not part of the default gate.
- Codex portal packaging requires prior OpenAI skill metadata (`skills/*/agents/openai.yaml`) from an official package, plus `jq`, `zip`, `unzip`, `shasum`, `tar`, and `gzip`.
- GIS routing quality in live sessions depends on the host model; see `docs/gis-routing-smoke.md` for the current rule-level audit and host smoke checklist.

## Validation (current)

- Runtime/bootstrap contract tests (OpenCode/Hermes/Pi) updated for GIS skill examples.
- Manifest/static checks should be run before release/rename.
- Legacy Superpowers workflow tests are not the default gate for this GIS-focused fork unless explicitly migrated.

## Contributing

- Read `AGENTS.md` before opening PRs.
- Keep changes small and host-compatible.
- For skill behavior changes, add or update tests/evals evidence.

## License

MIT License - see `LICENSE`.

Upstream project: Superpowers by Jesse Vincent / obra (MIT).
