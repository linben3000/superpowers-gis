# GDAL NumPy 集成参考

## 目录
- [基础操作](#基础操作)
- [读取为数组](#读取为数组)
- [数组写入栅格](#数组写入栅格)
- [栅格计算](#栅格计算)
- [掩膜处理](#掩膜处理)

---

## 基础操作

```python
import numpy as np
from osgeo import gdal
from osgeo import gdal_array
```

---

## 读取为数组

### 单波段读取

```python
ds = gdal.Open('raster.tif')
band = ds.GetRasterBand(1)

# 读取为数组
array = band.ReadAsArray()

# 获取形状
print(array.shape)  # (height, width)
```

### 多波段读取

```python
ds = gdal.Open('raster.tif')

# 读取所有波段
array = ds.ReadAsArray()
# shape: (bands, height, width)

# 读取指定波段
nir = ds.GetRasterBand(4).ReadAsArray()
red = ds.GetRasterBand(3).ReadAsArray()
```

### 指定区域读取

```python
# 从 (xoff, yoff) 读取 500x500 区域
array = band.ReadAsArray(xoff=100, yoff=100, xsize=500, ysize=500)
```

---

## 数组写入栅格

### 基本写入

```python
from osgeo import gdal
import numpy as np

# 创建数组 (height, width)
height, width = array.shape

driver = gdal.GetDriverByName('GTiff')
ds = driver.Create('output.tif', width, height, 1, gdal.GDT_Float32)

ds.SetGeoTransform([xmin, xres, 0, ymax, 0, yres])
ds.SetProjection(projection)

band = ds.GetRasterBand(1)
band.WriteArray(array)
band.SetNoDataValue(-9999)

ds = None
```

### 批量写入多波段

```python
# array shape: (bands, height, width)
driver = gdal.GetDriverByName('GTiff')
ds = driver.Create('output.tif', width, height, bands, gdal.GDT_Float32)

for i in range(bands):
    band = ds.GetRasterBand(i + 1)
    band.WriteArray(array[i])

ds = None
```

---

## 栅格计算

### NDVI 计算

```python
def calc_ndvi(nir, red):
    """计算 NDVI"""
    with np.errstate(divide='ignore', invalid='ignore'):
        ndvi = (nir - red) / (nir + red)
        ndvi = np.where(np.isnan(ndvi), -9999, ndvi)
    return ndvi

nir = ds.GetRasterBand(4).ReadAsArray()
red = ds.GetRasterBand(3).ReadAsArray()
ndvi = calc_ndvi(nir, red)
```

### 多波段算术运算

```python
# 归一化
def normalize(array, nodata=-9999):
    mask = array == nodata
    normalized = (array - array.min()) / (array.max() - array.min())
    normalized = np.where(mask, nodata, normalized)
    return normalized

# 条件运算
output = np.where(condition, true_value, false_value)
```

### 使用 gdal_calc.py

```bash
gdal_calc.py -A input.tif --outfile=result.tif --calc="A*2+1"
gdal_calc.py -A band1.tif -B band2.tif --outfile=result.tif --calc="A+B"
```

---

## 掩膜处理

### 创建和使用掩膜

```python
# 创建 nodata 掩膜
nodata = band.GetNoDataValue()
mask = array != nodata

# 应用掩膜
valid_data = np.where(mask, array, np.nan)

# 统计有效值
valid_count = np.count_nonzero(mask)
valid_mean = np.nanmean(valid_data)
```

### 按掩膜栅格裁剪

```python
mask_ds = gdal.Open('mask.tif')
mask_band = mask_ds.GetRasterBand(1)
mask_array = mask_band.ReadAsArray()

# 保留 mask > 0 的区域
result = np.where(mask_array > 0, data_array, np.nan)
```

---

## 类型转换

```python
# 数组类型转换
array_float32 = array.astype(np.float32)
array_uint8 = (array * 255).astype(np.uint8)

# GDAL 数据类型对应
gdal.GDT_Byte    -> np.uint8
gdal.GDT_Int16   -> np.int16
gdal.GDT_Int32   -> np.int32
gdal.GDT_Float32 -> np.float32
gdal.GDT_Float64 -> np.float64
```

---

## 效率优化

### 读取大文件

```python
# 分块读取
block_size = band.GetBlockSize()
xblock, yblock = block_size[0], block_size[1]

for y in range(0, height, yblock):
    for x in range(0, width, xblock):
        xsize = min(xblock, width - x)
        ysize = min(yblock, height - y)
        block = band.ReadAsArray(x, y, xsize, ysize)
        # 处理 block
```

### 使用掩膜数据集

```python
mask_band = ds.GetMaskBand()
mask_flags = mask_band.GetMaskFlags()
# gdal.GMF_ALL_VALID  - 所有值有效
# gdal.GMF_ALPHA      - 包含 Alpha 通道
# gdal.GMF_NODATA     - 有明确 nodata 值
```