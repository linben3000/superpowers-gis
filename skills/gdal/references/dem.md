# GDAL DEM 处理参考

## 目录
- [等高线生成](#等高线生成)
- [DEM 填补](#dem-填补)
- [坡度计算](#坡度计算)
- [坡向计算](#坡向计算)
- [山体阴影](#山体阴影)
- [可视域分析](#可视域分析)

---

## 等高线生成

### 使用 Python API

```python
from osgeo import gdal
import os

ds = gdal.Open('dem.tif')
band = ds.GetRasterBand(1)

# 创建输出 Shapefile
shp_driver = ogr.GetDriverByName('ESRI Shapefile')
shp_ds = shp_driver.CreateDataSource('contour.shp')

# 创建图层
srs = osr.SpatialReference()
srs.ImportFromWkt(ds.GetProjection())
layer = shp_ds.CreateLayer('contour', srs, ogr.wkbLineString)

# 创建高程字段
field = ogr.FieldDefn('ELEV', ogr.OFTReal)
layer.CreateField(field)

# 生成等高线
# ContourGenerate(band, offset, interval, base_val, fixed_base, fixed_interval, layer, idx, useZ)
gdal.ContourGenerate(band, 0, 10, 0, 0, 0, layer, 0, 1)

shp_ds = None
```

### 使用算法

```python
ds = gdal.Open('dem.tif')

result = gdal.DEMProcessing(
    'contour.shp',
    ds,
    'contour',
    format='ESRI Shapefile',
    level=10  # 等高线间隔
)
```

### 参数说明

| 参数 | 说明 |
|------|------|
| offset | 起始高程偏移 |
| interval | 等高线间隔 |
| level | 间隔 (算法方式) |

---

## DEM 填补

### 使用 fill_nodata

```python
ds = gdal.Open('dem.tif')

# 填补空洞
filled = gdal.DEMProcessing(
    'dem_filled.tif',
    ds,
    'fill',
    maxDistance=50,    # 最大插值距离
    smoothingIterations=3
)
```

### 手动填补

```python
import numpy as np
from scipy import interpolate

ds = gdal.Open('dem.tif')
band = ds.GetRasterBand(1)
array = band.ReadAsArray()

nodata = band.GetNoDataValue()

# 找到有效点和空洞
valid_mask = array != nodata
invalid_mask = ~valid_mask

# 获取有效点坐标
y_coords, x_coords = np.where(valid_mask)
z_values = array[valid_mask]

# 插值
if len(z_values) > 0:
    interp_func = interpolate.interp2d(x_coords, y_coords, z_values)
    
    # 填补
    y_inv, x_inv = np.where(invalid_mask)
    if len(x_inv) > 0:
        array[invalid_mask] = interp_func(x_inv, y_inv)
```

---

## 坡度计算

### 基本用法

```python
ds = gdal.Open('dem.tif')

slope = gdal.DEMProcessing(
    'slope.tif',
    ds,
    'slope',
    format='GTiff',
    slopeFormat='degree',  # 'degree' 或 'percent'
    band=1
)
```

### 参数

| 参数 | 说明 |
|------|------|
| slopeFormat | 'degree' (度) 或 'percent' (百分比) |
| band | 波段号 |

### 手动计算

```python
import numpy as np

def calc_slope(dem_array, cell_size, nodata=-9999):
    """计算坡度 (度)"""
    # 计算梯度
    dx = np.gradient(dem_array, cell_size, axis=1)
    dy = np.gradient(dem_array, cell_size, axis=0)
    
    # 计算坡度
    slope = np.arctan(np.sqrt(dx**2 + dy**2)) * 180 / np.pi
    
    # 处理 nodata
    slope[dem_array == nodata] = nodata
    
    return slope
```

---

## 坡向计算

### 基本用法

```python
ds = gdal.Open('dem.tif')

aspect = gdal.DEMProcessing(
    'aspect.tif',
    ds,
    'aspect',
    format='GTiff'
)
```

### 手动计算

```python
import numpy as np

def calc_aspect(dem_array, cell_size, nodata=-9999):
    """计算坡向 (0-360 度, 北为 0)"""
    # 计算梯度
    dx = np.gradient(dem_array, cell_size, axis=1)
    dy = np.gradient(dem_array, cell_size, axis=0)
    
    # 计算坡向
    aspect = np.arctan2(dy, -dx) * 180 / np.pi
    
    # 转换到 0-360
    aspect = np.where(aspect < 0, aspect + 360, aspect)
    aspect = np.where(aspect == 360, 0, aspect)
    
    # 处理 nodata 和平面
    aspect[(dem_array == nodata) | (dx**2 + dy**2 == 0)] = nodata
    
    return aspect
```

---

## 山体阴影

### 生成山体阴影

```python
ds = gdal.Open('dem.tif')

hillshade = gdal.DEMProcessing(
    'hillshade.tif',
    ds,
    'hillshade',
    format='GTiff',
    azimuth=315,      # 太阳方位角 (315 = 西北)
    altitude=45        # 太阳高度角
)
```

### 参数

| 参数 | 说明 | 默��值 |
|------|------|-------|
| azimuth | 太阳方位角 (0-360) | 315 |
| altitude | 太阳高度角 (0-90) | 45 |

---

## 可视域分析

### 生成可视域

```python
ds = gdal.Open('dem.tif')

# 观察点
observers = [(lon, lat, 100), ]  # (x, y, 高度)

for obs in observers:
    result = gdal.DEMProcessing(
        f'viewshed_{idx}.tif',
        ds,
        'viewshed',
        format='GTiff',
        observerX=obs[0],
        observerY=obs[1],
        observerHeight=obs[2],
        targetHeight=50,
        curvature='CURVATURE'
    )
```

### 参数

| 参数 | 说明 |
|------|------|
| observerX/Y | 观察点坐标 |
| observerHeight | 观察点高度 |
| targetHeight | 目标高度 |
| curvature | 是否考虑地球曲率 |

---

## 常用工作流

### DEM 预处理

```python
def prepare_dem(dem_path, output_path, target_srs='EPSG:4326'):
    """预处理 DEM"""
    ds = gdal.Open(dem_path)
    
    # 投影转换
    if target_srs:
        ds = gdal.Warp(
            output_path,
            ds,
            dstSRS=target_srs,
            resampling='cubic'
        )
    
    # 填补空洞
    filled = gdal.DEMProcessing(
        output_path,
        ds,
        'fill',
        maxDistance=50
    )
    
    return filled
```