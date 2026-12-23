---
name: cartopy
description: 使用 cartopy 进行地理空间数据可视化和地图制作。包括基础地图创建、多种投影（PlateCarree, Mollweide, Mercator, LambertConformal, UTM, EPSG 等）、地理特征（海岸线、国界、河流、湖泊）、数据可视化（散点、连线、等值线图、矢量场）、坐标转换、样式设置（配色、边框、网格、colorbar）、以及专业配色主题。适用于气象/气候数据可视化、GIS 应用、地理数据分析、学术论文图表制作等场景。当用户提到地图制作、地理可视化、地图投影、cartopy、coastline、geospatial、GIS 时使用此技能。
---

# Cartopy 技能指南

Cartopy 是英国气象局开发的 Python 地理空间数据处理和地图制作库，基于 Matplotlib 构建，支持 30+ 种地图投影。

## 安装

### Conda 安装（推荐）

```bash
conda install -c conda-forge cartopy
# 或使用 mamba（更快）
mamba install cartopy
```

### pip 安装

```bash
pip install cartopy
```

### 依赖项

- numpy, matplotlib, shapely, proj
- scipy（等值线图需要）
- xarray, netCDF4（气象数据读取，可选）

### 验证安装

```python
import cartopy
print(cartopy.__version__)

import matplotlib.pyplot as plt
import cartopy.crs as ccrs
ax = plt.axes(projection=ccrs.PlateCarree())
ax.coastlines()
plt.show()
```

## 快速入门

### 最简地图

```python
import cartopy.crs as ccrs
import matplotlib.pyplot as plt

ax = plt.axes(projection=ccrs.PlateCarree())
ax.coastlines()
plt.savefig('map.png', dpi=150, bbox_inches='tight')
plt.show()
```

### 带地理特征的基本地图

```python
import cartopy.feature as cfeature

ax = plt.axes(projection=ccrs.PlateCarree())
ax.set_global()
ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
ax.add_feature(cfeature.COASTLINE, linewidth=0.5)
ax.add_feature(cfeature.BORDERS, linestyle=':', linewidth=0.5)
ax.gridlines(draw_labels=True)
plt.show()
```

## 投影系统

### 常用投影

| 投影 | 用途 | 代码 |
|------|------|------|
| PlateCarree | 基础等距矩形 | `ccrs.PlateCarree()` |
| Mercator | 航海/导航 | `ccrs.Mercator()` |
| Mollweide | 全球等面积 | `ccrs.Mollweide()` |
| Robinson | 全球通用 | `ccrs.Robinson()` |
| LambertConformal | 区域天气 | `ccrs.LambertConformal()` |
| Orthographic | 3D 地球视图 | `ccrs.Orthographic()` |
| UTM | 本地区域 | `ccrs.UTM(zone)` |
| EPSG | 自定义坐标 | `ccrs.epsg(3857)` |

### 投影使用示例

```python
# 美国本土常用投影
proj = ccrs.AlbersEqualArea(central_longitude=-96, central_latitude=23,
                            standard_parallels=(29.5, 45.5))

# 中央经线设置
proj = ccrs.Mollweide(central_longitude=120)

# UTM 投影
proj = ccrs.UTM(zone=50, southern_hemisphere=False)

# EPSG 投影
proj = ccrs.epsg(3857)  # Web Mercator
proj = ccrs.epsg(4326)  # WGS84
```

## 地理特征

```python
from cartopy import feature as cfeature

# 内置特征
ax.add_feature(cfeature.LAND)              # 陆地
ax.add_feature(cfeature.OCEAN)              # 海洋
ax.add_feature(cfeature.COASTLINE)          # 海岸线
ax.add_feature(cfeature.BORDERS)            # 国界
ax.add_feature(cfeature.LAKES)              # 湖泊
ax.add_feature(cfeature.RIVERS)             # 河流
ax.add_feature(cfeature.STATES)             # 美国州界

# 精度设置: '110m', '50m', '10m'
ax.coastlines(resolution='50m', color='black', linewidth=0.5)
ax.add_feature(cfeature.BORDERS, resolution='50m', linestyle='-')
```

