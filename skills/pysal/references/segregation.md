# PySAL Segregation 参考

## 目录
- [非空间指数](#非空间指数)
- [空间指数](#空间指数)
- [推断检验](#推断检验)
- [批计算](#批计算)

---

## 非空间指数

### Dissimilarity Index

```python
import segregation

# Dissimilarity (D)
d_index = segregation.Dissim(gdf, 'BLACK', 'TOT_POP')
print(f"D: {d_index.statistic:.4f}")
```

### Gini Index

```python
# Gini
gini = segregation.Gini(gdf, 'BLACK', 'TOT_POP')
print(f"Gini: {gini.statistic:.4f}")
```

### Entropy

```python
# Entropy
entropy = segregation.Entropy(gdf, 'BLACK', 'TOT_POP')
print(f"H: {entropy.statistic:.4f}")
```

### Atkinson

```python
# Atkinson (需要参数 b)
atkinson = segregation.Atkinson(gdf, 'BLACK', 'TOT_POP', b=0.5)
print(f"A: {atkinson.statistic:.4f}")
```

### Isolation / Exposure

```python
# Isolation (xPx)
isolation = segregation.Isolation(gdf, 'BLACK', 'TOT_POP')
print(f"xPx: {isolation.statistic:.4f}")

# Exposure (xPy)
exposure = segregation.Exposure(gdf, 'BLACK', 'TOT_POP')
print(f"xPy: {exposure.statistic:.4f}")
```

---

## 空间指数

### Spatial Dissimilarity

```python
# 必须使用 GeoDataFrame
sd_index = segregation.SpatialDissim(gdf, 'BLACK', 'TOT_POP')
print(f"SD: {sd_index.statistic:.4f}")
```

### Spatial Proximity

```python
# 空间接近度
sp_index = segregation.SpatialProximity(gdf, 'BLACK', 'TOT_POP')
print(f"SP: {sp_index.statistic:.4f}")
```

### Absolute Centralization

```python
# 绝对集中度
ac = segregation.AbsoluteCentralization(gdf, 'BLACK', 'TOT_POP')
print(f"ACE: {ac.statistic:.4f}")
```

### Boundary Spatial Dissimilarity

```python
# 边界分隔度
bsd = segregation.BoundarySpatialDissim(gdf, 'BLACK', 'TOT_POP')
print(f"BSD: {bsd.statistic:.4f}")
```

---

## 推断检验

### 置换检验

```python
# 默认 1000 次置换
d_index = segregation.Dissim(gdf, 'BLACK', 'TOT_POP', permutations=999)

# 获取 p 值
print(f"P-value: {d_index.p_sim:.4f}")
```

### Bootstrap 置信区间

```python
# Bootstrap
d_index = segregation.Dissim(gdf, 'BLACK', 'TOT_POP', permutations=999)

# 置信区间
if hasattr(d_index, 'confidence'):
    print(f"CI: {d_index.confidence}")
```

---

## 批计算

### 单组指数批量计算

```python
from segregation.batch import batch_compute_singlegroup

# 计算所有单组指数
results = batch_compute_singlegroup(
    gdf,
    group_pop_var='BLACK',
    total_pop_var='TOT_POP'
)

print(results)
```

### 多组指数批量计算

```python
from segregation.batch import batch_compute_multigroup

results = batch_compute_multigroup(
    gdf,
    group_pop_vars=['BLACK', 'WHITE', 'ASIAN'],
    total_pop_var='TOT_POP'
)
```

---

## 解释指南

| 指数 | 范围 | 含义 |
|------|------|------|
| D / SD | 0-1 | 0=完全整合, 1=完全隔离 |
| Gini | 0-1 | 0=完全平等, 1=完全不平等 |
| Entropy | 0-ln(2) | 接近 0 时均匀分布 |
| H (暴露) | 0-1 | 1=完全暴露, 0=完全隔离 |