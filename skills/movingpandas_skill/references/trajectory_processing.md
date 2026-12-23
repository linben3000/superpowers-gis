# 轨迹处理

## 1. 轨迹分割 (TrajectorySplitter)

按时间、距离或速度将轨迹分割为子轨迹。

```python
from movingpandas import TrajectorySplitter

# 创建分割器
splitter = TrajectorySplitter(traj)
```

### 按时间间隔分割
```python
# 时间间隔超过阈值时分割
sub_trajs = splitter.split(time_gap=timedelta(minutes=5))

# 参数
# - time_gap: 时间间隔阈值
```

### 按距离分割
```python
# 点之间距离超过阈值时分割
sub_trajs = splitter.split(distance=100)

# 单位由 CRS 决定 (EPSG:4326 为度，通常转换为米)
```

### 按速度分割
```python
# 速度为0时分割 (停留检测后可结合使用)
sub_trajs = splitter.split(speed=0)
```

### 按停留点分割
```python
# 使用停留检测结果分割
stops = detector.detect_stops()
sub_trajs = splitter.split(stops_gdf=stops)
```

### 处理分割结果
```python
for i, sub_traj in enumerate(sub_trajs):
    print(f"子轨迹 {i}: {len(sub_traj.df)} 点")
    sub_traj.df.to_csv(f"sub_traj_{i}.csv")
```

## 2. 轨迹清洗 (TrajectoryCleaner)

去除异常值和噪声点。

```python
from movingpandas import TrajectoryCleaner

cleaner = TrajectoryCleaner(traj)
```

### 去除异常加速度
```python
# 基于加速度阈值
cleaner.remove_outliers(max_acceleration=10)  # m/s^2

# 移除加速度超过阈值的点
```

### 去除停留点
```python
# 移除静止点
cleaner.remove_stop_points()

# 参数
# - max_speed: 最大速度阈值 (m/s)
# - min_duration: 最短停留时间
```

### 去除边界异常点
```python
# 去除首尾异常点
cleaner.remove_gaps(gap=1)  # 移除前N个点
```

### 重置清洗
```python
# 撤销所有清洗操作
cleaner.df = cleaner.original_df
```

## 3. 轨迹平滑 (TrajectorySmoother)

使用滤波算法平滑轨迹。

```python
from movingpandas import TrajectorySmoother

smoother = TrajectorySmoother(traj)
```

### Kalman 平滑
```python
# 使用 Kalman 滤波平滑
smoothed_traj = smoother.kalman_smooth()

# 参数 (可选)
# - measure_noise: 测量噪声
# - process_noise: 过程噪声
# - n_samples: 采样数
```

### 可移动平均平滑
```python
# 简单移动平均
smoothed_traj = smoother.moving_average(window=5)
```

### 重采样
```python
# 重采样到固定时间间隔
smoothed_traj = smoother.resample(delta=timedelta(seconds=10))
```

## 4. 轨迹泛化 (TrajectoryGeneralizer)

减少轨迹点数量，简化表示。

```python
from movingpandas import TrajectoryGeneralizer

gen = TrajectoryGeneralizer(traj)
```

### Douglas-Peucker 算法
```python
# 空间泛化
generalized = gen.douglas_peucker(epsilon=0.001)

# 参数
# - epsilon: 容差阈值 (与 CRS 单位相同)
```

### 时间泛化
```python
# 基于时间间隔泛化
generalized = gen.temporal(interval=timedelta(minutes=1))
```

### 时空泛化
```python
# 组合时空泛化
generalized = gen.spatiotemporal(
    epsilon=0.001,
    interval=timedelta(minutes=1)
)
```

## 5. 轨迹聚合 (TrajectoryAggregator)

聚合多个轨迹。

```python
from movingpandas import TrajectoryAggregator
from movingpandas import TrajectoryCollection

agg = TrajectoryAggregator(tc)  # TrajectoryCollection
```

### 时间聚合
```python
# 按小时聚合
hourly = agg.time_cluster(time_interval=timedelta(hours=1))
```

### 空间聚合 (网格)
```python
# 网格聚合
grid = agg.space_cluster(grid_size=100)  # 网格大小 (米)
```

### 时空聚合
```python
# 组合时空
st_agg = agg.spacetime_cluster(
    time_interval=timedelta(hours=1),
    grid_size=100
)
```

### 核心点提取
```python
# 提取轨迹核心点
core_points = agg.extract_dense_points(grid_size=50)
```

## 6. 轨迹合并

### 合并多个轨迹
```python
# 水平合并
merged = traj.concat([traj1, traj2])

# 结果按时间排序
```

### 合并整个集合
```python
from movingpandas import TrajectoryCollection

tc = TrajectoryCollection(gdf, traj_id_col="traj_id")
merged_traj = tc.concatenate()
```

## 7. 常用处理流程

### 完整清洗流程
```python
from movingpandas import (
    Trajectory,
    TrajectoryCleaner,
    TrajectorySmoother,
    TrajectorySplitter,
)

# 1. 原始轨迹
traj = Trajectory(gdf, traj_id=1)

# 2. 去除异常点
cleaner = TrajectoryCleaner(traj)
cleaner.remove_outliers(max_acceleration=10)
cleaned_traj = cleaner.get_cleaned()

# 3. 平滑
smoother = TrajectorySmoother(cleaned_traj)
smoothed_traj = smoother.kalman_smooth()

# 4. 泛化
gen = TrajectoryGeneralizer(smoothed_traj)
generalized = gen.douglas_peucker(epsilon=0.001)

print(f"原始点数: {len(traj.df)}")
print(f"清洗后: {len(cleaned_traj.df)}")
print(f"平滑后: {len(smoothed_traj.df)}")
print(f"泛化后: {len(generalized.df)}")
```

### 分割处理流程
```python
# 1. 检测停留点
detector = TrajectoryStopDetector(traj, min_duration=timedelta(minutes=10))
stops = detector.detect_stops()

# 2. 按停留点分割
splitter = TrajectorySplitter(traj)
sub_trajs = splitter.split(stops_gdf=stops)

# 3. 处理每个子轨迹
for i, st in enumerate(sub_trajs):
    print(f"轨迹段 {i}: {len(st.df)} 点")
```

## 8. 性能优化

### 多进程处理
```python
from concurrent.futures import ProcessPoolExecutor

def process_trajectory(traj):
    cleaner = TrajectoryCleaner(traj)
    cleaner.remove_outliers(max_acceleration=10)
    return cleaner.get_cleaned()

# 并行处理
with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_trajectory, trajectories))
```

### 批量处理
```python
# 使用 TrajectoryCollection 批量处理
tc = TrajectoryCollection(gdf, traj_id_col="traj_id")

# 批量清洗
cleaned_tcs = []
for traj in tc.trajectories:
    cleaner = TrajectoryCleaner(traj)
    cleaned_tcs.append(cleaner.get_cleaned())
```