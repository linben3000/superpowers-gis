---
name: pysal
description: PySAL (Python Spatial Analysis Library) 地理空间分析技能，支持空间权重构建、全局/局部空间自相关统计、点模式分析、空间回归、分隔度分析、区域化聚类等。适用于空间计量经济学、城市形态学、网络分析等场景。
---

# PySAL 地理空间分析技能

本技能提供 PySAL 生态系统的完整工作流支持。

## 安装

```bash
pip install pysal esda libpysal pointpats spreg segregation spopt giddy splot mapclassify

# 或使用 conda
conda install -c conda-forge pysal
```

## 核心模块导入

```python
import pysal
from pysal.lib import weights        # 空间权重
from pysal.explore import esda      # 空间自相关
from pysal.explore import giddy     # 时空分析
from pysal.explore import pointpats # 点模式
from pysal.explore import segregation # 分隔度
from pysal.model import spreg       # 空间回归
from pysal.model import spopt       # 空间优化
from pysal.viz import splot        # 可视化
from pysal.viz import mapclassify  # 分级方案
```

## 核心工作流

### 1. 空间权重构建

详情见 `references/weights.md`

```python
import geopandas as gpd
import libpysal

# 读取数据
gdf = gpd.read_file('data.shp')

# Queen 邻接权重 (共用边和角)
w_queen = libpysal.weights.Queen.from_dataframe(gdf)

# Rook 邻接权重 (仅共用边)
w_rook = libpysal.weights.Rook.from_dataframe(gdf)

# K最近邻权重
w_knn = libpysal.weights.KNN.from_dataframe(gdf, k=5)

# 行标准化
w_queen.transform = 'r'
```

### 2. 空间自相关分析

详情见 `references/esda.md`

```python
import esda

# 全局 Moran's I
moran = esda.Moran(y, w_queen)
print(f"Moran's I: {moran.I}")
print(f"P-value: {moran.p_sim}")

# 局部 Moran's I (LISA)
lisa = esda.Moran_Local(y, w_queen)

# Join Count 统计
jc = esda.Join_Counts(y_binary, w_queen)
```

### 3. 点模式分析

详情见 `references/pointpats.md`

```python
import pointpats

# 点模式对象
pp = pointpats.PointPattern(coords)

# Ripley's K 函数
from pointpats.ripley import K, F, G
k_values = K(coords, radii=[0, 1, 2, 3, 4, 5])

# 二次图分析
quadrat = pointpats.Quadrat(count=5)
```

### 4. 空间回归

详情见 `references/spreg.md`

```python
import spreg

# 空间滞后模型
lag_model = spreg.ML_Lag(y, X, w=w_queen)
print(f"R²: {lag_model.r2}")

# 空间误差模型
error_model = spreg.ML_Error(y, X, w=w_queen)
```

### 5. 分隔度分析

详情见 `references/segregation.md`

```python
import segregation

# 非空间 Dissimilarity 指数
d_index = segregation.Dissim(gdf, 'GROUP_VAR', 'TOTAL_POP')
print(f"D: {d_index.statistic}")

# 空间 Dissimilarity 指数
sd_index = segregation.SpatialDissim(gdf, 'GROUP_VAR', 'TOTAL_POP')
print(f"SD: {sd_index.statistic}")
```

### 6. 区域化/聚类

详情见 `references/spopt.md`

```python
import spopt

# Maxp 区域化
model = spopt.Maxp.from_dataframe(gdf, w, attr_vars)
model.solve()
```

### 7. 分级可视化

```python
import mapclassify
import splot

# Fisher 自然断点
classifier = mapclassify.Fisher_Jenks(y, k=5)

# LISA 可视化
from splot.esda import plot_moran, plot_local_autocorrelation
plot_moran(moran)
```

## 实用脚本

技能包含 12 个预封装脚本:

### 空间分析脚本
| 脚本 | 功能 |
|------|------|
| `weights_builder.py` | 构建空间权重 (Queen/Rook/KNN) |
| `moran_global.py` | 全局 Moran's I 统计 |
| `moran_local.py` | 局部 Moran's I (LISA) |
| `join_counts.py` | Join Count 聚合统计 |
| `point_pattern_analysis.py` | 点模式基本统计 |
| `ripley_k.py` | Ripley's K/F/G 函数 |

### 模型脚本
| 脚本 | 功能 |
|------|------|
| `spatial_regression.py` | 空间滞后/误差回归 |
| `segregation_index.py` | 分隔度指数计算 |
| `regionalization.py` | 空间区域化聚类 |

### 可视化脚本
| 脚本 | 功能 |
|------|------|
| `map_classify.py` | 分级方案应用 |
| `network_analysis.py` | 网络空间分析 |
| `visualize_results.py` | 结果可视化 |

## 测试用例

### 用例 1: 空间自相关分析
1. 读取 Columbus.shp 数据
2. 构建 Queen 空间权重
3. 计算 Moran's I 检验全局自相关
4. 计算 Local Moran's I 识别热点

### 用例 2: 空间回归
1. 准备因变量和自变量
2. 构建空间权重
3. 拟合 ML 空间滞后模型
4. 解释系数和诊断

### 用例 3: 分隔度分析
1. 读取人口普查数据
2. 计算 Dissimilarity 指数
3. 计算 Spatial Dissimilarity 指数
4. 评估种族/收入分隔程度

### 用例 4: 点模式分析
1. 读取点数据
2. 构建点模式对象
3. 计算 Ripley's K 函数
4. 检验空间随机性

### 用例 5: LISA 聚类
1. 构建空间权重
2. 计算 Local Moran's I
3. 分类热点/冷点/离群值
4. 可视化 LISA 聚类图

## 常见问题

**Q: 安装 PySAL 失败？**
```bash
# 使用 conda (推荐)
conda install -c conda-forge pysal

# 或分别安装
pip install libpysal esda
```

**Q: 空间权重构建内存不足？**
```python
# 使用稀疏矩阵
w = libpysal.weights.Queen.from_dataframe(gdf, use_index=False)
```

**Q: 如何处理缺失值？**
```python
# 删除缺失值
gdf_clean = gdf.dropna(subset=['variable'])
```

**Q: 置换检验次数过多？**
```python
# 减少置换次数
moran = esda.Moran(y, w, permutations=99)
```
