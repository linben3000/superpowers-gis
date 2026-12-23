# Image Mosaic 配置

Image Mosaic 用于管理多时相或多维栅格数据（如时序卫星数据）。

## 概述

Image Mosaic 将多个栅格文件组织为单一的Coverage，支持:
- 时序数据（按时间自动切片）
- 多波段数据
- 高程数据
- 自动发现和索引文件

## 简单上传

### 步骤 1: 创建工作区和存储

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 创建工作区
gs.create_workspace(body={"workspace": {"name": "mosaic"}})
```

### 步骤 2: 上传 Image Mosaic

```python
# 上传目录中的所有 tiff 文件
gs.upload_coverage_store(
    file="/data/tiffiles/",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic"
)
print("Image Mosaic 已创建")
```

GeoServer 会自动:
1. 扫描目录中的所有 `.tiff` / `.tif` / `.geotiff` 文件
2. 创建索引
3. 发布为单一的 Coverage

## 配置时间维度

### 文件命名规范

使用日期作为文件名:
```
satellite_20190101.tif
satellite_20190201.tif
satellite_20190301.tif
...
```

### 自动配置时间

```python
# 上传时指定正则提取时间
gs.upload_coverage_store(
    file="/data/satellite/",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic",
    filename="satellite_(\\d{8})\\.tiff$"  # 提取 8 位日期
)
```

### 手动配置时间属性

如果自动检测失败，手动配置 `indexer.properties`:

```properties
# indexer.properties (放在 mosaic 目录中)
Separator=_
PropertyCollectors=TimestampFileNameParser格林尼治
```

### 创建索引文件

```python
# 首先上传一个文件创建初始覆盖存储
gs.upload_coverage_store(
    file="/data/satellite/satellite_20190101.tif",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic"
)
```

然后配置 `datastore.properties` 和 `indexer.properties`:

```
# datastore.properties
Database=postgis
Host=localhost
Port=5432
Database=mapping
User=admin
Password=postgres
Schema=public
Loam=true
EstimatedExtent=false
validate=false

# indexer.properties  
TimeRegex=.*_(\d{8})\.tiff$
```

## 配置elevation (高程) 维度

### 文件命名

```
dem_0.tif
dem_100.tif
dem_200.tif
...
```

### 配置 indexer

```properties
# indexer.properties
Separator=_
PropertyCollectors=ResolutionIndexExtractor(ResolutionRange)
ElevationRegex=dem_(\d+)\.tiff$
```

## 配置 PostGIS 索引存储

Image Mosaic 需要 PostGIS 数据库存储元数据。

### 步骤 1: 创建数据库

```bash
psql -U admin -d db -c "CREATE DATABASE mosaic;"
```

### 步骤 2: 配置 datastore.properties

```properties
# mosaic 目录下的 datastore.properties
Database=postgis
Host=postgis
Port=5432
Database=mosaic
User=admin
Password=postgres
Schema=public
```

### 完整示例

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 使用 PostGIS 存储索引
body = {
    "dataStore": {
        "name": "mosaic_index",
        "description": "Mosaic index",
        "connectionParameters": {
            "host": "localhost",
            "port": "5432",
            "database": "mosaic",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis"
        }
    }
}
gs.create_datastore(body=body, workspace="mosaic")

# 创建 Image Mosaic
body = {
    "coverageStore": {
        "name": "time_series",
        "type": "ImageMosaic",
        "enabled": True
    }
}
gs.create_coveragestore(body=body, workspace="mosaic")

# 上传第一个文件初始化
gs.upload_coverage_store(
    file="/data/satellite/satellite_20190101.tif",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic"
)
```

## 高级配置

### 自动边界更新

```python
gs.upload_coverage_store(
    file="/data/raster/",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic",
    update_bbox=True  # 自动更新边界
)
```

### 使用外部覆盖存储

```python
# 引用外部目录，不复制文件
gs.upload_coverage_store(
    file="/data/external/",
    workspace="mosaic",
    name="external_mosaic",
    format="imagemosaic",
    method="external"
)
```

### 使用 URL

```python
# 从远程 URL 导入
gs.upload_coverage_store(
    file="https://example.com/data/raster.zip",
    workspace="mosaic",
    name="remote_mosaic",
    format="imagemosaic",
    method="url"
)
```

## 查询时序数据

### 获取图层范围

```python
layer = gs.get_coverage(
    "time_series",
    workspace="mosaic",
    store="time_series"
)
print(f"时间范围: {layer.get('dimensions', {}).get('time', {})}")
```

### WMS 时间请求

```
http://localhost:8080/geoserver/mosaic/time_series/wms?
    service=WMS&
    version=1.1.1&
    request=GetMap&
    layers=mosaic:time_series&
    time=2019-02-01T00:00:00.000Z&
    format=image/png
```

## 常见问题

### Q: 上传失败 "Could not list files"

A: 检查目录路径是否正确，文件格式是否支持 (.tiff, .tif, .geotiff)。

### Q: 时间维度未启用

A: 需要配置 `indexer.properties`，或在 PostGIS 中手动配置时间列。

### Q: 文件太多导致内存问题

A: 使用 `--update` 参数分批上传，配置 `PropertyCollectors`。

### Q: 边界计算错误

A: 设置 `update_bbox=True` 或手动配置边界。

## 清理

```python
# 删除覆盖存储（保留文件）
gs.delete_coveragestore(
    "time_series",
    workspace="mosaic",
    recurse=True
)

# 删除覆盖存储（同时删除文件）
gs.delete_coveragestore(
    "time_series", 
    workspace="mosaic",
    delete_files=True,
    recurse=True
)
```