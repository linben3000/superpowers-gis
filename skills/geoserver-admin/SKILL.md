---
name: geoserver-admin
description: 帮助用户通过 geoserver-py 库管理 GeoServer 实例：创建工作区、配置数据存储、导入矢量/栅格数据、上传 Shapefile/GeoTIFF/Image Mosaic、发布图层、管理 SLD 样式和 GeoWebCache 缓存。使用场景包括：PostGIS 数据库连接配置、多维时序栅格配置、切片种子管理等。
---

# GeoServer 管理与数据导入技能

本技能帮助用户使用 `geoserver-py` 库管理 GeoServer 实例。`geoserver-py` 是一个轻量级的 GeoServer REST API Python 客户端，仅依赖 `requests` 库。

## 使用前提

1. 已安装 `geoserver-py`:
   ```bash
   pip install geoserver-py
   ```

2. 拥有 GeoServer 实例的访问凭据（URL、用户名、密码）

## 连接 GeoServer

```python
from geoserver import GeoServer

geoserver = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)
```

## 工作区管理

### 创建工作区

```python
geoserver.create_workspace(body={"workspace": {"name": "my_workspace"}})
```

### 获取所有工作区

```python
workspaces = geoserver.get_workspaces()
```

### 获取单个工作区

```python
workspace = geoserver.get_workspace("my_workspace")
```

### 删除工作区

```python
geoserver.delete_workspace("my_workspace", recurse=True)
```

## 数据存储管理

### 创建矢量数据存储 (Shapefile)

```python
body = {
    "dataStore": {
        "name": "my_store",
        "description": "My Shapefile store",
        "connectionParameters": {
            "url": "file:data/shapefiles/my_data.shp",
            "namespace": "http://my_workspace"
        }
    }
}
geoserver.create_datastore(body=body, workspace="my_workspace")
```

### 创建 PostGIS 数据存储

```python
body = {
    "dataStore": {
        "name": "postgis_store",
        "description": "PostGIS connection",
        "connectionParameters": {
            "host": "localhost",
            "port": "5432",
            "database": "db",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis"
        }
    }
}
geoserver.create_datastore(body=body, workspace="my_workspace")
```

### 上传 Shapefile (zip 包)

```python
geoserver.upload_shapefile(
    path="path/to/data.zip",
    workspace="my_workspace",
    store="my_store"
)
```

### 创建栅格数据存储 (Coverage Store)

```python
geoserver.create_coveragestore(
    body={"coverageStore": {"name": "raster_store", "type": "GeoTIFF"}},
    workspace="my_workspace"
)
```

### 上传 GeoTIFF

```python
geoserver.upload_coverage_store(
    file="path/to/raster.tif",
    workspace="my_workspace",
    name="my_raster",
    format="geotiff"
)
```

### 上传 Image Mosaic

Image Mosaic 用于管理多维栅格数据（如时序数据）:

```python
geoserver.upload_coverage_store(
    file="path/to/mosaic/",
    workspace="my_workspace",
    name="time_series",
    format="imagemosaic",
    filename=".*\\.tiff$"  # 用于 time/elevation 正则匹配
)
```

### 获取数据存储列表

```python
stores = geoserver.get_stores(workspace="my_workspace")
```

## 图层管理

### 从 Shapefile 发布���层

```python
geoserver.upload_shapefile(
    path="path/to/data.zip",
    workspace="my_workspace",
    store="my_store",
    update=True
)
```

### 从 PostGIS 表发布图层

```python
# 先发布 featuretype
body = {
    "featureType": {
        "name": "buildings",
        "nativeName": "buildings",
        "srs": "EPSG:4326",
        "nativeBoundingBox": {
            "minx": -180, "maxx": 180,
            "miny": -90, "maxy": 90,
            "crs": "EPSG:4326"
        }
    }
}
geoserver.create_featuretype(body=body, workspace="my_workspace", store="postgis_store")
```

### 发布 GeoTIFF 图层

```python
body = {
    "coverage": {
        "name": "my_raster",
        "nativeName": "my_raster",
        "srs": "EPSG:4326"
    }
}
geoserver.create_coverage(body=body, workspace="my_workspace", store="raster_store")
```

### 获取图层列表

```python
layers = geoserver.get_layers(workspace="my_workspace")
```

### 获取单个图层

```python
layer = geoserver.get_layer("my_layer", workspace="my_workspace", store="my_store")
```

### 删除图层

```python
geoserver.delete_layer("my_layer", workspace="my_workspace", store="my_store")
```

## 样式管理

### 上传 SLD 样式

```python
geoserver.upload_style(
    style="path/to/style.sld",
    workspace="my_workspace",
    style_name="my_style"
)
```

### 获取样式列表

```python
styles = geoserver.get_styles()
```

### 为图层设置样式

