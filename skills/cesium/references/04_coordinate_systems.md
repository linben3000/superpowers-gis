# 坐标系转换参考

本文档介绍 3D Tiles 中使用的坐标系及转换方法。

## 坐标系概述

### ECEF (Earth-Centered, Earth-fixed)

3D Tiles 使用的笛卡尔坐标系：

- 原点：地球质心 (0, 0, 0)
- X 轴：赤道与本初子午线交点
- Z 轴：北极方向
- Y 轴：满足右手坐标系

### 经纬度 (WGS84)

常见的经纬度坐标：

```javascript
// 经纬度转 ECEF
const cartesian = Cesium.Cartesian3.fromDegrees(lon, lat, height);

// ECEF 转经纬度
const cartographic = Cesium.Cartographic.fromCartesian(cartesian);
```

## CesiumJS 坐标转换

### 坐标转换 API

```javascript
// 经纬度 -> 笛卡尔
Cesium.Cartesian3.fromDegrees(longitude, latitude, height)
Cesium.Cartesian3.fromRadians(longitude, latitude, height)

// 笛卡尔 -> 经纬度
Cesium.Cartographic.fromCartesian(cartesian)

// 笛卡尔 -> 屏幕坐标
Cesium.Cartesian3.fromCartesianToWindowCoordinates(scene, cartesian)

// 屏幕坐标 -> 笛卡尔
scene.camera.pickEllipsoid(windowPosition)
```

### 坐标数组

```javascript
// 一次性转换多个点
const positions = [
    116.4, 39.9, 0,
    121.5, 31.2, 0
];
const cartesian = Cesium.Cartesian3.fromDegreesArray(positions);

// 带高度
const positionsWithHeight = [
    116.4, 39.9, 100,
    121.5, 31.2, 200
];
const cartesian = Cesium.Cartesian3.fromDegreesArrayHeights(positionsWithHeight);
```

## pyproj 转换

### 安装

```bash
pip install pyproj
```

### 基本转换

```python
from pyproj import Transformer, CRS

# 创建转换器
transformer = Transformer.from_crs("EPSG:4490", "EPSG:4326", always_xy=True)

# 单点转换
x, y = transformer.transform(116.4, 39.9)

# 批量转换
xs = [116.4, 121.5]
ys = [39.9, 31.2]
x_new, y_new = transformer.transform(xs, ys)
```

### ECEF 转换

```python
from pyproj import CRS, Transformer

# WGS84 -> ECEF
wgs84 = CRS("EPSG:4326")
ecef = CRS("EPSG:4978")  # WGS84 ECEF

transformer = Transformer.from_crs(wgs84, ecef, always_xy=True)
x_ecef, y_ecef, z_ecef = transformer.transform(116.4, 39.9, 0)
```

## 常见 SRID 对照

| SRID | 名称 | 类型 |
|------|------|------|
| 4326 | WGS84 | 经纬度 |
| 3857 | Web Mercator | 投影 |
| 4490 | CGCS2000 | 经纬度 |
| 32649 | UTM Zone 49N | 投影 |
| 32650 | UTM Zone 50N | 投影 |
| 4978 | WGS84 ECEF | 地心地固 |
| 4979 | WGS84 ENU | 局部 East-North-Up |

### 中国常用坐标系

| 坐标系 | SRID | 说明 |
|--------|------|------|
| WGS84 (GPS) | 4326 | 全球通用 |
| CGCS2000 | 4490 | 中国大地2000 |
| Beijing 54 | 2433 | 北京54 |
| Xi'an 80 | 2442 | 西安80 |

## 本地坐标转 ECEF

### py3dtilers 自动处理

```bash
# py3dtilers 自动转换到 ECEF
py3dtilers model.glb -o tileset/
```

### 手动转换

```python
import pyproj
import numpy as np

def local_to_ecef(local_coords, origin_lon, origin_lat):
    """本地坐标转 ECEF"""
    # 创建局部 ENU 坐标系
    enu_crs = pyproj.CRS.from_proj4(
        f"+proj=latlong +datum=WGS84 +lon_0={origin_lon} +lat_0={origin_lat}"
    )
    ecef_crs = pyproj.CRS("EPSG:4978")

    transformer = pyproj.Transformer.from_crs(enu_crs, ecef_crs, always_xy=True)

    xs, ys, zs = local_coords
    return transformer.transform(xs, ys, zs)
```

### CesiumJS 中加载

```javascript
// 设置tileset 的原点
tileset.georeference = {
    originLongitude: 116.4,
    originLatitude: 39.9,
    originHeight: 0
};
```

## 坐标��换矩阵

### ENU 变换

```javascript
// 计算 ENU 变换矩阵
const center = Cesium.Cartesian3.fromDegrees(lon, lat);
const transform = Cesium.Transforms.eastNorthUpToFixedFrame(center);

// 逆变换
const inverse = Cesium.Matrix4.inverse(transform, new Cesium.Matrix4());

// 应用变换
const result = Cesium.Matrix4.multiplyByPoint(transform, position, new Cesium.Cartesian3());
```

## 常见问题

### Q: 位置偏移

**A**: 检查源数据坐标系是否正确，使用 pyproj 转换后再处理

### Q: 高度异常

**A**: 确认椭球体选择，WGS84 vs 当地大地水准面

### Q: 单位错误

**A**: 确认米 vs 像素，转换后统一单位

## 精度参考

| 坐标系 | 精度 | 适用范围 |
|--------|------|----------|
| WGS84 | 米级 | 全球 |
| CGCS2000 | 厘米级 | 中国 |
| 城市坐标系 | 毫米级 | 城市 |