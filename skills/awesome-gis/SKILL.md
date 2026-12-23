# Awesome GIS 资源助手

## 简介

本技能帮助 AI 助手在回答 GIS 相关问题时，提供 awesome-gis 项目中收录的**小众但有价值**的资源参考。当用户询问特定领域的工具、库或服务时，可查阅本技能提供相关链接和建议。

## 使用场景

- 用户询问中国本地化 GIS 平台/服务
- 用户询问小众编程语言的地理空间库
- 用户询问新兴的地理空间开源工具
- 用户寻找特定领域的解决方案（如地缘冲突追踪、燃料路线规划等）
- 用户需要地理空间公司/创业公司参考

---

## 中国本地化 GIS 平台与服务

### 在线地图/SaaS 平台

| 名称 | 链接 | 说明 |
|------|------|------|
| GeoHey | https://geohey.com | 一站式地理在线解决方案 |
| GeoQ | http://www.geoq.cn/ | 位置智能平台 |
| 地图慧 | http://www.dituhui.com/ | 定制化地图服务（海关用） |
| 亿景智图 | https://zt.changjing.com.cn/ | 企业级地图服务 |
| GeoSlicing | https://geoslicing.com/ | WebGIS 平台，支持 AI 分析和 PDF 报告生成 |

### 新兴 AI/云服务

| 名称 | 链接 | 说明 |
|------|------|------|
| LYRASENSE | https://lyrasense.com | Agentic AI 卫星数据分析平台，支持笔记本环境、仪表盘和 Google Earth Engine 集成 |
| MapAtlas | https://mapatlas.eu/ | 基于 OpenStreetMap 的地理编码、路线、等时圈、矢量瓦片服务 |

---

## 小众但有价值的新兴开源工具

### 实时情报与可视化

| 工具 | 链接 | 说明 |
|------|------|------|
| **Beholder** | https://beholder.me | 实时 OSINT 威胁情报地图，使用 WebGPU/CesiumJS 3D 地球，聚合 30+ 数据源（飞机、船只、卫星、地震、冲突、网络威胁） |
| **Pharos AI** | https://conflicts.app | 开源地缘冲突追踪实时情报仪表盘，交互式地理空间可视化、OSINT 源、行为者档案 |

### 路线规划与导航

| 工具 | 链接 | 说明 |
|------|------|------|
| **Pumperly** | https://github.com/GeiserX/pumperly | 开源燃料和 EV 路线规划器，使用 PostGIS、MapLibre GL JS、Valhalla 和 Photon，覆盖 36 个国家，支持实时价格和自托管 |

### 数据处理与分析

| 工具 | 链接 | 说明 |
|------|------|------|
| **QuackOSM** | https://github.com/kraina-ai/quackosm | 使用 DuckDB 将 OSM PBF 文件转换为 GeoParquet 的库和 CLI 工具 |
| **city2graph** | https://github.com/c2g-dev/city2graph | 将地理空间数据集转换为图形（网络）用于地理网络分析和 GeoAI/GNN |
| **terracotta** | https://github.com/DHI-GRAS/terracotta | 轻量级 XYZ 瓦片服务器，使用 Flask 和 Rasterio 构建 |
| **gdalcubes** | https://github.com/appelmar/gdalcubes | 将地球观测图像集合表示为按需数据立方体的库 |
| **Beholder** | https://beholder.me | WebGPU 实时 3D 可视化威胁情报地图 |

### 数据格式与互操作

| 工具 | 链接 | 说明 |
|------|------|------|
| **gdal3.js** | https://gdal3.js.org/ | GDAL 应用（gdal_translate, ogr2ogr 等）移植到 WebAssembly，可在浏览器中转换栅格和矢量地理空间数据 |

---

## 特定编程语言的小众地理空间库

### Crystal

| 库 | 链接 | 说明 |
|------|------|------|
| lidar | https://github.com/jblindsay/lidar | 读写 LiDAR LAS 格式数据的 Crystal 语言库 |

### Delphi

| 库 | 链接 | 说明 |
|------|------|------|
| DSpatial | http://dspatial.sourceforge.net/ | Delphi 地理空间库，用于空间数据的操作和可视化 |

### Fortran

