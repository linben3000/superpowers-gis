# PySAL 空间回归参考

## 目录
- [OLS 回归](#ols-回归)
- [空间滞后模型](#空间滞后模型)
- [空间误差模型](#空间误差模型)
- [模型诊断](#模型诊断)

---

## OLS 回归

### 基本用法

```python
import spreg
import geopandas as gpd
import libpysal

# 读取数据
gdf = gpd.read_file('columbus.shp')

# 准备变量
y = gdf['CRIME'].values
X = gdf[['HOVAL', 'INC', 'OPEN', 'PLUMB']].values

# OLS 回归
ols = spreg.OLS(y, X, name_y='CRIME', name_x=['HOVAL', 'INC', 'OPEN', 'PLUMB'])

print(f"R²: {ols.r2:.4f}")
print(f"Adj R²: {ols.adj_r2:.4f}")

# 系数
for name, coef in zip(ols.name_x, ols.betas):
    print(f"{name}: {coef:.4f}")
```

---

## 空间滞后模型

### 最大似然估计

```python
# 构建空间权重
w = libpysal.weights.Queen.from_dataframe(gdf)
w.transform = 'r'

# 空间滞后模型 (Spatial Lag Model)
lag_model = spreg.ML_Lag(
    y, X,
    w=w,
    name_y='CRIME',
    name_x=['HOVAL', 'INC']
)

print(f"R²: {lag_model.r2:.4f}")
print(f"空间滞后系数 (rho): {lag_model.rho:.4f}")
print(f"Log Likelihood: {lag_model.logll:.4f}")
print(f"AIC: {lag_model.aic:.4f}")
```

### 解释

- **rho (ρ)**: 空间滞后系数，反映邻近地区因变量对本地的影响
- **rho > 0**: 正空间依赖 (聚集效应)
- **rho < 0**: 负空间依赖 (扩散效应)

---

## 空间误差模型

### 最大似然估计

```python
# 空间误差模型 (Spatial Error Model)
error_model = spreg.ML_Error(
    y, X,
    w=w,
    name_y='CRIME',
    name_x=['HOVAL', 'INC']
)

print(f"R²: {error_model.r2:.4f}")
print(f"空间误差系数 (lambda): {error_model.lambda:.4f}")
print(f"Log Likelihood: {error_model.logll:.4f}")
print(f"AIC: {error_model.aic:.4f}")
```

---

## 模型诊断

### 选择检验

```python
# LM 检验 (Lagrange Multiplier)
from spreg.diagnostics import lm_tests

# LM-Lag 检验
lm_lag = lm_tests.LMLag(lag_model, w)

# LM-Error 检验
lm_error = lm_tests.LMError(error_model, w)

# Robust LM 检验
lm_robust_lag = lm_tests.Robust_LMLag(lag_model, w)
lm_robust_error = lm_tests.Robust_LMError(error_model, w)
```

### 诊断解释

| 检验 | 显著 | 建议 |
|------|------|------|
| LM-Lag | 是 | 使用滞后模型 |
| LM-Error | 是 | 使用误差模型 |
| Both | 是 | 使用 SAC 模型 |

### Wald 检验

```python
# 检验空间系数显著性
from spreg.diagnostics import spharm_wald

# Wald 统计量
wald = spharm_wald(lag_model)
print(f"Wald statistic: {wald}")
```

---

## 其他模型

### 空间杜宾模型 (SDM)

```python
# 同时包含滞后因变量和滞后自变量
sdm_model = spreg.GM_Lag_Heterogeneous(y, X, w=w)
```

### 空间误差成分模型 (SEC)

```python
# 多层次空间误差
sec_model = spreg.GM_Combo_Heterogeneous(y, X, w=w)
```
