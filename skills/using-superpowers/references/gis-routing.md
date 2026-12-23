# GIS Skill Routing (Superpowers GIS)

Use this when the task involves GIS, maps, remote sensing, spatial data, geospatial databases, tile services, routing on OSM, or coordinate systems.

## How to use
- Pick **one primary skill** first, then add optional skills only when needed.
- If a reference/skill name is unclear, fall back to the closest skill by directory name in `skills/`.
- This file is a routing aid only; it does not replace the selected skill's own instructions.

## Primary routing (first choice)

| Task type | Primary skill | Optional helper | Typical triggers |
|---|---|---|---|
| Vector files, GeoJSON/Shapefile/GeoPackage, joins/buffers/reproject | `geopandas` | `gdal` | shp, geojson, gpkg, 矢量, 投影转换, 空间连接 |
| Raster files, GeoTIFF/COG, clip/reproject/mosaic | `gdal` | `rasterio` | tif, raster, 栅格, 裁剪, 重采样, mosaic |
| Python raster IO/masking/sampling workflows | `rasterio` | `gdal` | rasterio, windowed read, mask raster, xarray/raster |
| DEM/terrain/hydrology/watershed | `whitebox-python` | `gdal` | dem, 坡度, 汇水, 流域, hydrology |
| PostGIS schema/index/spatial SQL | `postgis` | `geopandas` | postgis, st_intersects, spatial index, 空间SQL |
| Spatial statistics / autocorrelation | `pysal` | `geopandas` | moran, lisa, hotspot, 空间统计, 自相关 |
| GeoServer install/config | `geoserver-install` | `geoserver-admin` | install geoserver, deploy, 配置GeoServer |
| GeoServer publish/style/data stores | `geoserver-admin` | `geoserver-install` | publish layer, sld, workspace, datastore, geowebcache |
| GeoNode portal/content/workflows | `geonode` | `gis-data` | geonode, portal, upload dataset, 元数据门户 |
| OSM download/extract | `osm-download` | `osmium-tool` | osm.pbf, geofabrik, 下载OSM |
| OSM filter/convert/edit tags | `osmium-tool` | `osm-download` | osmium, tags-filter, pbf convert, extract |
| Routing/isochrone/map matching | `graphhopper` | `osm-download` | route, isochrone, 路径规划, 导航 |
| Vector tiles / tile schema/build | `openmaptiles` | `osm-download` | mbtiles, vector tiles, 瓦片, tile schema |
| Web map (MapLibre) | `maplibre-docs` | `openlayers` | maplibre, style.json, 矢量切片地图 |
| Web map (OpenLayers) | `openlayers` | `maplibre-docs` | openlayers, ol, wms/wfs web map |
| 2D static map/cartography | `cartopy` | `geopandas` | cartopy, 投影制图, matplotlib map |
| CesiumJS/3D globe scene | `cesium` | `3d-tiles-tools` | cesium, 3d globe, terrain, imagery |
| 3D Tiles/tileset transform/optimize | `3d-tiles-tools` | `cesium` | 3d tiles, tileset.json, b3dm, glb tileset |
| QGIS project/layer style files | `qgis-project` | `geopandas` | qgs, qgz, qlr, qgis project/style |
| GPS trajectory analysis | `movingpandas_skill` | `geopandas` | trajectory, 轨迹, 停留点, gps track |
| Find/download GIS data sources | `gis-data` | `osm-download` | 数据下载, data source, geospatial dataset |
| Satellite image detection/segmentation | `satellite-instance-detection` | `gdal` | satellite imagery, 遥感影像, 目标检测 |
| GeoAI CLI workflows | `cli-anything-geoai` | `gdal` | geoai, geospatial ai workflow |
| Broad/uncertain multi-domain GIS | `geomaster` | (pick specific after scoping) | 综合GIS, 不确定该用哪个GIS技能 |

## High-confusion boundaries
- **gdal vs rasterio**: use `gdal` for CLI/format conversion/mosaic/warp/general raster ops; use `rasterio` when writing Python raster code (windows, masks, numpy/xarray integration).
- **geopandas vs postgis vs pysal**: `geopandas` for file/vector geoprocessing in Python; `postgis` for database SQL/indexing/server-side spatial queries; `pysal` for spatial statistics/modeling.
- **geoserver-admin vs geoserver-install**: install/deploy/configure service -> `geoserver-install`; publish/manage data/layers/styles/cache -> `geoserver-admin`.
- **cesium vs 3d-tiles-tools**: build/view Cesium app/scene -> `cesium`; inspect/convert/optimize tilesets -> `3d-tiles-tools`.
- **osm-download vs osmium-tool vs openmaptiles vs graphhopper**: download OSM -> `osm-download`; edit/filter/convert OSM -> `osmium-tool`; build vector tiles -> `openmaptiles`; routing/isochrones -> `graphhopper`.

## Fallback rule
If the task is not GIS-specific, do not force a GIS skill. Use normal tools and only load a GIS skill when it clearly applies.
