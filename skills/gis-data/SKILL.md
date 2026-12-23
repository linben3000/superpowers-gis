---
name: gis-data
description: 免费空间地理数据资源汇总。包含全球(Natural Earth, USGS, OSM, NASA)、中国(天地图, 国家基础地理)、区域数据源。当用户提到 GIS数据下载、免费地图数据、开源地理数据、spatial data download、open data 时使用此技能。
---

# 免费空间数据资源指南

本文档汇总免费的空间地理数据资源，适用于 GIS 项目开发、学习研究。

## 1. 全球数据源

### 1.1 Natural Earth

**网址**: https://www.naturalearthdata.com

免费提供的全球矢量/栅格地图数据：

| 数据类型 | 比例尺 | 格式 |
|----------|--------|------|
|  культурные地区 | 10m, 50m, 110m | Shapefile, GeoJSON |
| 栅格地图 | 10m, 50m | TIF, PNG |

**常用数据：**
- 国界 (Cultural)
- 河流/湖泊
- 人口中心点
- 陆地块/海岸线

### 1.2 USGS Earth Explorer

**网址**: https://earthexplorer.usgs.gov

美国地质调查局数据：

| 数据类型 | 说明 |
|----------|------|
| Landsat | 卫星影像 |
| Sentinel-2 | 欧Sentinel卫星 |
| NAIP | 美国航拍 |
| DEM | 数字高程模型 |

**下载步骤：**
1. 注册账号
2. 绘制兴趣区域 (AOI)
3. 选择数据集
4. 筛选云量
5. 下载

### 1.3 OpenStreetMap

**网址**: https://www.openstreetmap.org

全球开源道路/建筑数据：

| 获取方式 | 网址 |
|----------|------|
| API | https://www.openstreetmap.org/api/0.6/ |
| 瓦片 | https://tile.openstreetmap.org/{z}/{x}/{y}.png |
| 完整数据 | https://planet.openstreetmap.org/ |
| 区域导出 | https://www.geofabrik.de/ |

**常用工具：**
- Osmosis: 数据转换
- Osm2pgsql: 导入PostGIS

### 1.4 NASA 数据

| 数据源 | 网址 | 说明 |
|--------|------|------|
| Earthdata | https://earthdata.nasa.gov | NASA地球科学数据 |
| NEO | https://neo.gsfc.nasa.gov | 环境卫星数据 |
| Open Topography | https://opentopography.org | 高分辨率地形/LiDAR |

### 1.5 AWS 开放数据

**网址**: https://registry.opendata.aws

免费云端地理数据：

| 数据集 | 说明 |
|--------|------|
| Sentinel-2 COG | 哨兵2号影像 |
| Landsat | Landsat影像 |
| NAIP | 美国航拍 |

**S3访问:**
```
s3://sentinel-s2-l2a-cog/
```

### 1.6 Esri/ArcGIS 数据

| 数据源 | 网址 |
|--------|------|
| Open Data Hub | https://hub.arcgis.com |
| Living Atlas | https://livingatlas.arcgis.com |

## 2. 中国数据源

### 2.1 天地图

**网址**: https://www.tianditu.gov.cn

免费矢量/栅格地图服务：

| 服务类型 | 地址 |
|----------|------|
| 矢量底图 | https://t0.tianditu.gov.cn/DataServer?T=vec_w |
| 影像底图 | https://t0.tianditu.gov.cn/DataServer?T=img_w |
| 地形 | https://t0.tianditu.gov.cn/DataServer?T=ter_w |

**调用示例:**
```javascript
// WMTS
https://t0.tianditu.gov.cn/img_w/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=img&STYLE=default&TILEMATRIXSET=w&FORMAT=image/png&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&tk=YOUR_TOKEN
```

### 2.2 全国地理信息资源目录服务系统

**网址**: https://www.webmap.cn

免费/付费下载：

| 数据类型 | 说明 |
|----------|------|
| 1:100万比例尺数据 | 免费 |
| 1:25万比例尺数据 | 需申请 |
| DEM数据 | 免费 |

