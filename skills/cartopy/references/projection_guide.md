# 投影选用指南

## 常用投影分类

### 1. 全球投影

| 投影 | 用途 | 特点 | 代码 |
|------|------|------|------|
| PlateCarree | 基础 | 最简单，经纬度网格 | `ccrs.PlateCarree()` |
| Mercator | 航海/导航 | 等角，纬度限制 | `ccrs.Mercator()` |
| Miller | 通用 | 视觉美观，纬度限制小 | `ccrs.Miller()` |
| Mollweide | 统计 | 等面积，全球展示 | `ccrs.Mollweide()` |
| Robinson | 通用 | 折中方案，视觉美观 | `ccrs.Robinson()` |
| EqualEarth | 统计 | 等面积，视觉美观 | `ccrs.EqualEarth()` |
| Orthographic | 3D 视图 | 球形外观 | `ccrs.Orthographic()` |
| Hammer | 统计 | 等面积 | `ccrs.Hammer()` |

### 2. 区域投影

| 投影 | 适用区域 | 特点 |
|------|----------|------|
| LambertConformal | 中纬度区域 | 等角，保持形状 |
| AlbersEqualArea | 美国/区域 | 等面积 |
| AzimuthalEquidistant | 极地/区域 | 等距 |
| Stereographic | 半球/极地 | 等角 |

### 3. 专业投影

| 投影 | 用途 | 特点 |
|------|------|------|
| UTM | 本地区域 | 坐标系统一 |
| EPSG | 自定义 | 支持 EPSG 代码 |
| OSGB | 英国 | 英国坐标系 |
| EuroPP | 欧洲 | UTM Zone 32 |

## 投影选择原则

### 按用途选择

```
科学论文 → Mollweide, Robinson, EqualEarth
气象业务 → LambertConformal, PlateCarree
航海图 → Mercator
大圆航线 → Orthographic
统计图表 → Mollweide, Hammer
```

### 按区域选择

```
中纬度大区域 → LambertConformal
高纬度/极地 → Polar Stereographic
赤道区域 → Mercator
美国本土 → AlbersEqualArea
欧洲 → LambertConformal 或 EuroPP
中国 → LambertConformal (central_lon=105)
```

### 参数设置

```python
# Lambert 等角投影 - 中国
proj = ccrs.LambertConformal(
    central_longitude=105,    # 中央经线
    central_latitude=35,      # 中央纬度
    standard_parallels=(25, 47)  # 标准纬线
)

# Albers 等面积投影 - 美国
proj = ccrs.AlbersEqualArea(
    central_longitude=-96,
    central_latitude=23,
    standard_parallels=(29.5, 45.5)
)

# UTM 投影
proj = ccrs.UTM(zone=50, southern_hemisphere=False)

# EPSG 投影
proj = ccrs.epsg(4326)   # WGS84
proj = ccrs.epsg(3857)   # Web Mercator
proj = ccrs.epsg(32650)  # UTM Zone 50N
```

## 投影参数说明

### central_longitude

- 投影中心经度
- 影响地图的东西显示范围

### central_latitude

- 投影中心纬度
- 影响地图的中心位置

### standard_parallels

- 标准纬线，投影变形最小的位置
- 通常设置在区域的中部

### false_easting / false_northing

- 坐标原点偏移（米）
- 用于避免负坐标

## 投影变换

### transform 参数选择

```python
# 原始数据坐标系统
transform = ccrs.Geodetic()       # 真实球面坐标
transform = ccrs.PlateCarree()    # 等经纬度
transform = ccrs.PlateCarree(central_longitude=180)

# 投影坐标
transform = ccrs.Mercator()
transform = ccrs.UTM(zone=50)
```

### 投影转换

```python
import pyproj

# 创建转换器
transformer = pyproj.Transformer.from_crs(
    "EPSG:4326",  # WGS84
    "EPSG:3857",  # Web Mercator
    always_xy=True
)

# 转换坐标
x, y = transformer.transform(lon, lat)
```

## 常见问题

### 日期变更线问题

```python
# 处理跨越日期变更线的数据
import cartopy.util as cutil
lon_cyclic, data_cyclic = cutil.add_cyclic_point(lon, data, axis=1)
```

### 极点问题

```python
# 对于 Polar 投影，设置裁剪
from cartopy.crs import PolarStereo

proj = PolarStereo(
    central_longitude=-90,
    globe=ccrs.Globe(semimajor_axis=6378137.0)
)
ax = plt.axes(projection=proj)
ax.set_extent([-180, 180, -90, -30], crs=ccrs.PlateCarree())
```

### 性能优化

```bash
# 设置环境变量加速
export PYPROJ_GLOBAL_CONTEXT=ON
```

## 投影列表

完整投影列表请参考: https://cartopy.readthedocs.io/stable/reference/projections.html
