# GDAL 栅格处理参考

## 目录
- [基础操作](#基础操作)
- [读取栅格](#读取栅格)
- [创建栅格](#创建栅格)
- [波段操作](#波段操作)
- [重采样与投影](#重采样与投影)
- [裁剪](#裁剪)

---

## 基础操作

### 导入与错误处理

```python
from osgeo import gdal
import numpy as np

# 启用异常
gdal.UseExceptions()
```

### 常用常量

```python
from osgeo import gdalconst
gdalconst.GA_ReadOnly   # 只读模式
gdalconst.GA_Update    # 更新模式
gdalconst.GDT_Byte     # 8位无符号
gdalconst.GDT_Float32  # 32位浮点
gdalconst.GDT_Float64  # 64位浮点
```

---

## 读取栅格

### 基本读取

```python
ds = gdal.Open('raster.tif', gdalconst.GA_ReadOnly)

# 获取基本信息
width = ds.RasterXSize      # 列数
height = ds.RasterYSize    # 行数
bands = ds.RasterCount     # 波段数
projection = ds.GetProjection()
geotransform = ds.GetGeoTransform()

# 仿射变换参数: (xmin, x分辨率, 旋转, ymax, 旋转, y分辨率)
xmin, xres, xrot, ymax, yrot, yres = geotransform

# 计算边界
xmax = xmin + width * xres
ymin = ymax + height * yres
```

### 获取波段

```python
band = ds.GetRasterBand(1)

# 波段信息
datatype = band.DataType      # 数据类型
nodata = band.GetNoDataValue()

# 统计信息 (force=True 强制计算)
band.ComputeStatistics(False)
min_val, max_val, mean, std = band.GetStatistics(False)
```

### 读取为数组

```python
# 单波段
array = band.ReadAsArray()

# 多波段
array = ds.ReadAsArray(xoff=0, yoff=0, xsize=width, ysize=height)

# 指定区域读取
array = ds.ReadAsArray(xoff=100, yoff=100, xsize=500, ysize=500)
```

---

## 创建栅格

### 使用 Driver 创建

```python
driver = gdal.GetDriverByName('GTiff')

# 创建选项
options = [
    'COMPRESS=LZW',           # LZW 压缩
    'TILED=YES',             # 分块存储
    'BLOCKXSIZE=256',        # 块宽
    'BLOCKYSIZE=256',        # 块高
    'NUM_THREADS=ALL_CPUS',  # 多线程
]

# 创建数据集
out_ds = driver.Create(
    'output.tif',
    width, height,            # 尺寸
    bands,                   # 波段数
    gdalconst.GDT_Float32,   # 数据类型
    options                 # 选项
)

# 设置投影
out_ds.SetProjection(projection)

# 设置仿射变换
out_ds.SetGeoTransform([xmin, xres, 0, ymax, 0, yres])

# 写入波段
out_band = out_ds.GetRasterBand(1)
out_band.WriteArray(array)

# 设置 NoData
out_band.SetNoDataValue(-9999)

# 关闭写入
out_ds = None
```

---

## 波段操作

### 波段计算

```python
# 读取两个波段
nir_band = ds.GetRasterBand(4)  # 近红外
red_band = ds.GetRasterBand(3)   # 红波段

nir = nir_band.ReadAsArray()
red = red_band.ReadAsArray()

# 计算 NDVI
with np.errstate(divide='ignore', invalid='ignore'):
    ndvi = (nir - red) / (nir + red)
    ndvi = np.where(np.isnan(ndvi), -9999, ndvi)
```

### 波段统计

```python
def get_band_stats(band):
    """获取波段统计"""
    min_val, max_val, mean, std = band.GetStatistics(True)
    return {
        'min': min_val,
        'max': max_val,
        'mean': mean,
        'std': std,
        'nodata': band.GetNoDataValue()
    }
```

---

## 重采样与投影

### 使用 Warp 重采样

```python
gdal.Warp(
    'resampled.tif',
    'input.tif',
    xRes=30,              # 输出分辨率
    yRes=30,
    resampling=gdal.GRA_Bilinear
)
```

### 投影转换

```python
from osgeo import osr

# 目标 SRS
dst_srs = osr.SpatialReference()
dst_srs.ImportFromEPSG(4326)
dst_srs = dst_srs.ExportToWkt()

# 投影转换
gdal.Warp(
    'projected.tif',
    'input.tif',
    dstSRS=dst_srs,
    resampling=gdal.GRA_Cubic,
    cutlineMergeBand=1
)
```

---

## 裁剪

### 按边界框裁剪

```python
# 定义裁剪范围 (xmin, ymin, xmax, ymax)
cutline = [100000, 200000, 150000, 250000]

gdal.Warp(
    'clipped.tif',
    'input.tif',
    outputBounds=cutline
)
```

### 按 Shapefile 裁剪

```python
gdal.Warp(
    'clipped.tif',
    'input.tif',
    cutlineDSName='boundary.shp',
    cutlineLayer='boundary',
    cropToCutline=True
)
```

### 按多边形裁剪

```python
from osgeo import ogr

# 打开裁剪多边形
clip_ds = ogr.Open('clip.shp')
clip_layer = clip_ds.GetLayer(0)
extent = clip_layer.GetExtent()

gdal.Warp(
    'clipped.tif',
    'input.tif',
    outputBounds=list(extent)
)
```