# PySAL Point Pattern Analysis 参考

## 目录
- [点模式对象](#点模式对象)
- [基本统计](#基本统计)
- [Ripley's K 函数](#ripleys-k-函数)
- [F/G 函数](#fg-函数)
- [二次图分析](#二次图分析)

---

## 点模式对象

### 创建点模式

```python
import pointpats
import numpy as np

# 从坐标数组创建
coords = np.array([
    [1, 2], [3, 4], [5, 6], [7, 8], [9, 10]
])
pp = pointpats.PointPattern(coords)

# 从 GeoDataFrame 创建
import geopandas as gpd
gdf = gpd.read_file('points.shp')
coords = np.array([(p.x, p.y) for p in gdf.geometry])
pp = pointpats.PointPattern(coords)
```

---

## 基本统计

```python
# 点模式摘要
pp.summary()

# 质心
mean_center = pp.mean_center
print(f"Mean Center: {mean_center}")

# 加权质心
weighted_mean = pp.weighted_mean_center
print(f"Weighted Mean: {weighted_mean}")

# 标准差椭圆
sde = pp.std_distance
print(f"Standard Distance: {sde}")

# 凸包
hull = pp.hull
```

---

## Ripley's K 函数

### 计算 K 函数

```python
from pointpats.ripley import K, Kdot

# 定义半径范围
radii = np.linspace(0, 10, 20)

# 计算 K 值
k_values = K(coords, radii)

# K 值列表
print(f"K values: {k_values}")
```

### 可视化 K 函数

```python
import matplotlib.pyplot as plt

# 理论 K (完全随机)
k_theoretical = radii ** 2 * np.pi / len(coords)

plt.plot(radii, k_values, label='Observed K')
plt.plot(radii, k_theoretical, label='CSR', linestyle='--')
plt.xlabel('Distance')
plt.ylabel('K(r)')
plt.legend()
plt.show()
```

### 解释

| 情况 | K(r) > K_theory | K(r) < K_theory |
|------|-----------------|-----------------|
| 说明 | 聚集 | 分散 |

---

## F/G 函数

### F 函数 (最近邻距离分布)

```python
from pointpats.ripley import F

f_values = F(coords, radii)
```

### G 函数 (最近邻距离分布)

```python
from pointpats.ripley import G

g_values = G(coords, radii)
```

### 联合 K 函数

```python
from pointpats.ripley import Kcross

# 两类点之间的 K
k_cross = Kcross(coords1, coords2, radii)
```

---

## 二次图分析

### 基础二次图

```python
# 将研究区域划分为网格
quadrat = pointpats.RectangleM(pp, count=5)

# 执行二次图分析
quadrat.test()
print(f"Chi-square statistic: {quadrat.chi2}")
print(f"P-value: {quadrat.p_chi2}")
```

### 自适应二次图

```python
# 基于数据的网格
quadrat_adaptive = pointpats.Quadrat(
    pp,
    count=5,
    tess=pointpats.Voronoi tessellation
)
```
