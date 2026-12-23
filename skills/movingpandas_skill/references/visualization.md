# 轨迹可视化

## 1. Matplotlib 静态图

```python
traj.plot()
```

### 基本用法
```python
# 默认plot
ax = traj.plot()

# 自定义样式
ax = traj.plot(
    style='speed',        # 按速度着色
    column='speed',
    colormap='viridis',
    markersize=5,
    alpha=0.7
)
```

### 样式选项
```python
# 按速度着色
traj.plot(style='speed')

# 按方向着色
traj.plot(style='direction')

# 按时间着色 (默认)
traj.plot(style='time')

# 轨迹线
traj.plot(style='line')
```

### 标注
```python
ax = traj.plot()
ax.set_title("轨迹")
ax.set_xlabel("经度")
ax.set_ylabel("纬度")

# 添加图例
from matplotlib.lines import Line2D
legend_elements = [
    Line2D([0], [0], color='blue', label='轨迹')
]
ax.legend(handles=legend_elements)
```

## 2. Folium 交互地图

```python
import folium

m = traj.to_folium()
m.save("trajectory.html")
```

### 基本用法
```python
# 创建地图并添加轨迹
m = traj.to_folium(
    style='blue',        # 轨迹线颜色
    weight=3,          # 线宽
    opacity=0.8         # 透明度
)
```

### 添加更多元素
```python
# 添加起点/终点
from folium.plugins import MarkerCluster

m = traj.to_folium()

# 起点
start_point = traj.df.iloc[0]
folium.Marker(
    [start_point.geometry.y, start_point.geometry.x],
    popup="起点"
).add_to(m)

# 终点
end_point = traj.df.iloc[-1]
folium.Marker(
    [end_point.geometry.y, end_point.geometry.x],
    popup="终点"
).add_to(m)
```

### 添加停留点
```python
# 添加停留检测结果
stops = detector.detect_stops()

for idx, stop in stops.iterrows():
    folium.CircleMarker(
        [stop.geometry.y, stop.geometry.x],
        radius=10,
        color='red',
        popup=f"停留: {stop['duration']}"
    ).add_to(m)
```

### 轨迹动画
```python
# 使用 TimeSliderChoropleth
from folium.plugins import TimestampedGeoJson

# 添加时间戳
geojson = traj.to_geojson()
TimestampedGeoJson(
    geojson,
    period="PT1M"  # 1分钟周期
).add_to(m)
```

## 3. GeoViews 交互图

```python
import holoviews as hv
import geoviews as gv

hv.extension('bokeh')
```

### 基本用法
```python
# 轨迹图
traj.hv_plot()

# 带底图
traj.hv_plot(basemap=True)
```

### 多轨迹图
```python
from movingpandas import TrajectoryCollection

tc = TrajectoryCollection(gdf, traj_id_col="traj_id")
tc.hv_plot()
```

### 时间动画
```python
# 轨迹动画
traj.hv_plot(
    animate=True,
    player=True
)
```

### 绑定其他图
```python
# 轨迹图 + 停留点
stops = detector.detect_stops()

(traj.hv_plot() * stops.hv_plot())
```

## 4. Plotly 交互图

```python
import plotly.express as px
import pandas as pd

# 转换为 DataFrame
df = traj.to_dataframe()
```

### 散点图
```python
# 轨迹散点
fig = px.scatter_mapbox(
    df,
    lat="lat",
    lon="lon",
    color="speed",
    zoom=10
)
fig.update_layout(mapbox_style="open-street-map")
```

### 线图
```python
# 轨迹线
fig = px.line_mapbox(
    df,
    lat="lat",
    lon="lon",
    zoom=10
)
```

## 5. 地图底图选择

```python
import contextily as ctx

# 添加底图
ax = traj.plot()
ctx.add_basemap(ax, source=ctx.providers.OpenStreetMap)

# 其他底图
ctx.add_basemap(ax, source=ctx.providers.Stamen.Terrain)
ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)
```

## 6. 多轨迹可视化

### TrajectoryCollection
```python
from movingpandas import TrajectoryCollection

tc = TrajectoryCollection(gdf, traj_id_col="traj_id")

# 所有轨迹
tc.plot()

# 按ID区分颜色
tc.plot(color='traj_id')
```

### 指定颜色
```python
colors = {'1': 'red', '2': 'blue', '3': 'green'}
for traj in tc.trajectories:
    traj.plot(color=colors.get(traj.id, 'gray'))
```

## 7. 输出格式

### 保存图像
```python
# Matplotlib
traj.plot()
plt.savefig("trajectory.png", dpi=300)
plt.close()

# Folium
m = traj.to_folium()
m.save("trajectory.html")
```

### 导出数据
```python
# GeoJSON
traj.to_geojson("trajectory.geojson")

# CSV
traj.df.to_csv("trajectory.csv")
```

## 8. 完整示例

```python
import folium
from folium.plugins import MarkerCluster

# 1. 创建地图
m = folium.Map(location=[31.2, 121.5], zoom_start=12)

# 2. 添加轨迹
traj.to_folium(m=m, color='blue', weight=3)

# 3. 添加停留点
stops = detector.detect_stops()
for idx, stop in stops.iterrows():
    folium.CircleMarker(
        location=[stop.geometry.y, stop.geometry.x],
        radius=10,
        color='red',
        popup=f"停留 {stop['duration']}"
    ).add_to(m)

# 4. 添加起点/终点
folium.Marker(
    [start.y, start.x],
    popup="起点",
    icon=folium.Icon(color='green')
).add_to(m)

folium.Marker(
    [end.y, end.x],
    popup="终点",
    icon=folium.Icon(color='red')
).add_to(m)

# 5. 保存
m.save("analysis.html")
```

## 9. 性能考虑

### 大数据量
```python
# 使用采样
if len(traj.df) > 10000:
    sampled = traj.df.iloc[::10]  # 每10个点取1个
    sampled.plot()
```