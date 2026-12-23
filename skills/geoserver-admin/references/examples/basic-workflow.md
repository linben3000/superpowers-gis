# 基本工作流示例

## 完整示例：上传 Shapefile 并发布图层

### 步骤 1: 准备数据

将 Shapefile 的所有文件 (.shp, .shx, .dbf, .prj, .cpg) 打包成 zip 文件：

```
landuse.zip
├── landuse.shp
├── landuse.shx
├── landuse.dbf
├── landuse.prj
└── landuse.cpg
```

### 步骤 2: 连接并创建工作区

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 检查连接
version = gs.get_version()
print(f"GeoServer 版本: {version}")

# 创建工作区
gs.create_workspace(body={"workspace": {"name": "demo"}})
print("工作区 'demo' 已创建")
```

### 步骤 3: 上传 Shapefile 并发布图层

```python
# 上传 Shapefile - 自动创建数据存储和发布图层
result = gs.upload_shapefile(
    path="landuse.zip",
    workspace="demo",
    store="landuse",
    update=True  # 如果已存在则更新
)
print(f"上传结果: {result}")

# 验证图层
layers = gs.get_layers(workspace="demo", store="landuse")
print(f"图层列表: {layers}")
```

### 步骤 4: 设置样式

```python
# 获取可用样式
styles = gs.get_styles(workspace="demo")
print(f"可用样式: {styles}")

# 设置默认样式
gs.set_default_style(
    style="polygon",
    layer="landuse",
    workspace="demo",
    store="landuse"
)
print("样式已设置")
```

### 步骤 5: 验证发布

```python
# 获取图层信息
layer = gs.get_layer("landuse", workspace="demo", store="landuse")
print(f"图层信息: {layer}")

# 获取图层发布 URL
url = f"{gs.service_url}/demo/landuse/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=demo:landuse"
print(f"WFS URL: {url}")
```

## 完整示例：上传 GeoTIFF

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 1. 创建工作区
gs.create_workspace(body={"workspace": {"name": "raster_ws"}})

# 2. 上传 GeoTIFF
gs.upload_coverage_store(
    file="elevation.tif",
    workspace="raster_ws",
    name="elevation",
    format="geotiff",
    update_bbox=True  # 自动计算边界
)
print("GeoTIFF 已上传")

# 3. 验证
layers = gs.get_layers(workspace="raster_ws", store="elevation")
print(f"栅格图层: {layers}")
```

## 完整示例：上传 SLD 样式

### 准备 SLD 文件

```xml
<?xml version="1.0" encoding="UTF-8"?>
<sld:StyledLayerDescriptor xmlns:sld="http://www.opengis.net/sld"
                       version="1.0.0">
  <sld:NamedLayer>
    <sld:Name>landuse</sld:Name>
    <sld:UserStyle>
      <sld:Name>landuse_style</sld:Name>
      <sld:FeatureTypeStyle>
        <sld:Rule>
          <sld:PolygonSymbolizer>
            <sld:Fill>
              <sld:CssParameter name="fill">#cc9950</sld:CssParameter>
            </sld:Fill>
          </sld:PolygonSymbolizer>
        </sld:Rule>
      </sld:FeatureTypeStyle>
    </sld:UserStyle>
  </sld:NamedLayer>
</sld:StyledLayerDescriptor>
```

### 上传样式

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 上传样式
gs.upload_style(
    style="landuse.sld",
    workspace="demo",
    style_name="landuse_style"
)
print("样式已上传")

# 设置为默认样式
gs.set_default_style(
    style="landuse_style",
    layer="landuse",
    workspace="demo",
    store="landuse"
)
print("样式已应用到图层")
```

## 清理示例

```python
from geoserver import GeoServer

gs = GeoServer(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 删除图层
gs.delete_layer(
    layer_name="landuse",
    workspace="demo",
    store="landuse"
)

# 删除数据存储
gs.delete_datastore(
    store="landuse",
    workspace="demo",
    recurse=True  # 同时删除关联图层
)

# 删除工作区
gs.delete_workspace(
    workspace="demo",
    recurse=True  # 同时删除所有关联资源
)
```