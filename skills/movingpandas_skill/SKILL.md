---
name: movingpandas_skill
description: Trajectory data analysis using MovingPandas. Use when users want to work with GPS/tracking数据, analyze movement trajectories, detect stops, smooth trajectories, calculate metrics (speed, distance, direction), generalize tracks, or visualize movement data on interactive maps.
---

# MovingPandas Skill

Comprehensive trajectory data analysis using the MovingPandas library.

## 触发条件

当用户提到以下内容时使用此 skill：
- 轨迹数据、GPS 轨迹、movement data
- 加载/分析/可视化轨迹
- 检测停留点/stops
- 计算速度/距离/方向/加速度
- 轨迹平滑/去噪
- 轨迹分段/分割

## 安装

```bash
# 推荐使用 conda 安装
conda install -c conda-forge movingpandas

# 或使用 pip (可能安装失败，Windows/Mac 不推荐)
pip install movingpandas
```

## 依赖

```python
# 核心依赖
movingpandas
geopandas
pandas
shapely

# 可视化
folium
geoviews
holoviews
```

## 核心功能

### 1. 轨迹加载

```python
import movingpandas as mpd
from movingpandas.io import (
    mvd_reader,
    gpd_reader,
)

# 从 GPX 加载
gdf = mpd.read_gpx("trajectory.gpx")

# 从 CSV 加载 (需要指定列名)
gdf = mpd.read_csv(
    "data.csv",
    t="timestamp",
    x="lon",
    y="lat",
    crs="EPSG:4326"
)

# 从 GeoPackage 加载
gdf = mpd.read_geopackage("data.gpkg")

# 从 GeoJSON 加载
gdf = mpd.read_geojson("data.geojson")
```

### 2. 创建 Trajectory 对象

```python
from movingpandas importTrajectory

# 从 GeoDataFrame 创建
traj = mpd.Trajectory(gdf, traj_id=1)

# 轨迹必须是按时间排序的点
traj.df = traj.df.sort_values('t')
```

### 3. 轨迹处理

#### 分割轨迹
```python
from movingpandas import TrajectorySplitter

splitter = TrajectorySplitter(traj)
# 按时间间隔分割
sub_trajs = splitter.split(time_gap=timedelta(minutes=5))
# 按距离分割
sub_trajs = splitter.split(distance=100)
# 按速度分割 (速度为0时)
sub_trajs = splitter.split(speed=0)
```

#### 轨迹清洗
```python
from movingpandas import TrajectoryCleaner

cleaner = TrajectoryCleaner(traj)
# 去除异常值 (基于加速度阈值)
cleaner.remove_outliers(max_acceleration=10)
# 去除停止点
cleaner.remove_stop_points()
```

#### 轨迹平滑
```python
from movingpandas import TrajectorySmoother

smoother = TrajectorySmoother(traj)
# 使用 Kalman 滤波平滑
smoothed_traj = smoother.kalman_smooth()
```

### 4. 停留检测

```python
from movingpandas import TrajectoryStopDetector

detector = TrajectoryStopDetector(traj, min_duration=timedelta(minutes=5))
# 检测停留区域
stops = detector.detect_stops()
# 提取停留点
stop_points = stops.get_locations()
# 提取停留时段
stop_segments = stops.get_segments()
```

### 5. 轨迹指标计算

```speed = traj.get_speed()
distance = traj.get_distance()
direction = traj.get_direction()
acceleration = traj.get_acceleration()
timedelta = traj.get_timedelta()

# 时空指标 (ST-Metrics)
metrics = traj.to_st_df()
```

### 6. 轨迹泛化

```python
from movingpandas import TrajectoryGeneralizer

gen = TrajectoryGeneralizer(traj)
# Douglas-Peucker 泛化
generalized = gen.douglas_peucker(epsilon=0.001)
# 时间泛化
generalized = gen.temporal(interval=timedelta(minutes=1))
# 时空泛化
generalized = gen.spatiotemporal(epsilon=0.001, interval=timedelta(minutes=1))
```

### 7. 可视化

```python
# Matplotlib 静态图
traj.plot()

# Folium 交互地图
m = traj.to_folium()

# Geoviews 交互图
traj.hv_plot()
```

### 8. TrajectoryCollection 处理多轨迹

```python
from movingpandas import TrajectoryCollection

# 从 GeoDataFrame 创建 (需要 traj_id 列)
tc = TrajectoryCollection(gdf, traj_id_col="traj_id")

# 批量处理
tc.trajectories  # 所有轨迹列表
tc.to_traj_gdf()  # 转为 GeoDataFrame
tc.filter_by_date(start, end)
tc.filter_by_attribute(column, value)
```

