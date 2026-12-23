# PySAL ESDA (空间自相关分析) 参考

## 目录
- [全局 Moran's I](#全局-morans-i)
- [局部 Moran's I](#局部-morans-i)
- [Geary 统计](#geary-统计)
- [Join Count 统计](#join-count-统计)
- [其他统计量](#其他统计量)

---

## 全局 Moran's I

### 基本用法

```python
import esda
import geopandas as gpd
import libpysal

# 读取数据
gdf = gpd.read_file('columbus.shp')
y = gdf['CRIME']

# 构建权重
w = libpysal.weights.Queen.from_dataframe(gdf)
w.transform = 'r'

# 计算 Moran's I
moran = esda.Moran(y, w)

print(f"Moran's I: {moran.I:.4f}")
print(f"期望值: {moran.EI:.4f}")
print(f"方差: {moran.VI_norm:.4f}")
print(f"Z-score: {moran.z_norm:.4f}")
print(f"P-value: {moran.p_norm:.4f}")
print(f"置换检验 P-value: {moran.p_sim:.4f}")
```

### 解释

| 值 | 含义 |
|----|------|
| I > 0 | 空间正相关 (聚集) |
| I < 0 | 空间负相关 (分散) |
| I ≈ 0 | 空间随机 |
| p < 0.05 | 统计显著 |

---

## 局部 Moran's I

### 基本用法

```python
# 局部 Moran's I (LISA)
lisa = esda.Moran_Local(y, w)

# 获取分类
lisa.q  # 象限 (1=HH, 2=LH, 3=LL, 4=HL)
lisa.p_sim  # 显著性 p 值

# 显著性阈值
sig = lisa.p_sim < 0.05

# LISA 聚类类型
lisa_clusters = ['ns'] * len(y)
for i, (q, p) in enumerate(zip(lisa.q, lisa.p_sim)):
    if p < 0.05:
        if q == 1:
            lisa_clusters[i] = 'high-high'
        elif q == 2:
            lisa_clusters[i] = 'low-high'
        elif q == 3:
            lisa_clusters[i] = 'low-low'
        elif q == 4:
            lisa_clusters[i] = 'high-low'
```

### LISA 聚类类型

| 象限 | 类型 | 说明 |
|------|------|------|
| 1 | High-High | 高值聚集 (热点) |
| 2 | Low-High | 低值被高值包围 |
| 3 | Low-Low | 低值聚集 (冷点) |
| 4 | High-Low | 高值被低值包围 |

---

## Geary 统计

### 全局 Geary C

```python
geary = esda.Geary(y, w, permutations=999)

print(f"Geary C: {geary.C:.4f}")
print(f"P-value: {geary.p_sim:.4f}")
```

### 局部 Geary

```python
geary_local = esda.Geary_Local(y, w)
```

---

## Join Count 统计

### 二值变量 Join Count

```python
# 将变量二值化
y_binary = (y > y.median()).astype(int)

# Join Count 统计
jc = esda.Join_Counts(y_binary, w)

print(f"BB Join Count: {jc.bb}")
print(f"WW Join Count: {jc.ww}")
print(f"BW Join Count: {jc.bw}")
print(f"P-value: {jc.p_sim:.4f}")
```

### 多类别 Join Count

```python
# 多类别
jc_multi = esda.Join_Counts_Multi(y_categorical, w)
```

---

## 其他统计量

### Global G

```python
# 仅适用于点数据或距离权重
g = esda.G(y, w, permutations=999)
print(f"G: {g.G:.4f}")
print(f"G*: {g.G_star:.4f}")
```

### Gamma 指数

```python
gamma = esda.Gamma(y, w, operation='s', permutations=999)
print(f"Gamma: {gamma.g}")
```

### Mantel 检验

```python
from esda.mantel import mantel

# 两个空间权重矩阵的相关性
r, p = mantel(w1, w2, permutations=999)
```