**数据内容：**
- 行政区（面）
- 行政境界点/线
- 水系（点、线、面）
- 公路、铁路
- 居民地（点、面）
- 自然地名
- 地貌与土质
- 植被

### 2.2.1 中国基础地理数据（1951-2023）

**综合数据源**（微信公众号整理）:

| 数据类型 | 说明 |
|----------|------|
| 水系流域数据 | 全国三级水系流域 |
| 气象站shp | 全国气象站经纬度 |
| 乡镇行政shp | 乡镇级行政边界 |
| DEM | 1km/500m/250m |
| 土地利用数据 | 1980-2020年 |

**数据获取：**
- 全国地理信息资源目录服务系统: https://www.webmap.cn/commres.do?method=result100W
- 微信文章数据分享: 百度网盘

### 2.3 国家基础地理信息中心

**网址**: https://www.ngcc.cn

基础地理数据：

- 全国1:100万地形图数据
- 1:25万地图数据
- DEM数据

### 2.4 香港空间数据基础设施门户 (CSDI)

**网址**: https://portal.csdi.gov.hk/csdi-webpage/

香港特区政府空间数据平台：

| 统计 | 数量 |
|------|------|
| 数据集 | 1100+ |
| 2025年下载次数 | 200万+ |
| 2025年API调用 | 95亿+ |

**数据分类：**
- 地址 (Address)
- 建筑 (Building)
- 坐标参考系统 (Coordinate Reference System)
- 高程/深度 (Elevation and Depth)
- 功能区域 (Functional Area)
- 地理名称 (Geographic Name)
- 土地地块 (Land Parcel)
- 正射影像 (Orthoimagery)
- 人口分布 (Population Distribution)
- 交通 (Transportation)
- 水体 (Water)

**行业分类：**
- 气候/天气
- 商业/工业
- 教育
- 环境
- 卫生
- 住房
- 交通
- 公用设施

**API服务：**
- Map APIs
- Dataset API (OGC WFS/WMS, ArcGIS REST API)
- Dataset API Explorer
- OGC Catalogue Service

**在线工具：**
- GeoAddress Finder: 地址查询
- GeoSpatialiser: 空间分析
- GeoVisualiser: 可视化
- Geo-tagging Tool: 地理标记
- Open3Dhk: 香港3D地图

### 2.6 RT Wilson 免费GIS数据

**网址**: http://freegisdata.rtwilson.com/

免费GIS数据汇总网站，提供超过500个免费地理数据集：

| 分类 | 数据类型 | 主要数据源 |
|------|----------|----------|
| **自然地理** | 地形/高程/气象/水文 | SRTM, WorldClim, HydroSHEDS |
| **人文地理** | 人口/交通/边界/POI | WorldPop, OSM, GADM |
| **环境生态** | 土地覆盖/生物多样性 | WWF, MODIS, IUCN |
| **气象气候** | 天气/气候/灾害 | WorldClim, NOAA, IBTrACS |
| **国家数据** | 各国专题数据 | 各国政府开放数据 |

**热门数据链接：**

| 用途 | 链接 |
|------|------|
| 自然地理综合 | https://www.naturalearthdata.com |
| 地形数据SRTM | https://dwtkns.com/srtm/ |
| 气象WorldClim | https://www.worldclim.org/ |
| 高程ETOPO1 | https://www.ngdc.noaa.gov/mgg/global/global.html |
| 水文HydroSHEDS | https://www.hydrosheds.org/products |
| 全球行政边界GADM | https://gadm.org/data.html |
| 人口WorldPop | https://www.worldpop.org.uk/ |
| 土地覆盖MODIS | https://earthobservatory.nasa.gov/Newsroom/view.php?id=22585 |
| 历史边界CShapes | https://www.weidmann.ws/projects/cshapes/ |
| 冰川RGI | https://www.glims.org/RGI/ |

**按国家/地区：**
- 中国: https://freegisdata.rtwilson.com/#china
- 美国: https://freegisdata.rtwilson.com/#united-states-of-america-usa
- 加拿大: https://freegisdata.rtwilson.com/#canada
- 英国: https://freegisdata.rtwilson.com/#united-kingdom-uk
- 澳大利亚: https://freegisdata.rtwilson.com/#australia

