# 支持的数据格式

本文档介绍 3D Tiles 转换支持的输入输出格式。

## 输入格式

### GLB / GLTF

| 属性 | 说明 |
|------|------|
| 扩展名 | .glb, .gltf |
| 说明 | glTF 二进制格式 |
| 版本 | glTF 2.0 |
| 应用场景 | BIM 模型、CAD 导出、通用 3D 模型 |

**要求：**
- 坐标应为 Y-up
- 建议使用 Draco 压缩
- 纹理建议使用 KTX2

### LAS / LAZ

| 属性 | 说明 |
|------|------|
| 扩展名 | .las, .laz |
| 说明 | LiDAR 点云数据 |
| 版本 | LAS 1.2 - 1.4 |
| 应用场景 | 地形测量、点云可视化 |

**元数据支持：**
-Classification (分类)
-Intensity (强度)
-ReturnNumber (回波数)
-RGB 颜色

### OBJ

| 属性 | 说明 |
|------|------|
| 扩展名 | .obj |
| 说明 | Wavefront OBJ 格式 |
| 应用场景 | 通用模型导入 |

**要求：**
- 需要配套 .mtl 文件用于材质
- 建议转换为 GLB

### GeoJSON

| 属性 | 说明 |
|------|------|
| 扩展名 | .geojson, .json |
| 说明 | 矢量地理数据 |
| 应用场景 | 建筑轮廓、道路、区域 |

**支持的几何类型：**
- Point
- LineString
- Polygon
- MultiPoint
- MultiLineString
- MultiPolygon

### OSGB

| 属性 | 说明 |
|------|------|
| 扩展名 | .osgb |
| 说明 | 倾斜摄影测量数据 |
| 应用场景 | 实景三维 |

**特点：**
- 包含纹理信息
- 通常需要 osgb2tiles3 转换

### CityGML

| 属性 | 说明 |
|------|------|
| 扩展名 | .gml, .citygml |
| 说明 | 城市模型数据 |
| 版本 | CityGML 2.0 |
| 应用场景 | 城市规划、建筑信息模型 |

## 输出格式

### B3DM (Batched 3D Model)

| 属性 | 说明 |
|------|------|
| 扩展名 | .b3dm |
| 说明 | 批量 3D 模型 |
| 应用场景 | 建筑、设施等具有多个特征的模型 |

**特点：**
- 支持批量渲染
- 内嵌属性数据

### Pnts (Points)

| 属性 | 说明 |
|------|------|
| 扩展名 | .pnts |
| 说明 | 点云数据 |
| 应用场景 | LiDAR 点云可视化 |

### I3S (Indexed 3D Scene)

| 属性 | 说明 |
|------|------|
| 扩展名 | .json + .bin |
| 说明 | Indexed 3D Scene |
| 应用场景 | ArcGIS 集成 |

### CMP (Composite)

| 属性 | 说明 |
|------|------|
| 扩展名 | .cmp |
| 说明 | 复合瓦片 |
| 应用场景 | 多类型数据组合 |

## 格式选择建议

| 数据类型 | 推荐输出格式 |
|----------|---------------|
| 建筑模型 | B3DM |
| 点云 | Pnts |
| 倾斜摄影 | B3DM (OSGB 转换) |
| 城市模型 | B3DM |
| 地形 | heightmap 或 quantized-mesh |

## 坐标系

### 3D Tiles 坐标系

3D Tiles 使用 ECEF (Earth-Centered, Earth-Fixed) 坐标系：

- 原点：地球质心
- X 轴：赤道与本初子午线交点方向
- Z 轴：北极方向
- Y 轴：满足右手坐标系

### 坐标转换

| 源坐标系 | 目标坐标系 | 工具 |
|----------|------------|------|
| 本地坐标 | ECEF | py3dtilers |
| WGS84 | ECEF | pyproj |
| 投影坐标 | WGS84 | pyproj |

### 常用 SRID

| SRID | 说明 |
|------|------|
| 4326 | WGS84 经纬度 |
| 3857 | Web Mercator |
| 4490 | CGCS2000 |
| 32650 | UTM Zone 50N |
| 32649 | UTM Zone 49N |