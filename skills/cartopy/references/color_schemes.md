# 配色方案参考

## 科学可视化配色建议

### 1. 常用的 Matplotlib Colormaps

| 数据类型 | 推荐 Colormap | 说明 |
|----------|--------------|------|
| 通用标量 | `viridis` | 感知均匀，蓝→绿→黄 |
| 温差/异常 | `RdBu_r`, `coolwarm` | 双端发散，中间白色 |
| 降水/水量 | `Blues`, `BrBG` | 单端递增，浅→深 |
| 风速 | `viridis`, `plasma` | 感知均匀 |
| 高度/地形 | `terrain`, `gist_earth` | 高程着色 |
| 浓度/污染 | `YlOrRd`, `hot_r` | 热力风格 |
| 云量 | `Greys`, `bone_r` | 灰度 |
| 湿度 | `YlGnBu` | 黄→绿→蓝 |
| 辐射 | `YlOrBr` | 黄→橙→棕 |

### 2. 发散型 Colormap（用于异常/偏差）

```
RdBu_r    - 红→白→蓝（温度异常）
coolwarm  - 蓝→白→橙（通用）
BrBG      - 棕→白→绿（旱涝）
PiYG      - 粉→白→绿（生物）
```

### 3. sequential Colormap（用于单一方向数据）

```
Blues     - 浅→深蓝（降水）
Greens    - 浅→深绿（植被）
Oranges  - 浅→深橙（火/辐射）
Purples  - 浅→深紫（高程）
```

### 4. 自定义渐变色

```python
import matplotlib.colors as mcolors
import numpy as np

# 创建自定义分段颜色
colors = ['#313695', '#4575b4', '#74add1', '#abd9e9',
          '#e0f3f8', '#ffffbf', '#fee090', '#fdae61',
          '#f46d43', '#d73027', '#a50026']
cmap = mcolors.LinearSegmentedColormap.from_list('custom', colors)

# 创建对数刻度颜色映射
from matplotlib.colors import LogNorm
ax.pcolormesh(lon, lat, data, cmap='Blues', norm=LogNorm(vmin=1, vmax=100))
```

### 5. 颜色条设置

```python
# 基本颜色条
cbar = plt.colorbar(mesh, ax=ax, orientation='vertical', shrink=0.7)
cbar.set_label('Label', fontsize=12)
cbar.ax.tick_params(labelsize=10)

# 离散级别颜色条
from matplotlib.colors import BoundaryNorm
levels = [0, 10, 20, 30, 40, 50]
norm = BoundaryNorm(levels, ncolors=cmap.N)
cbar = plt.colorbar(mesh, ax=ax, norm=norm, ticks=levels)
```

### 6. 色盲友好配色

```python
# 推荐色盲友好的配色方案
色盲友好 = ['#0173B2', '#DE8F05', '#029E73', '#CC78BC',
           '#CA9161', '#949494', '#ECE133', '#56B4E9']
```

### 7. 极值颜色设置

```python
# 自动对称正负值
vmax = max(abs(data.min()), abs(data.max()))
levels = np.linspace(-vmax, vmax, 21)

# 填色时保持极值
mesh = ax.contourf(lon, lat, data, levels=levels, cmap='RdBu_r',
                   vmin=-vmax, vmax=vmax, extend='both')
```

### 8. 背景透明度

```python
# 数据图层设置透明度
ax.contourf(..., alpha=0.7)

# 底图特征透明度
ax.add_feature(cfeature.LAND, facecolor='gray', alpha=0.3)
```

### 9. 配色资源

- Matplotlib 官方: https://matplotlib.org/colormaps/
- 色盲友好建议: https://www.nature.com/articles/NaturecommsBv2016
- Kenneth Moreland: https://www.kennethmoreland.com/color-advice/