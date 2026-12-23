# 轨迹数据加载

## 支持的格式

### 1. GPX (GPS Exchange Format)

```python
from movingpandas.io import mvd_reader

# 从 GPX 文件加载
gdf = mvd_reader.read_gpx("track.gpx")
```

GPX 文件通常包含 tracks 和 routes，可自动解析。

### 2. CSV/文本文件

```python
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

# 读取 CSV
df = pd.read_csv("data.csv")

# 方案 1: 使用movingpandas
gdf = mvd_reader.read_csv(
    "data.csv",
    t="timestamp",
    x="lon",
    y="lat",
    crs="EPSG:4326"
)

# 方案 2: 手动创建
df["timestamp"] = pd.to_datetime(df["timestamp"])
geometry = [Point(xy(row["lon"], row["lat"]) for idx, row in df.iterrows()]
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
```

#### CSV 列名映射
| 必需列 | 说明 |
|--------|------|
| t | 时间戳 |
| x | X坐标 (经度) |
| y | Y坐标 (纬度) |

| 可选列 | 说明 |
|--------|------|
| traj_id | 轨迹ID |
| obj_id | 物体ID |

### 3. GeoPackage

```python
gdf = mvd_reader.read_geopackage("data.gpkg")
# 或
gdf = gpd.read_file("data.gpkg")
```

### 4. GeoJSON

```python
gdf = mvd_reader.read_geojson("data.geojson")
# 或
gdf = gpd.read_file("data.geojson")
```

### 5. Parquet

```python
gdf = gpd.read_parquet("data.parquet")
```

### 6. 从数据库加载

```python
import geopandas as gpd

# 从 PostGIS
gdf = gpd.read_postgis("SELECT * FROM tracks", con, geom_col="geometry")
```

## 时间戳处理

### 时间格式转换
```python
# 常见格式
pd.to_datetime(df["timestamp"])

# 指定格式
pd.to_datetime(df["timestamp"], format="%Y-%m-%d %H:%M:%S")

# 自动推断
pd.to_datetime(df["timestamp"], infer_datetime_format=True)
```

### 时间时区
```python
# 转换为UTC
df["timestamp"] = pd.to_datetime(df["timestamp"]).dt.tz_localize("UTC")

# 转换为本地时区
df["timestamp"] = pd.to_datetime(df["timestamp"]).dt.tz_convert("Asia/Shanghai")
```

## 创建轨迹前的检查

```python
# 1. 检查CRS
print(gdf.crs)

# 2. 检查时间列
print(gdf["t"].dtype)

# 3. 排序
gdf = gdf.sort_values("t")

# 4. 重置索引
gdf = gdf.reset_index(drop=True)
```

## 示例: 从真实数据加载

```python
import pandas as pd
import geopandas as gpd
import movingpandas as mpd
from shapely.geometry import Point
from datetime import datetime

# 示例 CSV 数据
csv_data = """timestamp,lat,lon,device_id
2024-01-01 08:00:00,31.2,121.5,001
2024-01-01 08:05:00,31.21,121.51,001
2024-01-01 08:10:00,31.22,121.52,001
"""

# 保存测试数据
with open("test.csv", "w") as f:
    f.write(csv_data)

# 加载
df = pd.read_csv("test.csv")
gdf = mpd.read_csv(
    "test.csv",
    t="timestamp",
    x="lon",
    y="lat"
)

# 创建轨迹
traj = mpd.Trajectory(gdf, traj_id=1)

print(f"轨迹点数: {len(traj.df)}")
print(f"总距离: {traj.get_distance()}")
print(f"时间范围: {traj.df['t'].min()} - {traj.df['t'].max()}")
```

## 批量加载

```python
import glob
import pandas as pd
import geopandas as gpd
import movingpandas as mpd
from movingpandas import TrajectoryCollection

# 加载多个文件
files = glob.glob("tracks/*.csv")
gdfs = []

for f in files:
    gdf = mpd.read_csv(f, t="timestamp", x="lon", y="lat")
    gdfs.append(gdf)

# 合并
all_gdf = pd.concat(gdfs)

# 创建轨迹集合
tc = TrajectoryCollection(all_gdf, traj_id_col="traj_id")
```