```python
geoserver.set_default_style(
    style="my_style",
    layer="my_layer",
    workspace="my_workspace",
    store="my_store"
)
```

## 字体管理

注意：GeoServer REST API 不支持添加/删除字体，只能列出可用字体:

```python
fonts = geoserver.get_fonts()
```

## GeoWebCache 缓存管理

### 导入 GeoWebCache

```python
from geoserver import GeoWebCache

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)
```

### 种子切片 (Seeding)

```python
gwc.seed(
    layer="my_workspace:my_layer",
    zoomStart=0,
    zoomEnd=15,
    format="image/png",
    threadCount=4
)
```

### 查看切片状态

```python
status = gwc.get_status(layer="my_workspace:my_layer")
```

### 清理缓存

```python
gwc.truncate(
    layer="my_workspace:my_layer",
    recurse=True
)
```

## 常用工作流示例

### 工作流 1: 上传 Shapefile 并发布图层

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 1. 创建工作区
gs.create_workspace(body={"workspace": {"name": "demo"}})

# 2. 上传 Shapefile（自动创建存储和发布图层）
gs.upload_shapefile(
    path="landuse.zip",
    workspace="demo",
    store="landuse",
    update=True
)

# 3. 为图层设置样式
gs.set_default_style(
    style="polygon",
    layer="landuse",
    workspace="demo",
    store="landuse"
)
```

### 工作流 2: 配置 PostGIS 数据源

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 1. 创建 PostGIS 存储
body = {
    "dataStore": {
        "name": "postgis",
        "description": "PostGIS connection",
        "connectionParameters": {
            "host": "postgis",
            "port": "5432",
            "database": "db",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis"
        }
    }
}
gs.create_datastore(body=body, workspace="demo")

# 2. 从已有表发布图层
body = {
    "featureType": {
        "name": "buildings",
        "nativeName": "buildings",
        "srs": "EPSG:4326"
    }
}
gs.create_featuretype(body=body, workspace="demo", store="postgis")
```

### 工作流 3: 配置 Image Mosaic 时序数据

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 1. 创建工作区
gs.create_workspace(body={"workspace": {"name": "mosaic"}})

# 2. 创建 Image Mosaic 覆盖存储
body = {
    "coverageStore": {
        "name": "time_series",
        "type": "ImageMosaic",
        "enabled": True
    }
}
gs.create_coveragestore(body=body, workspace="mosaic")

# 3. 上传栅格文件（需要配置 indexer 和 datastore.properties）
gs.upload_coverage_store(
    file="path/to/tiffiles/",
    workspace="mosaic",
    name="time_series",
    format="imagemosaic",
    filename=".*_(\\d{8})\\.tiff$"  # 提取日期
)
```

### 工作流 4: GeoWebCache 种子切片

```python
from geoserver import GeoWebCache

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 种子切片：zoom 0-10
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=10,
    format="image/png",
    threadCount=4
)

# 查看状态
import time
while True:
    status = gwc.get_status(layer="demo:landuse")
    if status.get("longName", {}).get("state") == "FINISHED":
        break
    time.sleep(5)

# 清理缓存
gwc.truncate(layer="demo:landuse", recurse=True)
```

## 错误处理

常见异常:

```python
from geoserver import GeoServer
from geoserver.exceptions import GeoServerError, ConnectionError

try:
    gs = GeoServer(
        service_url="http://localhost:8080/geoserver",
        username="admin",
        password="geoserver"
    )
    gs.get_version()
except ConnectionError as e:
    print(f"连接失败: {e}")
except GeoServerError as e:
    print(f"GeoServer 错误: {e}")
```

## API 快速参考

| 功能 | 方法 |
|------|------|
| 版本信息 | `gs.get_version()` |
| 状态检查 | `gs.get_status()` |
| 创建工作区 | `gs.create_workspace(body)` |
| 获取工作区 | `gs.get_workspaces()` |
| 删除工作区 | `gs.delete_workspace(name, recurse)` |
| 创建数据存储 | `gs.create_datastore(body, workspace)` |
| 上传 Shapefile | `gs.upload_shapefile(path, workspace, store)` |
| 创建覆盖存储 | `gs.create_coveragestore(body, workspace)` |
| 上传栅格 | `gs.upload_coverage_store(file, workspace, name, format)` |
| 发布要素类型 | `gs.create_featuretype(body, workspace, store)` |
| 发布覆盖 | `gs.create_coverage(body, workspace, store)` |
| 获取图层 | `gs.get_layers(workspace, store)` |
| 删除图层 | `gs.delete_layer(layer, workspace, store)` |
| 上传样式 | `gs.upload_style(style, workspace, style_name)` |
| 设置默认样式 | `gs.set_default_style(style, layer, workspace, store)` |
| 获取字体 | `gs.get_fonts()` |

## 相关文件

- API 详细参考: `references/api-quickref.md`
- 示例工作流: `references/examples/`