### 2.9 中国常用GIS数据源汇总

**综合性数据平台：**

| 数据源 | 网址 | 数据类型 |
|--------|------|----------|
| 全国地理信息资源目录系统 | https://www.webmap.cn | 基础地理/DEM |
| 中国科学院地理空间数据 | https://www.gscloud.cn | 遥感/GIS |
| 国家基础地理信息中心 | https://www.ngcc.cn | 基础地形 |
| 天地图 | https://www.tianditu.gov.cn | 底图服务 |

**行政区划/边界：**

| 数据源 | 网址 | 说明 |
|--------|------|------|
| GADM中国 | https://gadm.org/data.html | 全球行政边界 |
| 竹山数据 | https://www.zhushandata.com | 1:100万公众版 |

**遥感/卫星数据：**

| 数据源 | 网址 | 说明 |
|--------|------|------|
| 地理所遥感数据 | https://www.gscloud.cn | Landsat/Sentinel |
| USGS Earth Explorer | https://earthexplorer.usgs.gov | 全球卫星 |

**交通/POI：**

| 数据源 | 网址 | 说明 |
|--------|------|------|
| OpenStreetMap中国 | https://www.openstreetmap.org | 道路/建筑 |
| 百度地图智慧眼 | https://huiyan.baidu.com/ | 城市数据 |
| BIGEMAP | https://www.bigemap.com | 下载器 |

**气象/环境：**

| 数据源 | 网址 | 说明 |
|--------|------|------|
| NOAA夜间灯光 | https://www.ngdc.noaa.gov/eog/download.html | 人口密度 |
| 国家气象科学数据 | https://data.cma.cn | 气象数据 |

## 6. 免费遥感影像数据源

### 6.1 Landsat 数据

**网址**: https://earthexplorer.usgs.gov

由 NASA 和 USGS 共同维护的免费卫星数据：

| 卫星 | 分辨率 | 波段 |
|------|--------|------|
| Landsat 1-5 | 60m | MSS |
| Landsat 7 | 15m/30m | ETM+ |
| Landsat 8-9 | 15m/30m | OLI/TIRS |

**下载方式：**
1. 注册免费账号
2. 选择数据范围
3. 筛选数据集 (Collection 2 Level-2)
4. 下载

**其他下载源：**
- USGS GloVIS: https://glovis.usgs.gov/
- Google Cloud: gs://gcp-public-data-landsat/
- AWS Open Data: https://registry.opendata.aws/landsat/

### 6.2 Sentinel 数据

**网址**: https://browser.dataspace.copernicus.eu/

欧盟哥白尼计划免费卫星数据：

| 卫星 | 分辨率 | 说明 |
|------|--------|------|
| Sentinel-1 | 5-20m | 雷达 (SAR) |
| Sentinel-2 | 10-60m | 高分辨率光学 |
| Sentinel-3 | 1km | 海洋/大气 |

**Sentinel-2 特点：**
- 12个光谱波段
- 10m分辨率（可见光）
- 全球覆盖周期 5天

### 6.3 MODIS 数据

**网址**: https://eos.com/blog/free-satellite-imagery-sources/

NASA 中等分辨率成像光谱仪：

| 卫星 | 分辨率 | 应用 |
|------|--------|------|
| Terra | 250-1000m | 陆地/大气 |
| Aqua | 250-1000m | 海洋/大气 |

### 6.4 免费遥感影像平台汇总

| 平台 | 网址 | 数据类型 |
|------|------|----------|
| USGS Earth Explorer | https://earthexplorer.usgs.gov | Landsat/Sentinel |
| Copernicus Access Hub | https://browser.dataspace.copernicus.eu/ | Sentinel |
| EOSDA LandViewer | https://eos.com/blog/free-satellite-imagery-sources/ | 多源 |
| Google Earth Engine | https://code.earthengine.google.com/ | +Landsat/Sentinel |
| AWS Open Data | https://registry.opendata.aws/ | Landsat |
| 地理所遥感数据 | https://www.gscloud.cn | Landsat/Sentinel |
| NASA Earthdata | https://earthdata.nasa.gov/ | NASA全系列 |

