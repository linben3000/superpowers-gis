# GDAL 矢量处理参考 (OGR)

## 目录
- [基础操作](#基础操作)
- [读取矢量](#读取矢量)
- [写入矢量](#写入矢量)
- [几何操作](#几何操作)
- [空间查询](#空间查询)
- [属性操作](#属性操作)

---

## 基础操作

```python
from osgeo import ogr
import json

ogr.UseExceptions()
```

---

## 读取矢量

### 基本读取

```python
ds = ogr.Open('input.shp')

# 获取图层
layer = ds.GetLayer()

# 图层信息
name = layer.GetName()
feature_count = layer.GetFeatureCount()
extent = layer.GetExtent()  # (xmin, xmax, ymin, ymax)

# 几何类型
layer_def = layer.GetLayerDefn()
geom_type = layer_def.GetGeomType()  # ogr.wkbPolygon 等
```

### 遍历要素

```python
layer = ds.GetLayer()

for feature in layer:
    # 获取几何
    geom = feature.GetGeometryRef()
    geom_type = geom.GetGeometryName()
    
    # 获取坐标
    if geom_type == 'POINT':
        x = geom.GetX()
        y = geom.GetY()
    
    # 获取属性
    for i in range(layer_def.GetFieldCount()):
        field_name = layer_def.GetFieldDefn(i).GetName()
        value = feature.GetField(field_name)
    
    # 获取所有属性为字典
    attrs = feature.items()
```

### 按属性过滤

```python
layer = ds.GetLayer()

# 简单过滤
layer.SetAttributeFilter("population > 100000")

# 清空过滤
layer.SetAttributeFilter(None)
```

### 按空间过滤

```python
# 创建点几何作为过滤条件
from osgeo import ogr

point = ogr.Geometry(ogr.wkbPoint)
point.AddPoint(lon, lat)

layer.SetSpatialFilter(point)

# 使用边界框过滤
layer.SetSpatialFilterRect(xmin, ymin, xmax, ymax)
```

---

## 写入矢量

### 创建新 Shapefile

```python
driver = ogr.GetDriverByName('ESRI Shapefile')

# 创建数据源
ds = driver.CreateDataSource('output.shp')

# 创建图层
srs = osr.SpatialReference()
srs.ImportFromEPSG(4326)

layer = ds.CreateLayer(
    'output',
    srs,
    ogr.wkbPolygon  # 几何类型: wkbPoint/wkbLineString/wkbPolygon
)

# 定义字段
field_name = ogr.FieldDefn('name', ogr.OFTString)
field_name.SetWidth(254)
layer.CreateField(field_name)

field_area = ogr.FieldDefn('area', ogr.OFTReal)
layer.CreateField(field_area)

# 创建要素
feature_defn = layer.GetLayerDefn()
feature = ogr.Feature(feature_defn)

# 设置几何
ring = ogr.Geometry(ogr.wkbLinearRing)
ring.AddPoint(x1, y1)
ring.AddPoint(x2, y2)
ring.AddPoint(x3, y3)
ring.AddPoint(x1, y1)  # 闭合

polygon = ogr.Geometry(ogr.wkbPolygon)
polygon.AddGeometry(ring)

feature.SetGeometry(polygon)

# 设置属性
feature.SetField('name', 'Polygon1')
feature.SetField('area', 1000.5)

# 写入
layer.CreateFeature(feature)

# 关闭
ds = None
```

### 写入 GeoJSON

```python
driver = ogr.GetDriverByName('GeoJSON')
ds = driver.CreateDataSource('output.geojson')

layer = ds.CreateLayer('output', srs, ogr.wkbPolygon)
# ... 添加字段和要素

ds = None
```

---

## 几何操作

### 常用几何方法

```python
geom = feature.GetGeometryRef()

# 基本属性
geom_type = geom.GetGeometryType()
geom_name = geom.GetGeometryName()

# 坐标
envelope = geom.GetEnvelope()  # (xmin, xmax, ymin, ymax)

# 面积 (仅 Polygon)
area = geom.GetArea()

# 长度 (仅 LineString)
length = geom.Length()

# 质心
centroid = geom.Centroid()
```

### 几何运算

```python
geom1 = feature1.GetGeometryRef()
geom2 = feature2.GetGeometryRef()

# Buffer (缓冲)
buffered = geom1.Buffer(distance)

# Intersection (相交)
intersection = geom1.Intersection(geom2)

# Union (合并)
union = geom1.Union(geom2)

# Difference (差集)
difference = geom1.Difference(geom2)

# Symmetric Difference (对称差)
sym_diff = geom1.SymmetricDifference(geom2)

# Contains (包含)
contains = geom1.Contains(geom2)

# Intersects (相交)
intersects = geom1.Intersects(geom2)

# Overlaps (重叠)
overlaps = geom1.Overlaps(geom2)

# Within (在内部)
within = geom1.Within(geom2)
```

### 创建几何

```python
# 点
point = ogr.Geometry(ogr.wkbPoint)
point.AddPoint(lon, lat)

# 线
line = ogr.Geometry(ogr.wkbLineString)
line.AddPoint(x1, y1)
line.AddPoint(x2, y2)

# 面
ring = ogr.Geometry(ogr.wkbLinearRing)
ring.AddPoint(x1, y1)
ring.AddPoint(x2, y2)
ring.AddPoint(x3, y3)
ring.AddPoint(x1, y1)

polygon = ogr.Geometry(ogr.wkbPolygon)
polygon.AddGeometry(ring)
```

---

## 空间查询

### SQL 查询

```python
# 执行 SQL
result_layer = ds.ExecuteSQL(
    "SELECT name, SUM(area) as total_area FROM layer GROUP BY name"
)

for feature in result_layer:
    name = feature.GetField('name')
    total = feature.GetField('total_area')

ds.ReleaseResultSet(result_layer)
```

### 空间连接

```python
# 点面连接 - 计算每个点落在哪个面内
point_layer = ds.GetLayerByName('points')
polygon_layer = ds.GetLayerByName('polygons')

for point_feat in point_layer:
    point_geom = point_feat.GetGeometryRef()
    polygon_layer.SetSpatialFilter(point_geom)
    
    for poly_feat in polygon_layer:
        # 点在面内
        print(poly_feat.GetField('name'))
```

---

## 属性操作

### 字段类型

```python
ogr.OFTInteger      # 整数
ogr.OFTReal         # 浮点
ogr.OFTString       # 字符串
ogr.OFTDate         # 日期
ogr.OFTDateTime     # 日期时间
```

### 创建字段

```python
field_defn = ogr.FieldDefn('new_field', ogr.OFTString)
field_defn.SetWidth(100)
field_defn.SetPrecision(2)

layer.CreateField(field_defn)
```

### 更新字段值

```python
layer.StartTransaction()

for feature in layer:
    # 计算新值
    area = feature.GetGeometryRef().GetArea()
    feature.SetField('area', area)
    
    layer.SetFeature(feature)

layer.CommitTransaction()
```