### 9. 轨迹聚合

```python
from movingpandas import TrajectoryAggregator

agg = TrajectoryAggregator(tc)
# 时间聚合
hourly = agg.time_cluster(time_interval=timedelta(hours=1))
# 空间聚合 (网格)
grid = agg.space_cluster(grid_size=100)
# 时空聚合
st_agg = agg.spacetime_cluster(time_interval=..., grid_size=...)
```

### 10. 轨迹合并

```python
# 合并多个轨迹
merged = traj.concat([traj1, traj2, traj3])
```

## 常用工作流

### 工作流 1: 基础轨迹分析
```python
import pandas as pd
import movingpandas as mpd

# 加载数据
df = pd.read_csv("gps_data.csv")
gdf = mpd.read_csv(df, t="timestamp", x="lon", y="lat")

# 创建轨迹
traj = mpd.Trajectory(gdf, traj_id=1)

# 计算指标
speed = traj.get_speed()
distance = traj.get_distance()

# 可视化
traj.plot()
```

### 工作流 2: 停留检测与分割
```python
from movingpandas import TrajectoryStopDetector, TrajectorySplitter

# 检测停留
detector = TrajectoryStopDetector(traj, min_duration=timedelta(minutes=10))
stops = detector.detect_stops()

# 按停留分割轨迹
splitter = TrajectorySplitter(traj)
sub_trajs = splitter.split(stops_gdf=stops)
```

### 工作流 3: 轨迹清洗与平滑
```python
from movingpandas import TrajectoryCleaner, TrajectorySmoother

# 清洗
cleaner = TrajectoryCleaner(traj)
cleaner.remove_outliers(max_acceleration=5)

# 平滑
smoother = TrajectorySmoother(traj)
smoothed = smoother.kalman_smooth()
```

## 输出格式

### GeoDataFrame 结构
```python
# 轨迹 GeoDataFrame 包含列:
# - geometry: Point/LineString
# - t: timestamp
# - traj_id: 轨迹ID (TrajectoryCollection)
# - 可选: speed, distance, direction, acceleration
```

### 导出
```python
# 导出为 GeoPackage
traj.to_geopackage("output.gpkg")

# 导出为 GeoJSON
traj.to_geojson("output.geojson")

# 导出为 CSV
traj.df.to_csv("output.csv")
```

## 错误处理

常见问题:
1. **CRS 未设置**: 使用 `gdf.set_crs()` 或在加载时指定
2. **时间列格式错误**: 使用 `pd.to_datetime()` 转换
3. **轨迹点不足**: 需要至少2个点才能创建轨迹

## 参考资料

官方教程: https://movingpandas.org/examples

### 官方教程
1. [Getting started](https://movingpandas.github.io/movingpandas-website/1-tutorials/1-getting-started.html)
2. [Computing speed](https://movingpandas.github.io/movingpandas-website/1-tutorials/2-computing-speed.html)
3. [Splitting trajectories](https://movingpandas.github.io/movingpandas-website/1-tutorials/6-splitting-trajectories.html)
4. [Generalizing trajectories](https://movingpandas.github.io/movingpandas-website/1-tutorials/7-generalizing-trajectories.html)
5. [Detecting stops](https://movingpandas.github.io/movingpandas-website/1-tutorials/8-detecting-stops.html)
6. [Aggregating trajectories](https://movingpandas.github.io/movingpandas-website/1-tutorials/9-aggregating-trajectories.html)
7. [Smoothing trajectories](https://movingpandas.github.io/movingpandas-website/1-tutorials/10-smoothing-trajectories.html)

### 分析示例
- [Bird migration](https://movingpandas.github.io/movingpandas-website/2-analysis-examples/bird-migration.html)
- [Ship AIS data](https://movingpandas.github.io/movingpandas-website/2-analysis-examples/ship-data.html)
- [Soccer game](https://movingpandas.github.io/movingpandas-website/2-analysis-examples/soccer-game.html)
- [Icebergs](https://movingpandas.github.io/movingpandas-website/2-analysis-examples/iceberg.html)

详细用法见:
- `references/data_loading.md` - 详细加载说明
- `references/trajectory_processing.md` - 轨迹处理方法
- `references/stop_detection.md` - 停留检测参数
- `references/visualization.md` - 可视化选项