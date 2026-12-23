# PostGIS 数据导入

本指南介绍如何从 PostGIS 数据库导入数据到 GeoServer。

## 方法一：使用 ogr2ogr 预处理 + 发布

### 前提条件

- 已有 PostGIS 数据库
- 安装了 GDAL/OGR 工具（用于 `ogr2ogr`）

### 步骤 1: 导入 Shapefile 到 PostGIS

```bash
ogr2ogr -f PostgreSQL \
    PG:"host=localhost port=5432 user=admin dbname=db password=postgres" \
    landuse.shp \
    -nlt PROMOTE_TO_MULTI \
    -lco OVERWRITE=YES
```

参数说明:
- `-nlt PROMOTE_TO_MULTI`: 将几何类型提升为 MULTI
- `-lco OVERWRITE=YES`: 如果表存在则覆盖

### 步骤 2: 在 GeoServer 中创建 PostGIS 存储

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 创建工作区
gs.create_workspace(body={"workspace": {"name": "demo"}})

# 创建 PostGIS 数据存储
body = {
    "dataStore": {
        "name": "postgis",
        "description": "PostGIS connection",
        "connectionParameters": {
            "host": "localhost",
            "port": "5432",
            "database": "db",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis",
            "schema": "public"
        }
    }
}
gs.create_datastore(body=body, workspace="demo")
print("PostGIS 存储已创建")
```

### 步骤 3: 发布表为图层

```python
# 发布表
body = {
    "featureType": {
        "name": "landuse",
        "nativeName": "landuse",  # PostGIS 表名
        "title": "Land Use",
        "abstract": "Land use data",
        "srs": "EPSG:4326"
    }
}
gs.create_featuretype(body=body, workspace="demo", store="postgis")
print("图层已发布")
```

### 步骤 4: 验证

```python
# 查看图层
layer = gs.get_layer("landuse", workspace="demo", store="postgis")
print(f"图层信息: {layer}")

# 获取 WFS URL
url = f"{gs.service_url}/demo/landuse/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=demo:landuse"
print(f"WFS URL: {url}")
```

## 方法二：直接使用 GeoServer 发布（表已存在）

如果表已经在 PostGIS 中，直接发布：

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 确保存储存在
# ... (创建 PostGIS 存储，见上面)

# 直接发布表 - GeoServer 会自动检测表结构
body = {
    "featureType": {
        "name": "buildings",
        "nativeName": "buildings",
        "srs": "EPSG:4326"
    }
}
gs.create_featuretype(body=body, workspace="demo", store="postgis")
```

## 方法三：使用 Docker Compose 环境变量

项目中提供了 docker-compose.yml，可以直接使用预配置的环境：

```bash
# 启动服务
docker-compose up -d

# 或者使用 PostgreSQL 的默认配置
# host: postgis
# port: 5432
# database: db
# user: admin
# password: postgres
```

```python
# 使用 Docker Compose 配置
body = {
    "dataStore": {
        "name": "postgis",
        "description": "PostGIS connection",
        "connectionParameters": {
            "host": "postgis",  # Docker 服务名
            "port": "5432",
            "database": "db",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis"
        }
    }
}
gs.create_datastore(body=body, workspace="demo")
```

## 高级配置

### 多个 PostGIS 扩展

如果使用多个 PostGIS 扩展 (postgis, hstore, postgis_topology, postgis_raster, pgrouting):

```python
body = {
    "dataStore": {
        "name": "postgis_full",
        "connectionParameters": {
            "host": "localhost",
            "port": "5432",
            "database": "db",
            "user": "admin",
            "passwd": "postgres",
            "dbtype": "postgis",
            "PostGISgis_extension": "postgis,postgis_topology,hstore",
            "raster": "true"
        }
    }
}
```

### 主键配置

如果表没有主键，需要指定:

```python
body = {
    "featureType": {
        "name": "landuse",
        "nativeName": "landuse",
        "srs": "EPSG:4326",
        "metadata": {
            "entry": [
                {"@key": "kmlReflectorMode", "#superoverlayMode": "auto"},
                {"@key": "cachingEnabled", "$": "true"},
                {"@key": "fetchSize", "$": "0"}
            ]
        }
    }
}
```

## 常见问题

### Q: 发布失败，提示 "No suitable match found for native name"

A: 表名与存储中的其他表冲突，或 PostGIS 连接参数不正确。

### Q: 几何列为空

A: 检查几何列名是否为默认的 `wkb_geometry` 或 `geom`。如不同，需要指定:

```python
body = {
    "featureType": {
        "name": "landuse",
        "nativeName": "landuse",
        "geometry": {
            "name": "the_geom",  # 指定几何列名
            "type": "MultiPolygon",
            "srs": "EPSG:4326"
        }
    }
}
```

### Q: 中文显示乱码

A: 设置 PostGIS 连接编码:

```python
body = {
    "dataStore": {
        "connectionParameters": {
            # ...
            "charset": "UTF-8"
        }
    }
}
```

## 清理

```python
# 删除图层
gs.delete_featuretype("landuse", workspace="demo", store="postgis")

# 删除存储
gs.delete_datastore("postgis", workspace="demo", recurse=True)
```