**批量下载工具：**
- Landsat Bulk Download Application (USGS)
- QGIS Semi-Automatic Classification Plugin

**网址**: https://guides.library.upenn.edu/globalgis

宾夕法尼亚大学图书馆全球GIS数据指南：

| 分类 | 数据类型 | 主要链接 |
|------|----------|----------|
| 边界位置 | 行政边界/地名 | GADM, GeoNames, Natural Earth |
| 高程环境 | 地形/土壤/气候 | USGS, UNEP, WorldClim |
| 生物 | 物种/生态 | IUCN, Global Forest Watch |
| 社会经济 | 人口/冲突/健康 | LandScan, ACLED, HDX |
| 交通 | 道路/港口/铁路 | Global Roads, GTFS, World Port Index |
| 农业 | 作物/土地 | Crop Calendar, EarthStat |
| 水文 | 洪水/湖泊 | HydroSHEDS, Global Lakes |

**按区域划分：**
- 全球: https://guides.library.upenn.edu/globalgis
- 欧洲: https://guides.library.upenn.edu/c.php?g=475518&p=3254771
- 非洲: https://guides.library.upenn.edu/c.php?g=475518&p=3254772
- 亚洲: https://guides.library.upenn.edu/c.php?g=475518&p=3254775
- 大洋洲: https://guides.library.upenn.edu/c.php?g=475518&p=3254778

### 2.8 GIS Geography 免费数据汇总

**网址**: https://gisgeography.com/best-free-gis-data-sources-raster-vector/

GIS Geography 网站精选的10个最佳免费GIS数据源：

| 排名 | 数据源 | 网址 | 数据类型 |
|------|--------|------|--------|
| 1 | Natural Earth | https://www.naturalearthdata.com | 矢量/栅格全球数据 |
| 2 | USGS Earth Explorer | https://earthexplorer.usgs.gov | 卫星影像/DEM |
| 3 | OpenStreetMap | https://www.openstreetmap.org | 道路/建筑/POI |
| 4 | Esri Open Data Hub | https://opendata.arcgis.com/ | 250000+数据集 |
| 5 | NASA SEDAC | https://sedac.ciesin.columbia.edu | 人口/社会经济 |
| 6 | UNEP Data Explorer | https://geodata.grid.unep.ch | 环境数据 |
| 7 | NASA NEO | https://neo.gsfc.nasa.gov | 气候/环境 |
| 8 | Sentinel | https://browser.dataspace.copernicus.eu/ | 哨兵卫星影像 |
| 9 | Open Topography | https://opentopography.org | LiDAR/高分辨率 |
| 10 | TerraPopulus | https://terra.ipums.org | 人口普查 |

**额外推荐：**
- DIVA-GIS (按国家下载): https://www.diva-gis.org/gdata
- Overture Maps: https://explore.overturemaps.org
- openlandmap: https://openlandmap.org

**免费卫星影像：** https://gisgeography.com/free-satellite-imagery-data-list/
**免费DEM：** https://gisgeography.com/free-global-dem-data-sources/

### 2.5 哈佛大学数据源

**Harvard Geospatial Library**: https://hgl.harvard.edu

哈佛大学地理空间图书馆，提供全球/区域/本地尺度空间数据：

| 数据类型 | 说明 |
|----------|------|
| 人口普查数据 | 全球历史普查数据 |
| 道路网络 | 道路数据 |
| 高程模型 | DEM数据 |
| 地名位置 | 地理名称 |
| 历史地图 | 扫描地图数字化 |

**Harvard CGA 公共数据资源**: https://gis.harvard.edu/public-data-resources

**本地数据（美国）：**
- Mass GIS: https://www.mass.gov/mgis
- City of Boston: https://data.boston.gov/dataset?groups=geospatial
- Metro Boston Data Common: https://www.metrobostondatacommon.org/

