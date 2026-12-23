# 停留检测

检测轨迹中的停留点(stops)和停留区域。

## 1. 停留检测器 (TrajectoryStopDetector)

```python
from movingpandas import TrajectoryStopDetector
from datetime import timedelta

# 创建检测器
detector = TrajectoryStopDetector(
    traj,                    # 轨迹对象
    min_duration=timedelta(minutes=5),  # 最短停留时间
    max_distance=30,           # 最大移动距离 (米)
    max_speed=0.5             # 最大速度阈值
)
```

### 参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| min_duration | timedelta | 5分钟 | 最短停留时间 |
| max_distance | float | 30 | 最大移动距离阈值 (米) |
| max_speed | float | 0.5 | 最大速度 (m/s)，低于此值视为停止 |
| distance_unit | str | "m" | 距离单位 ("m" 或 "km") |

## 2. 检测停留

```python
# 检测停留点
stops = detector.detect_stops()

# 结果是 GeoDataFrame
print(stops.columns)
# ['geometry', 'traj_id', 'start_time', 'end_time', 'duration']
```

### 输出属性

```python
# 停留点数量
print(f"停留点数量: {len(stops)}")

# 停留时间范围
print(f"停留时间: {stops['start_time'].min()} - {stops['end_time'].max()}")

# 总停留时长
stops['duration'].sum()
```

## 3. 提取停留位置

### 获取停留点几何
```python
# 获取停留位置 (点)
stop_points = stops.get_locations()

# GeoDataFrame with Point geometry
```

### 获取停留时段线段
```python
# 获取停留时段 (线段)
stop_segments = stops.get_segments()

# GeoDataFrame with LineString geometry
```

### 获取停留区域
```python
# 凸包区域
stop_areas = stops.to_convex_hull()
```

## 4. 高级参数

### 基于速度的检测
```python
# 只基于速度检测
detector = TrajectoryStopDetector(
    traj,
    max_speed=0.1,  # 非常低的速度
    min_duration=timedelta(minutes=1)
)
```

### 基于距离的检测
```python
# 基于移动距离检测
detector = TrajectoryStopDetector(
    traj,
    max_distance=10,  # 10米内
    min_duration=timedelta(minutes=3)
)
```

### 自定义检测函数
```python
# 使用自定义检测逻辑
def custom_detector(traj):
    """自定义停留检测"""
    speeds = traj.get_speed()
    return speeds[speeds < 0.5]  # 低速点
```

## 5. 停留点后处理

### 按停留时间过滤
```python
# 过滤短停留
long_stops = stops[stops['duration'] > timedelta(minutes=10)]
```

### 按停留位置聚类
```python
# 使用空间聚类
from sklearn.cluster import DBSCAN

coords = stops.get_coordinates()
clustering = DBSCAN(eps=50, min_samples=2).fit(coords)
stops['cluster'] = clustering.labels_
```

### 计算停留次数
```python
# 按日期分组统计
stops['date'] = stops['start_time'].dt.date
daily_stops = stops.groupby('date').size()
```

## 6. 使用停留分割轨迹

```python
from movingpandas import TrajectorySplitter

# 使用停留检测结果分割
splitter = TrajectorySplitter(traj)

# 按停留点分割
sub_trajs = splitter.split(stops_gdf=stops)

# 处理每个子轨迹
for i, sub_traj in enumerate(sub_trajs):
    print(f"子轨迹 {i}: {len(sub_traj.df)} 点")
```

### 分离移动和停留段
```python
# 获取移动段
moving_segments = traj.df[~traj.df.index.isin(stops.index)]
```

## 7. 可视化停留

```python
# 绘制轨迹和停留点
ax = traj.plot(style='moving')
stops.plot(ax=ax, color='red', markersize=50)

# 绘制停留时长
stops.hv_plot(z_color='duration')
```

## 8. 完整示例

```python
from datetime import timedelta
import movingpandas as mpd
from movingpandas import TrajectoryStopDetector, TrajectorySplitter

# 1. 加载数据
traj = mpd.Trajectory(gdf, traj_id=1)

# 2. 检测停留
detector = TrajectoryStopDetector(
    traj,
    min_duration=timedelta(minutes=5),
    max_distance=30
)
stops = detector.detect_stops()

# 3. 分析停留
print(f"停留次数: {len(stops)}")
print(f"总停留时长: {stops['duration'].sum()}")

# 4. 按停留点分割
splitter = TrajectorySplitter(traj)
sub_trajs = splitter.split(stops_gdf=stops)

# 5. 处理每个段
for i, st in enumerate(sub_trajs):
    duration = st.get_duration()
    distance = st.get_distance()
    print(f"段 {i}: 时长={duration}, 距离={distance}")
```

## 9. 批量停留检测

```python
from movingpandas import TrajectoryCollection

tc = TrajectoryCollection(gdf, traj_id_col="traj_id")

all_stops = []
for traj in tc.trajectories:
    detector = TrajectoryStopDetector(traj, min_duration=timedelta(minutes=5))
    stops = detector.detect_stops()
    stops['traj_id'] = traj.id
    all_stops.append(stops)

# 合并所有停留点
all_stops = pd.concat(all_stops)
```

## 10. 注意事项

1. **CRS 影响距离**: 确保 CRS 正确，距离单位应该是米
2. **时间精度**: 停留检测依赖于时间精度
3. **噪声数据**: 先清洗轨迹再检测停留
4. **阈值选择**: 根据应用场景选择合适的阈值

```python
# 推荐参数组合

# 车辆追踪
min_duration=timedelta(minutes=5)
max_distance=50

# 行人追踪
min_duration=timedelta(minutes=2)
max_distance=20

# 动物追踪
min_duration=timedelta(minutes=1)
max_distance=10
```