## 数据可视化

### transform 参数说明

```python
# 数据坐标系统
transform = ccrs.Geodetic()      # 真实球面坐标（大圆路径）
transform = ccrs.PlateCarree()   # 等经纬度坐标
transform = ccrs.PlateCarree(central_longitude=180)  # 中央经线偏移
```

### 散点图

```python
import numpy as np

lons = np.random.uniform(-180, 180, 100)
lats = np.random.uniform(-90, 90, 100)
values = np.random.rand(100)

plt.figure(figsize=(10, 6))
ax = plt.axes(projection=ccrs.PlateCarree())
ax.scatter(lons, lats, c=values, cmap='viridis',
            transform=ccrs.Geodetic(), s=50, alpha=0.7)
ax.coastlines()
ax.gridlines(draw_labels=True)
plt.colorbar(label='Value')
plt.show()
```

### 连线/路径

```python
# 两点间大圆路径
plt.plot([lon1, lon2], [lat1, lat2],
         color='blue', linewidth=2,
         transform=ccrs.Geodetic())

# 等距直线（在当前投影下）
plt.plot([lon1, lon2], [lat1, lat2],
         color='gray', linestyle='--',
         transform=ccrs.PlateCarree())
```

### 等值线图

```python
# 创建示例数据
lon = np.linspace(-180, 180, 360)
lat = np.linspace(-90, 90, 180)
lon_grid, lat_grid = np.meshgrid(lon, lat)
data = np.sin(lon_grid * np.pi / 180) * np.cos(lat_grid * np.pi / 180)

# 填色等值线
ax = plt.axes(projection=ccrs.PlateCarree())
cf = ax.contourf(lon, lat, data, levels=20, cmap='RdBu_r',
                  transform=ccrs.PlateCarree())
ax.contour(lon, lat, data, levels=10, colors='black', linewidths=0.5,
           transform=ccrs.PlateCarree())
ax.coastlines()
plt.colorbar(cf, orientation='vertical', label='Temperature Anomaly')
plt.show()
```

### 矢量场（风场）

```python
# 创建网格
lon = np.arange(-180, 180, 20)
lat = np.arange(-90, 90, 20)
lon_grid, lat_grid = np.meshgrid(lon, lat)

# 风向/风速数据
u = np.cos(lat_grid * np.pi / 180) * 10
v = np.sin(lon_grid * np.pi / 180) * 10

ax = plt.axes(projection=ccrs.PlateCarree())
ax.barbs(lon_grid, lat_grid, u, v, transform=ccrs PlateCarree())
# 或使用 quiver
ax.quiver(lon_grid, lat_grid, u, v, transform=ccrs.PlateCarree())
ax.coastlines()
plt.show()
```

### 填色网格图 (pcolormesh)

```python
ax = plt.axes(projection=ccrs.PlateCarree())
ax.pcolormesh(lon, lat, data, cmap='viridis',
              transform=ccrs.PlateCarree(), shading='auto')
ax.coastlines()
plt.show()
```

## 样式设置

### 预设样式主题

```python
# 学术出版样式
plt.rcParams.update({
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'font.size': 10,
})

# 使用 seaborn 样式
import seaborn as sns
sns.set_style('whitegrid')
```

### 地图配色方案

```python
# 海洋/陆地颜色
ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
ax.add_feature(cfeature.LAKES, facecolor='#E6F3FF')
ax.add_feature(cfeature.RIVERS, edgecolor='#E6F3FF')

# 海岸线和国界样式
ax.coastlines(color='#333333', linewidth=0.8)
ax.add_feature(cfeature.BORDERS, linestyle='--', linewidth=0.5)
```

### 边框与网格

```python
# 网格线
gl = ax.gridlines(draw_labels=True, linewidth=0.5, color='gray', alpha=0.5)
gl.top_labels = False    # 隐藏顶部标签
gl.right_labels = False  # 隐藏右侧标签

# 边框样式
ax.spines['geo'].set_linewidth(1.5)
ax.spines['geo'].set_edgecolor('#333333')

# 边距
ax.set_xmargin(0.05)
ax.set_ymargin(0.05)
```

