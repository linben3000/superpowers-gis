# PySAL 空间权重参考

## 目录
- [基础概念](#基础概念)
- [邻接权重](#邻接权重)
- [距离权重](#距离权重)
- [K近邻权重](#k近邻权重)
- [权重变换](#权重变换)
- [权重诊断](#权重诊断)

---

## 基础概念

```python
import libpysal
import geopandas as gpd
```

---

## 邻接权重

### Queen 邻接 (共用边和角)

```python
gdf = gpd.read_file('data.shp')
w_queen = libpysal.weights.Queen.from_dataframe(gdf)

# 邻居数量
w_queen.min_neighbors  # 最小邻居数
w_queen.max_neighbors  # 最大邻居数
w_queen.mean_neighbors # 平均邻居数
```

### Rook 邻接 (仅共用边)

```python
w_rook = libpysal.weights.Rook.from_dataframe(gdf)
```

### Bishop 邻接 (仅共用角)

```python
w_bishop = libpysal.weights.Bishop.from_dataframe(gdf)
```

---

## 距离权重

### 距离带权重

```python
# 在指定距离内的观测互为邻居
w_dist = libpysal.weights.DistanceBand.from_dataframe(
    gdf,
    threshold=1000,  # 距离阈值
    binary=True
)
```

### K近邻权重

```python
# 每个观测取最近的 k 个邻居
w_knn = libpysal.weights.KNN.from_dataframe(gdf, k=4)

# 使用自适应距离
w_knn_adaptive = libpysal.weights.KNN.from_dataframe(
    gdf,
    k=4,
    p=2  # Minkowski 距离指数 (2=欧氏距离)
)
```

---

## 权重变换

### 行标准化

```python
w.transform = 'r'  # 行标准化
w.transform = 'b'  # 二值化
w.transform = 'v'  # 方差标准化
```

### 变换后还原

```python
w.transform = 'o'  # 还原为原始权重
```

---

## 权重诊断

```python
# 基本诊断
print(f"观测数: {w.n}")
print(f"非零权重数: {w.nonzero}")
print(f"邻居数范围: {w.min_neighbors} - {w.max_neighbors}")
print(f"平均邻居数: {w.mean_neighbors:.2f}")

# 空间权重矩阵
W = libpysal.weights.full(w)[0]  # 密集矩阵
W_sparse = libpysal.weights.sparse(w)  # 稀疏矩阵
```

---

## 高级用法

### 权重剪枝

```python
# 移除低权重邻居
w_pruned = libpysal.weights.min_threshold_distance_from_dataframe(gdf)

# 基于数据值剪枝
w = libpysal.weights.Queen.from_dataframe(gdf)
w.transform = 'r'
```

### 缺失值处理

```python
# 使用内置缺失值处理
w = libpysal.weights.Queen.from_dataframe(
    gdf,
    missing_values='fill'  # 填充或忽略
)
```