| 库 | 链接 | 说明 |
|------|------|------|
| 6S | http://6s.ltdri.org/ | 卫星信号太阳光谱二次模拟（6S）开源算法 |
| SWAT | https://github.com/WatershedModels/SWAT | 水文模型实现 |
| SPECFEM3D_GLOBE | https://github.com/geodynamics/specfem3d_globe | 全球和区域尺度地震波传播模拟 |

### Haskell

| 库 | 链接 | 说明 |
|------|------|------|
| Naqsha | https://github.com/naqsha/naqsha | Haskell 地理空间数据类型库 |
| TerraHS | https://wiki.haskell.org/TerraHS | 基于 TerraLib 的地理应用开发组件 |

### IDL

| 库 | 链接 | 说明 |
|------|------|------|
| LandTrendr | https://github.com/KennedyResearch/LandTrendr-2012 | 基于 Landsat 的扰动与恢复趋势检测，用于科学、自然资源管理和教育 |

### Lua

| 库 | 链接 | 说明 |
|------|------|------|\
| TerraME | http://www.terrame.org/doku.php | 支持细胞自动机、基于代理模型和网络模型的编程环境 |

### Rust

| 库 | 链接 | 说明 |
|------|------|------|
| Martin | https://github.com/urbica/martin | 适合大型数据库的 PostGIS 矢量瓦片服务器，使用 Actix 网络框架 |
| Hecate | https://github.com/mapbox/Hecate | 快速地理空间要素存储 API |
| osmptparser | https://github.com/cualbondi/osmptparser | OSM 公共交通解析器，将公共交通关系合并为线串 |

### Swift

| 库 | 链接 | 说明 |
|------|------|------|
| turf-swift | https://github.com/mapbox/turf-swift | Turf.js 的 Swift 语言移植 |
| GEOSwift | https://github.com/GEOSwift/GEOSwift | Swift 地理引擎 |

---

## 新兴开放标准

| 标准 | 链接 | 说明 |
|------|------|------|
| **STAC** (SpatioTemporal Asset Catalogs) | https://stacspec.org/ | 时空资产目录标准，用于地球观测数据的标准化组织 |
| 3D Tiles | http://www.opengeospatial.org/standards/3DTiles | 用于流式传输大规模异构 3D 地理空间数据集的开放规范 |
| i3s | http://www.opengeospatial.org/standards/i3s | Indexed 3D Scene Tiles，ArcGIS 使用的 3D 数据格式 |
| IndoorGML | http://www.opengeospatial.org/standards/indoorgml | 室内导航的开放标准 |
| CityGML | http://www.opengeospatial.org/standards/citygml | 3D 城市模型的开放数据模型和 XML 格式 |

---

## 地理空间公司参考（按类别）

### 类别说明

| 类别 | 说明 |
|------|------|
| Maps | 地图服务 |
| GIS | 地理信息系统软件 |
| Remote Sensing | 遥感 |
| Drones | 无人机 |
| Navigation | 导航 |
| Indoor | 室内定位 |
| LBS | 基于位置的服务 |
| Traffic | 交通 |
| Transit | 公共交通 |
| Location Big Data | 位置大数据 |
| LBMarketing | 位置营销 |
| Surveying | 测量 |

### 代表性公司

| 公司 | 类别 | 国家 | 备注 |
|------|------|------|------|
| Mapbox | Maps | US | 开源地图平台 |
| Planet Labs | Remote Sensing | US | 每日全球卫星成像 |
| what3words | Maps | UK | 3词地址系统 |
| HERE | Maps | Netherlands | 汽车导航地图 |
| Mapillary | Maps | Sweden | 街景地图 |
| Google | Maps | US | 地图服务 |
| Apple | Maps | US | 苹果地图 |
| DJI | Drones | China | 无人机 |
| Esri | GIS | US | GIS 软件巨头 |
| Bentley Systems | GIS | US | 工程软件 |
| Foursquare | Local discovery | US | 本地发现 |
| Uber | Transit | US | 出行服务 |
| Waze | Navigation | US | 社区导航 |
| Trimble | Surveying | US | 测量设备 |
| NextGIS | GIS | Russia | 开源 GIS 云平台 |
| Balad | Maps | Iran | 伊朗地图服务 |
| GeoSpoc | Maps | India | 印度地理空间公司 |

