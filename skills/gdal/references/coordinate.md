# GDAL 坐标系处理参考

## 目录
- [基础操作](#基础操作)
- [EPSG 处理](#epsg-处理)
- [投影转换](#投影转换)
- [常用坐标系代码](#常用坐标系代码)

---

## 基础操作

```python
from osgeo import osr

osr.UseExceptions()
```

---

## EPSG 处理

### 从 EPSG 导入

```python
# WGS84 经纬度
srs = osr.SpatialReference()
srs.ImportFromEPSG(4326)

# Web Mercator
srs.ImportFromEPSG(3857)

# CGCS2000
srs.ImportFromEPSG(4490)

# 国家-2000
srs.ImportFromEPSG(4491)
```

### EPSG 代码获取

```python
# 获取 EPSG
code = srs.GetAttrValue('AUTHORITY', 1)
# code = '4326'
```

### 从 WKT 导入

```python
wkt = ds.GetProjection()
srs = osr.SpatialReference()
srs.ImportFromWkt(wkt)
```

### 从 Proj 字符串导入

```python
proj_str = '+proj=longlat +datum=WGS84 +no_defs'
srs.ImportFromProj(proj_str)
```

### 导出

```python
# 导出为 WKT
wkt = srs.ExportToWkt()

# 导出为 Proj
proj = srs.ExportToProj4()

# 导出为 ESRI
esri = srs.ExportToESRI()

# 导出为 ISO
iso = srs.ExportToISO()
```

---

## 投影转换

### 创建转换对象

```python
# 源坐标系
src_srs = osr.SpatialReference()
src_srs.ImportFromEPSG(4326)

# 目标坐标系
dst_srs = osr.SpatialReference()
dst_srs.ImportFromEPSG(3857)

# 创建转换
transform = osr.CoordinateTransformation(src_srs, dst_srs)

# 转换点
x, y, z = transform.TransformPoint(lon, lat, 0)

# 转换多个点
points = [(lon1, lat1), (lon2, lat2)]
for p in points:
    x, y, z = transform.TransformPoint(p[0], p[1])
```

### 使用 Warp 自动转换

```python
gdal.Warp(
    'output.tif',
    'input.tif',
    dstSRS='EPSG:4326'
)
```

---

## 常用坐标系代码

| 代码 | 名称 |
|------|------|
| 4326 | WGS84 经纬度 |
| 3857 | Web Mercator (Pseudo) |
| 4490 | CGCS2000 |
| 4491 | China Geodetic Coordinate System 2000 |
| 4214 | Beijing 1954 |
| 2433 | Beijing 1954 / 3-degree Gauss-Kruger zone 25 |
| 4524 | Beijing 1954 / 3-degree Gauss-Kruger zone 25N |
| 4549 | CGCS2000 / 3-degree Gauss-Kruger zone 39N |
| 102100 | ArcGIS Online / Web Mercator Auxiliary Sphere |

---

## 判断坐标系类型

```python
srs = osr.SpatialReference()
srs.ImportFromWkt(wkt)

is_geographic = srs.IsGeographic()  # 经纬度
is_projected = srs.IsProjected()     # 投影坐标系
is_local = srs.IsLocal()            # 本地坐标系

# 获取单位
unit = srs.GetAttrValue('UNIT', 0)  # 'degree' 或 'Meter'
```

---

## 处理无 SRS 数据

```python
# 为数据源设置 SRS
ds = gdal.Open('no_srs.tif')

srs = osr.SpatialReference()
srs.ImportFromEPSG(4326)
ds.SetProjection(srs.ExportToWkt())

# 或从同名 .prj 文件读取
with open('file.prj', 'r') as f:
    srs.ImportFromWkt(f.read())
ds.SetProjection(srs.ExportToWkt())
```