### 颜色条 (Colorbar)

```python
cbar = plt.colorbar(mesh, ax=ax, orientation='vertical',
                    shrink=0.7, pad=0.02)
cbar.set_label('Temperature (°C)', fontsize=12)
cbar.ax.tick_params(labelsize=10)
```

### 专业配色（科学可视化）

| 用途 | 推荐 colormap |
|------|--------------|
| 温差/异常 | `RdBu_r`, `coolwarm` |
| 降水/水量 | `Blues`, `BrBG` |
| 温度 | `RdYlBu_r` |
| 高度/地形 | `terrain`, `gist_earth` |
| 风速/流场 | `viridis`, `plasma` |
| 浓度/污染 | `YlOrRd`, `hot_r` |

### 多面板布局

```python
fig = plt.figure(figsize=(14, 8))

ax1 = fig.add_subplot(2, 2, 1, projection=ccrs.PlateCarree())
ax1.coastlines()
ax1.set_title('PlateCarree')

ax2 = fig.add_subplot(2, 2, 2, projection=ccrs.Mollweide())
ax2.coastlines()
ax2.set_title('Mollweide')

# 共享颜色条
fig.subplots_adjust(right=0.85)
cbar_ax = fig.add_axes([0.88, 0.15, 0.02, 0.7])
fig.colorbar(mesh, cax=cbar_ax, label='Value')

plt.show()
```

## 区域地图

### 设置地图范围

```python
# 方法1: set_extent (推荐)
ax.set_extent([lon_min, lon_max, lat_min, lat_max], crs=ccrs.PlateCarree())

# 方法2: set_global (全球)
ax.set_global()

# 方法3: 自动适应数据
ax.autoscale()
```

### 示例：中国区域地图

```python
ax = plt.axes(projection=ccrs.LambertConformal(central_longitude=105,
                                                 central_latitude=35))
ax.set_extent([73, 135, 18, 54], crs=ccrs.PlateCarree())
ax.add_feature(cfeature.LAND)
ax.add_feature(cfeature.OCEAN)
ax.add_feature(cfeature.COASTLINE)
ax.add_feature(cfeature.BORDERS, linestyle='-', linewidth=0.5)
ax.add_feature(cfeature.RIVERS, linewidth=0.3)
ax.add_feature(cfeature.LAKES)
ax.gridlines(draw_labels=True)
plt.show()
```

## 常见问题

### 极点/日期变更线处理

```python
# 对于跨越日期变更线的区域，使用 wrap 包装
import cartopy.util as cutil
data_wrapped = cutil.add_cyclic_longitude(data, lon_coord)
```

### 性能优化

```bash
# 设置环境变量加速投影计算
export PYPROJ_GLOBAL_CONTEXT=ON
```

```python
# 减少网格点数量
ax.contourf(lon, lat, data, levels=30)  # 减少 levels
```

### 底图图像

```python
# 使用内置卫星底图
ax = plt.axes(projection=ccrs.PlateCarree())
ax.stock_img()
ax.coastlines()
plt.show()
```

## 预置脚本

技能包含以下预置脚本，位于 `scripts/` 目录：

- `basic_map.py` - 基础地图模板
- `scatter_points.py` - 散点图模板
- `contour_plot.py` - 等值线图模板
- `vector_field.py` - 矢量场模板
- `pcolormesh.py` - 填色网格图模板
- `country_choropleth.py` - 国家填色图模板
- `multi_projection.py` - 多投影对比模板
- `regional_map.py` - 区域地图模板
- `stock_image.py` - 底图图像模板
- `dark_theme.py` - 暗色主题模板
- `multi_panel.py` - 多面板模板
- `weather_style.py` - 气象样式配置
- `publication_style.py` - 学术出版样式

## 参考资料

- 官方文档: https://cartopy.readthedocs.io/
- 投影列表: https://cartopy.readthedocs.io/stable/reference/projections.html
- 色图建议: https://matplotlib.org/colormaps/