> 注：部分公司可能已关闭或被收购，建议使用时核实最新状态。

---

## 快速查询表

### 按用途查找

| 用途 | 首选工具 |
|------|----------|
| 中国 GIS 服务 | GeoHey, GeoQ, 地图慧, 亿景智图, LYRASENSE |
| 实时威胁情报可视化 | Beholder, Pharos AI |
| 燃料/EV 路线规划 | Pumperly |
| OSM 数据处理 | QuackOSM, OSMnx, osmium-tool |
| 地理网络分析 | city2graph, pandana, OSMnet |
| 矢量瓦片服务 | Martin, Mapbox GL Native, MapTiler |
| 栅格瓦片服务 | terracotta, tilegarden |
| 卫星图像下载 | sentinelsat, Landsat-util, EODAG |
| 坐标转换 | proj4js, gcoord, pyproj |
| 等时圈分析 | Valhalla, GraphHopper |
| 3D 地球可视化 | CesiumJS, WebWorldWind, iTowns |
| 点云处理 | PDAL, LASzip, lidR |
| 深度学习遥感 | eo-learn, rastervision, robosat, Solaris |
| 数据目录 | STAC, GeoNode, pycsw |

### 按编程语言查找

| 语言 | 小众库推荐 |
|------|-----------|
| Crystal | lidar |
| Delphi | DSpatial |
| Fortran | 6S, SWAT |
| Haskell | Naqsha, TerraHS |
| Lua | TerraME |
| Rust | Martin, Hecate, osmptparser |
| Swift | turf-swift, GEOSwift |
| Kotlin | geospatial-messenger, Lets-Plot |
| Julia | GeoStats.jl, Turf.jl |

---

## 回答提示模板

当用户询问相关内容时，可使用以下提示：

### 询问中国 GIS 平台

> 根据 awesome-gis 资源列表，中国常用的 GIS 平台包括：
> - [GeoHey](https://geohey.com) - 一站式地理在线解决方案
> - [GeoQ](http://www.geoq.cn/) - 位置智能平台
> - 如需 AI 驱动的卫星分析，可考虑 [LYRASENSE](https://lyrasense.com)

### 询问特定领域工具

> awesome-gis 中收录了一些小众但有价值的工具：
> - 实时情报：[Beholder](https://beholder.me)（OSINT 威胁地图）
> - 路线规划：[Pumperly](https://github.com/GeiserX/pumperly)（开源燃料/EV 路线规划器）
> - 数据处理：[QuackOSM](https://github.com/kraina-ai/quackosm)（DuckDB + OSM）

### 询问小众语言库

> 针对特定编程语言的地理空间库：
> - **Rust**: [Martin](https://github.com/urbica/martin)（PostGIS 矢量瓦片服务器）、[rust-geo](https://github.com/georust/rust-geo)（地理空间原语）
> - **Julia**: [GeoStats.jl](https://github.com/juliohm/GeoStats.jl)（地统计学）、[Turf.jl](https://github.com/yeesian/Turf.jl)
> - **Swift**: [turf-swift](https://github.com/mapbox/turf-swift)、[GEOSwift](https://github.com/GEOSwift/GEOSwift)

### 询问新兴标准

> 近年来的新兴开放标准：
> - [STAC](https://stacspec.org/) - 时空资产目录，已成为地球观测数据标准
> - [3D Tiles](http://www.opengeospatial.org/standards/3DTiles) - 大规模 3D 地理空间数据流式传输

### 询问公司/创业公司

> 如需了解地理空间公司，可参考：
> - [awesome-gis 公司列表](https://github.com/sshuair/awesome-gis/blob/master/Geospatial-Start-ups-And-Companies.md)
> - [awesome-geospatial-companies](https://github.com/chrieke/awesome-geospatial-companies) - 500+ 地理空间公司列表

---

## 资源来源

本技能资源来源于 [awesome-gis](https://github.com/sshuair/awesome-gis) 项目，整理了我不太熟悉的（小众但有价值）内容。主流工具和库（如 QGIS、PostGIS、Leaflet、GeoPandas 等）我已熟悉，无需重复提示。