**美国联邦数据：**
- USGS National Map: https://viewer.nationalmap.gov/viewer/
- USGS National Map Services: https://viewer.nationalmap.gov/services/
- Building Footprints: https://github.com/Microsoft/USBuildingFootprints/
- EPA Environmental Justice: https://dataverse.harvard.edu/dataverse/ejtools
- USDA Cropland Data: https://croplandcros.scinet.usda.gov/

**历史地图：**
- OldMapsOnline: https://www.oldmapsonline.org/
- David Rumsey Map Collection: https://www.davidrumsey.com/
- US Library of Congress: https://www.loc.gov/maps/collections/
- US Coast Survey Historical: https://www.historicalcharts.noaa.gov/

**全球数据：**
- Humanitarian Data Exchange (HDX): https://data.humdata.org/
  - 人口密度
  - 相对财富指数
  - 人口流动图
  - 社会联系指数
- geoBoundaries: https://www.geoboundaries.org/index.html#getdata
- GADM: https://gadm.org/data.html
- GBIF: https://www.gbif.org/
- iNaturalist: https://www.inaturalist.org/observations

**备份数据：**
- Harvard Library Innovation Lab Archive: https://lil.law.harvard.edu/blog/2025/02/06/announcing-data-gov-archive/
- Harvard Dataverse: https://dataverse.harvard.edu/

## 3. 数据格式说明

### 常见矢量格式

| 格式 | 说明 | 适用场景 |
|------|------|----------|
| Shapefile | ESRI矢量格式 | 通用 |
| GeoJSON | JSON格式矢量 | Web开发 |
| KML | Google Earth | 可��化 |
| GPX | GPS轨迹 | 导航 |

### 常见栅格格式

| 格式 | 说明 | 适用场景 |
|------|------|----------|
| GeoTIFF | 带地理坐标的TIFF | 卫星影像 |
| COG | 云优化GeoTIFF | 云存储 |
| DEM | 数字高程模型 | 地形分析 |

### 常见服务格式

| 格式 | 说明 | 协议 |
|------|------|------|
| WMTS | 瓦片地图服务 | REST |
| WMS | 地图服务 | OGC |
| WFS | 要素服务 | OGC |
| TMS | 瓦片地图服务 | XYZ |

## 4. 数据下载工具

### 4.1 命令行工具

**osmexport:**
```bash
osmexport --area bounding_box --format geojson
```

**gdal_translate:**
```bash
gdal_translate input.tif output.png
```

### 4.2 Python 库

**rioxarray:**
```python
import rioxarray
dataset = rioxarray.open_rasterio("input.tif")
```

**osmnx:**
```python
import osmnx
gdf = osmnx.geocode_to_gdf("Beijing, China")
```

### 4.3 QGIS 下载

- 插件: OSM place search
- XYZ Tiles: 天地图/OSM

## 5. 常用下载链接速查

| 用途 | 链接 |
|------|------|
| 全球边界 | https://www.naturalearthdata.com/downloads/110m-cultural-vectors/ |
| 全球道路 | https://www.geofabrik.de/ |
| 卫星影像 | https://earthexplorer.usgs.gov |
| 地形DEM | https://opentopography.org |
| 哈佛地理图书馆 | https://hgl.harvard.edu |
| 哈佛Dataverse | https://dataverse.harvard.edu/ |
| HDX人道数据 | https://data.humdata.org/ |
| GADM行政边界 | https://gadm.org/data.html |
| geoBoundaries | https://www.geoboundaries.org/index.html#getdata |
| Mass GIS | https://www.mass.gov/mgis |
| 香港CSDI | https://portal.csdi.gov.hk/csdi-webpage/ |
| RT Wilson 免费GIS数据 | http://freegisdata.rtwilson.com/ |
| UPenn全球GIS数据指南 | https://guides.library.upenn.edu/globalgis |
| GIS Geography免费数据 | https://gisgeography.com/best-free-gis-data-sources-raster-vector/ |
| 中国基础地理数据 | https://www.webmap.cn |