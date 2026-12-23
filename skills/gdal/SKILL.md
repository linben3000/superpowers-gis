---
name: gdal
description: GDAL/OGR Python 地理空间数据处理技能，用于读写、转换和分析栅格与矢量地理空间数据，包括 DEM 处理、等高线生成、影像合并、属性统计分析、空间连接等。适用于 GeoTIFF、Shapefile、GeoJSON 等格式。
---

# GDAL 地理空间数据处理技能

本技能提供 GDAL/OGR Python 绑定的完整工作流支持。

## 快速开始

### 导入 GDAL 模块

```python
from osgeo import gdal      # 栅格处理
from osgeo import ogr       # 矢量处理
from osgeo import osr       # 坐标系处理
from osgeo import gdal_array  # NumPy 集成
from osgeo import gdalconst   # 常量
```

### 错误处理

```python
# 启用 Python 异常
from osgeo import gdal
gdal.UseExceptions()

# 启用 OGR 异常
from osgeo import ogr
ogr.UseExceptions()
```

## 核心工作流

### 1. 栅格处理 (Raster)

详情见 `references/raster.md`

- **读取栅格**: `gdal.Open()` → 获取波段、元数据、仿射变换
- **创建栅格**: `Driver.Create()` → 设置投影、nodata、压缩
- **重采样**: `gdal.Warp()` → 缩放、投影转换
- **裁剪**: 按边界框或 Shapefile 裁剪栅格

### 2. 矢量处理 (OGR)

详情见 `references/vector.md`

- **读取/写入**: 打开 Shapefile/GeoJSON，遍历要素
- **几何运算**: Buffer、Intersection、Union、Difference
- **空间查询**: 空间过滤器、SQL 查询
- **属性操作**: 字段增删改、属性统计

### 3. 坐标系处理

详情见 `references/coordinate.md`

```python
# 读取 EPSG
srs = osr.SpatialReference()
srs.ImportFromEPSG(4326)

# EPSG 转 WKT
srs.ExportToWkt()

# 坐标转换
transform = osr.CoordinateTransformation(src_srs, dst_srs)
(x, y, z) = transform.TransformPoint(lon, lat)
```

### 4. NumPy 集成

详情见 `references/numpy.md`

```python
# 读取为 NumPy 数组
array = band.ReadAsArray()

# 写入数组
band.WriteArray(numpy_array)

# 栅格计算 (如 NDVI)
nir = nir_band.ReadAsArray()
red = red_band.ReadAsArray()
ndvi = (nir - red) / (nir + red)
```

### 5. DEM 处理

详情见 `references/dem.md`

- **等高线生成**: `gdal.ContourGenerate()` 或 `gdal.raster.contour`
- **DEM 填补**: `gdal.raster.fill_nodata`
- **坡度计算**: `gdal.DEMProcessing()` → slope
- **坡向计算**: `gdal.DEMProcessing()` → aspect

### 6. 影像合并

- **简单合并**: `gdal.Merge()` → 合并多个同投影栅格
- **高级镶嵌**: `gdal.Warp()` → 支持投影转换、羽化边缘

## 实用脚本

技能包含 22 个预封装脚本，位置: `references/scripts/`

### 栅格脚本
| 脚本 | 功能 |
|------|------|
| `raster_info.py` | 获取栅格元信息 (投影/分辨率/波段) |
| `reproject_raster.py` | 批量重投影 |
| `clip_raster_by_extent.py` | 按边界框裁剪 |
| `clip_raster_by_shp.py` | 按矢量裁剪 |
| `ndvi_calc.py` | 计算 NDVI |
| `merge_rasters.py` | 合并栅格 |
| `mosaic_tiles.py` | 高级瓦片镶嵌 |
| `dem_slope.py` | 计算坡度 |
| `dem_aspect.py` | 计算坡向 |
| `generate_contour.py` | 生成等高线 |
| `fill_nodata.py` | 填补 DEM 空值 |

### 矢量脚本
| 脚本 | 功能 |
|------|------|
| `vector_info.py` | 获取矢量元信息 |
| `ogr_convert.py` | 格式转换 |
| `buffer_points.py` | 点要素缓冲 |
| `dissolve.py` | 要素合并 (Dissolve) |
| `spatial_join.py` | 空间连接 |
| `attribute_stats.py` | 属性统计分析 |
| `geometry_repair.py` | 几何修复 |
| `line_smooth.py` | 线要素平滑 |
| `simplify_geometry.py` | 几何简化 |
| `merge_layers.py` | 图层合并 |

## 使用脚本示例

```python
# 使用预封装脚本
import sys
sys.path.insert(0, 'references/scripts')
from raster_info import get_raster_info

info = get_raster_info('dem.tif')
print(f"Projection: {info['projection']}")
print(f"Resolution: {info['resolution']}")
```

## 测试用例

### 用例 1: DEM → 等高线
1. 读取 DEM 文件
2. 使用 `generate_contour.py` 生成 10m 间隔等高线
3. 验证输出包含 ELEV 属性字段

### 用例 2: 影像合并
1. 读取多个瓦片文件
2. 使用 `mosaic_tiles.py` 统一 EPSG:4326 投影
3. 镶嵌输出为单文件

### 用例 3: 矢量分析工作流
1. 读取 Shapefile
2. 使用 `spatial_join.py` 进行空间连接
3. 使用 `attribute_stats.py` 分组统计
4. 使用 `dissolve.py` 按字段合并
5. 输出为 GeoJSON

## 常见问题

**Q: 安装 GDAL Python 失败？**
```bash
# Windows
pip install GDAL==3.8.0  # 版本需匹配系统 GDAL

# 或使用 conda
conda install -c conda-forge gdal
```

**Q: 如何处理 NoData 值？**
```python
band = ds.GetRasterBand(1)
nodata = band.GetNoDataValue()
mask = (array == nodata)
array = numpy.where(mask, numpy.nan, array)
```

**Q: 如何批量处理？**
```python
import glob
files = glob.glob('*.tif')
for f in files:
    ds = gdal.Open(f)
    # 处理逻辑
```
