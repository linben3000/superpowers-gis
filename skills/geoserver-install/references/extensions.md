# GeoServer 扩展列表

本文档列出 GeoServer 可用的扩展及其安装方法。

## 扩展版本匹配

**重要**: 扩展版本必须与 GeoServer 主体版本完全匹配。

| GeoServer 版本 | 扩展下载路径 |
|---------------|--------------|
| 2.28.3 | `geoserver-2.28.3-*` |
| 2.28.x | `geoserver-2.28.x-*` |
| 3.0-SNAPSHOT | `geoserver-3.0-SNAPSHOT-*` |

下载源: `https://build.geoserver.org/geoserver/[VERSION]/`

---

## 稳定扩展

### 1. Vector Tiles ( vectortiles )

矢量切片扩展，提供 Mapbox Vector Tiles 和 GeoJSON 切片输出。

**用途**: 前端地图库（Mapbox GL、MapLibre 等）加载

**文件名**: `geoserver-{version}-vectortiles-plugin.zip`

**安装后新增输出格式**:
- `application/vnd.mapbox-vector-tile`
- `application/json;type=geojson`
- `application/json;type=topojson`

**验证**:
```bash
curl http://localhost:8080/geoserver/wms?service=WMS&version=1.1.1&request=GetCapabilities
# 查看 Tile Formats 部分
```

---

### 2. WPS Download ( wps-download )

WPS 下载扩展，提供数据下载功能。

**用途**: 下载矢量/栅格数据、批量下载

**文件名**: `geoserver-{version}-wps-download-plugin.zip`

**新增进程**:
- `gs:Download` - 数据下载
- `gs:RenderedImageDownload` - 渲染图下载

---

### 3. GeoPackage ( geopkg )

GeoPackage 扩展，支持 SQLite 格式导入导出。

**用途**: 移动端离线地图、交换格式

**文件名**: `geoserver-{version}-geopkg-plugin.zip`

**支持格式**:
- GeoPackage (.gpkg)
- SQLite

**数据类型**: 矢量、栅格

---

### 4. Monitoring ( monitor )

监控扩展，跟踪请求统计和性能。

**用途**: 性能监控、请求日志

**文件名**: `geoserver-{version}-monitor-plugin.zip`

**配置**: `data_dir/monitoring.properties`

**REST API**:
```
GET /geoserver/rest/monitoring/{resource}
```

---

### 5. Importer ( importer )

数据导入扩展，简化数据发布。

**用途**: 导入 Shapefile、GeoTIFF、GeoPackage

**文件名**: `geoserver-{version}-importer-plugin.zip`

**UI**: 管理界面新增 "Import Data" 菜单

**REST API**:
```
POST /geoserver/rest/import
```

---

### 6. NetCDF ( netcdf )

NetCDF 栅格扩展。

**用途**: 多维气象/海洋数据

**文件名**: `geoserver-{version}-netcdf-plugin.zip`

**依赖**: NetCDF native libraries

**配置**:
```xml
<gridExchange class="org.geotools.imageio.netcdf.NetCDFGDALGridExchange"/>
```

---

### 7. KML ( kml )

KML 输出扩展。

**用途**: Google Earth 集成

**文件名**: `geoserver-{version}-kml-plugin.zip`

**输出格式**:
- `application/vnd.google-earth.kml+xml`
- `application/vnd.google-earth.kmz`

---

### 8. GRIB ( grib )

GRIB 栅格扩展。

**用途**: 气象数据

**文件名**: `geoserver-{version}-grib-plugin.zip`

---

### 9. GeoFence ( geofence )

GeoFence 权限控制扩展。

**用途**: 细粒度数据访问控制

**文件名**: `geoserver-{version}-geofence-plugin.zip`

**配置**: `data_dir/geofence.properties`

---

### 10. CSS Styling ( css )

CSS 样式扩展。

**用途**: 使用 CSS 语法定义样式

**文件名**: `geoserver-{version}-css-plugin.zip`

**文件后缀**: `.css`

**官方文档**: `https://docs.geoserver.org/latest/en/user/styling/css/`

---

### 11. JP2K ( jp2k )

JPEG2000 栅格扩展。

**用途**: 高效栅格压缩

**文件名**: `geoserver-{version}-jp2k-plugin.zip`

---

### 12. libjpeg-turbo ( libjpeg-turbo )

JPEG 加速扩展。

**用途**: 提升 WMS 渲染性能

**文件名**: `geoserver-{version}-libjpeg-turbo-plugin.zip`

---

### 13. Inspire ( inspire )

INSPIRE 服务扩展。

**用途**: 欧盟 INSPIRE 标准

**文件名**: `geoserver-{version}-inspire-plugin.zip`

---

### 14. DXF Output ( dxf )

DXF 输出格式。

**用途**: CAD 软件导入

