# GeoServer-py API 快速参考

## GeoServer 类

### 初始化

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver",
    headers={},        # 自定义请求头
    cookies={},       # 自定义 cookies
    auth=None,       # 认证对象
    allow_redirects=True,
    proxies={},      # 代理设置
    verify=True,     # SSL 验证
    cert=None       # 证书
)
```

### 关于 / 状态

| 方法 | 返回 |
|------|------|
| `gs.get_manifest()` | GeoServer 清单 (JSON/XML) |
| `gs.get_version()` | 版本信息 |
| `gs.get_status()` | 系统状态 |
| `gs.get_about()` | 关于信息 |

### 工作区 (Workspaces)

```python
# 创建
gs.create_workspace(body={"workspace": {"name": "ws_name"}})

# 获取所有
gs.get_workspaces()

# 获取单个
gs.get_workspace("workspace_name")

# 删除
gs.delete_workspace("workspace_name", recurse=True)
```

### 数据存储 (Data Stores)

```python
# 创建 Shapefile 存储
body = {
    "dataStore": {
        "name": "store_name",
        "description": "描述",
        "connectionParameters": {
            "url": "file:data/shapefiles/data.shp",
            "namespace": "http://workspace"
        }
    }
}
gs.create_datastore(body=body, workspace="workspace_name")

# 创建 PostGIS 存储
body = {
    "dataStore": {
        "name": "postgis_store",
        "description": "PostGIS",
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
gs.create_datastore(body=body, workspace="workspace_name")

# 上传 Shapefile (zip)
gs.upload_shapefile(
    path="data.zip",
    workspace="workspace_name",
    store="store_name",
    update=True
)

# 获取存储列表
gs.get_stores(workspace="workspace_name")

# 获取单个存储
gs.get_datastore("store_name", workspace="workspace_name")

# 删除存储
gs.delete_datastore("store_name", workspace="workspace_name", recurse=True)
```

### 覆盖存储 (Coverage Stores)

```python
# 创建
body = {
    "coverageStore": {
        "name": "coverage_name",
        "type": "GeoTIFF"
    }
}
gs.create_coveragestore(body=body, workspace="workspace_name")

# 上传 GeoTIFF / ImageMosaic
gs.upload_coverage_store(
    file="raster.tif",
    workspace="workspace_name",
    name="raster_store",
    format="geotiff",         # "geotiff", "worldimage", "imagemosaic"
    update_bbox=True,
    filename="custom.tif"       # 用于 mosaic 正则匹配
)

# 获取覆盖存储
gs.get_coveragestore("store_name", workspace="workspace_name")

# 删除
gs.delete_coveragestore("store_name", workspace="workspace_name", recurse=True)
```

### 要素类型 (Feature Types)

```python
# 发布 (从 PostGIS)
body = {
    "featureType": {
        "name": "layer_name",
        "nativeName": "table_name",
        "srs": "EPSG:4326",
        "nativeBoundingBox": {
            "minx": -180, "maxx": 180,
            "miny": -90, "maxy": 90,
            "crs": "EPSG:4326"
        }
    }
}
gs.create_featuretype(body=body, workspace="workspace_name", store="store_name")

# 获取
gs.get_featuretype("layer_name", workspace="workspace_name", store="store_name")

# 更新
gs.update_featuretype(body=body, workspace="workspace_name", store="store_name", feature_type="layer_name")

# 删除
gs.delete_featuretype("layer_name", workspace="workspace_name", store="store_name")
```

### 覆盖 (Coverages)

```python
# 发布
body = {
    "coverage": {
        "name": "coverage_name",
        "nativeName": "file_name",
        "srs": "EPSG:4326"
    }
}
gs.create_coverage(body=body, workspace="workspace_name", store="coverage_store")

# 获取
gs.get_coverage("coverage_name", workspace="workspace_name", store="coverage_store")

# 删除
gs.delete_coverage("coverage_name", workspace="workspace_name", store="coverage_store")
```

### 图层 (Layers)

```python
# 获取所有
gs.get_layers()

# 获取工作区图层
gs.get_layers(workspace="workspace_name")

# 获取存储图层
gs.get_layers(workspace="workspace_name", store="store_name")

# 获取单个图层
gs.get_layer("layer_name", workspace="workspace_name", store="store_name")
```

### 图层组 (Layer Groups)

```python
# 创建
body = {
    "layerGroup": {
        "name": "group_name",
        "mode": "NAMED",
        "layers": ["layer1", "layer2"]
    }
}
gs.create_layergroup(body=body, workspace="workspace_name")

# 获取
gs.get_layergroups()

# 获取单个
gs.get_layergroup("group_name", workspace="workspace_name")

# 删除
gs.delete_layergroup("group_name", workspace="workspace_name")
```

### 样式 (Styles)

```python
# 上传
gs.upload_style(
    style="style.sld",
    workspace="workspace_name",      # 可选
    style_name="style_name"    # 可选
)

# 获取所有
gs.get_styles()

# 获取工作区样式
gs.get_styles(workspace="workspace_name")

# 获取单个
gs.get_style("style_name", workspace="workspace_name")

# 删除
gs.delete_style("style_name", workspace="workspace_name")

# 设置默认样式
gs.set_default_style(
    style="style_name",
    layer="layer_name",
    workspace="workspace_name",
    store="store_name"
)
```

### 字体 (Fonts)

```python
# 获取所有字体 (只读)
gs.get_fonts()
```

### 安全 (Security)

```python
# 访问规则
gs.get_access_rules()
gs.create_access_rule(body=rule_body)
gs.delete_access_rule(rule_body)

# 用户
gs.get_users()
gs.create_user(body=user_body)
gs.delete_user("username")

# 角色
gs.get_roles()
gs.create_role(body=role_body)
gs.delete_role("rolename")

# 规则角色映射
gs.get_role_rules("rolename")
gs.create_role_rule(body=rule_body)
```

## GeoWebCache 类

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
    layer="workspace:layer_name",
    zoomStart=0,
    zoomEnd=15,
    format="image/png",
    type="seed",      # "seed", "reseed", "truncate"
    threadCount=4,
    className=None,
    tileIndex=None,
    useTilesetRecurse=False,
    recurse=True
)
```

### 切片状态

```python
gwc.get_status(layer="workspace:layer_name")
gwc.get_seed_status(layer="workspace:layer_name")
```

### 清理缓存

```python
# 清理特定图层
gwc.truncate(layer="workspace:layer_name")

# 清理所有
gwc.truncate(layer=None, recurse=True)
```

### GWC 存储

```python
gwc.get_stores()
gwc.get_store("store_name")
gwc.create_store(body=body)
gwc.delete_store("store_name")
```

## 请求格式

所有方法支持 `format` 参数 (`json` 或 `xml`):

```python
# JSON (默认)
gs.get_workspaces(format="json")

# XML
gs.get_workspaces(format="xml")
```

## 异常处理

```python
from geoserver.exceptions import (
    GeoServerError,
    ConnectionError,
    ExecutionError,
    MissingSchemaError,
    InvalidDatatypeError
)
```