**文件名**: `geoserver-{version}-dxf-plugin.zip`

---

### 15. Excel Output ( excel )

Excel 输出格式。

**用途**: WFS Excel 输出

**文件名**: `geoserver-{version}-excel-plugin.zip`

---

### 16. MapML ( mapml )

MapML 地图扩展。

**用途**: Web 地图支持

**文件名**: `geoserver-{version}-mapml-plugin.zip`

---

### 17. Control Flow ( controlflow )

流量控制扩展。

**用途**: 请求限流、资源控制

**文件名**: `geoserver-{version}-control-flow-plugin.zip`

**配置**: `data_dir/controlflow.properties`

---

### 18. Key Authentication ( authkey )

Key 认证扩展。

**用途**: URL 密钥认证

**文件名**: `geoserver-{version}-authkey-plugin.zip`

---

## 输出格式扩展

| 扩展 | 类型 | 说明 |
|------|------|------|
| GeoPackage | 输出格式 | SQLite |
| DXF | 输出格式 | CAD |
| Excel | 输出格式 | Excel |
| MapML | 输出格式 | Web 地图 |
| NetCDF | 输出格式 | 多维栅格 |
| GRIB | 输入/输出 | 气象 |

## 栅格扩展

| 扩展 | 说明 |
|------|------|
| JP2K | JPEG2000 |
| GRIB | GRIB 格式 |
| NetCDF | NetCDF 多维 |
| image | GDAL 图像 |

---

## 社区模块

社区模块需要从 nightly builds 安装，版本匹配要求更严格。

### 下载源

```
https://build.geoserver.org/geoserver/main/community-latest/
```

### 常用社区模块

| 模块 | 用途 | 文件名 |
|------|------|--------|
| OGC API Features | RESTful WFS | `ogcapi-features` |
| GSR | GeoServer REST | `gsr` |
| Backup/Restore | 备份恢复 | `backup-restore` |
| GeoParquet | Parquet 格式 | `geoparquet` |
| STAC | STAC API | `stac` |
| MBTiles | MBTiles | `mbtiles` |
| S3 BlobStore | AWS S3 | `gwc-s3` |
| Azure BlobStore | Azure | `gwc-azure-blob` |
| JDBCConfig | 数据库配置 | `jdbcconfig` |
| JDBCStore | 数据库存储 | `jdbcstore` |
| OAuth2/OIDC | OAuth 认证 | `oidc` |
| DuckDB | DuckDB | `duckdb` |
| Elasticsearch | ES 存储 | `elasticsearch` |
| MongoDB | MongoDB 存储 | `mongodb` |

---

## 安装方法汇总

### 单个扩展安装

```bash
VERSION="2.28.3"
EXTENSION="vectortiles"

# 下载
wget https://build.geoserver.org/geoserver/$VERSION/release/geoserver-$VERSION-$EXTENSION-plugin.zip

# 解压到 WEB-INF/lib
unzip -o geoserver-$VERSION-$EXTENSION-plugin.zip \
  -d $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/

# 重启
cd $GEOSERVER_HOME/bin
sh shutdown.sh
sh startup.sh
```

### 多个扩展安装

```bash
# 下载所有扩展
VERSION="2.28.3"
EXTENSIONS="vectortiles monitor netcdf grib"

for ext in $EXTENSIONS; do
  wget https://build.geoserver.org/geoserver/$VERSION/release/geoserver-$VERSION-$ext-plugin.zip
  unzip -o geoserver-$VERSION-$ext-plugin.zip \
    -d $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/
done
```

---

## 验证安装

### 方法 1: 管理界面

1. 登录 http://localhost:8080/geoserver
2. 进入 "About & Status" -> "Server Status"
3. 查看 "Extensions" 部分

### 方法 2: REST API

```bash
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json
```

查找包含 `plugin` 的条目

### 方法 3: 服务能力

```bash
# WMS GetCapabilities
curl "http://localhost:8080/geoserver/wms?service=WMS&request=GetCapabilities"

# WFS GetCapabilities
curl "http://localhost:8080/geoserver/wfs?service=WFS&request=GetCapabilities"
```

---

## 卸载扩展

```bash
# 1. 停止 GeoServer
cd $GEOSERVER_HOME/bin
sh shutdown.sh

# 2. 删除扩展 jar 文件
rm $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/geoserver-*-$EXTENSION-plugin.jar

# 3. 重启
sh startup.sh
```

---

## 常见问题

### Q: 扩展安装后无法启动

原因：扩展版本不匹配

解决：下载与 GeoServer 版本完全一致的扩展

### Q: 扩展功能不可用

原因：未重启

解决：重启 GeoServer

### Q: 内存不足

原因：扩展太多

解决：增加 JVM 内存

### Q: 扩展冲突

原因：多个版本

解决：删除旧版本 jar，确保只有一个版本