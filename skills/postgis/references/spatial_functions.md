# PostGIS 空间函数速查

## 几何构造函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Point(x, y)` | 创建点 | `ST_Point(116.4, 39.9)` |
| `ST_MakePoint(x, y)` | 创建点 | `ST_MakePoint(116.4, 39.9)` |
| `ST_LineFromText(wkt)` | 从 WKT 创建线 | `ST_LineFromText('LINESTRING(0 0, 1 1)')` |
| `ST_PolygonFromText(wkt)` | 从 WKT 创建面 | `ST_PolygonFromText('POLYGON((0 0, 1 0, 1 1, 0 0))')` |
| `ST_GeomFromText(wkt, srid)` | 从 WKT 创建几何 | `ST_GeomFromText('POINT(0 0)', 4326)` |
| `ST_GeomFromGeoJSON(json)` | 从 GeoJSON 创建 | `ST_GeomFromGeoJSON('{"type":"Point"}')` |
| `ST_MakeLine(geom1, geom2)` | 创建线 | `ST_MakeLine(p1, p2)` |
| `ST_MakePolygon(linestring)` | 从线创建面 | `ST_MakePolygon(exterior_ring)` |
| `ST_Collect(geom_array)` | 收集几何 | `ST_Collect(geom_array)` |
| `ST_Multi(geom)` | 转多几何 | `ST_Multi(geom)` |

## 几何属性函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_X(geom)` | 获取 X 坐标 | `ST_X(geom)` |
| `ST_Y(geom)` | 获取 Y 坐标 | `ST_Y(geom)` |
| `ST_Z(geom)` | 获取 Z 坐标 | `ST_Z(geom)` |
| `ST_M(geom)` | 获取 M 值 | `ST_M(geom)` |
| `ST_GeometryType(geom)` | 几何类型 | `ST_GeometryType(geom)` |
| `ST_Dimension(geom)` | 维度 | `ST_Dimension(geom)` |
| `ST_NumPoints(geom)` | 点数量 | `ST_NumPoints(line)` |
| `ST_NumGeometries(geom)` | 子几何数量 | `ST_NumGeometries(multi)` |
| `ST_IsEmpty(geom)` | 是否为空 | `ST_IsEmpty(geom)` |
| `ST_IsValid(geom)` | 是否有效 | `ST_IsValid(geom)` |
| `ST_SRID(geom)` | 获取 SRID | `ST_SRID(geom)` |
| `ST_SetSRID(geom, srid)` | 设置 SRID | `ST_SetSRID(geom, 4326)` |

## 空间度量函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Distance(geom1, geom2)` | 距离 | `ST_Distance(p1, p2)` |
| `ST_Length(geom)` | 长度 | `ST_Length(line)` |
| `ST_Area(geom)` | 面积 | `ST_Area(polygon)` |
| `ST_Perimeter(geom)` | 周长 | `ST_Perimeter(polygon)` |
| `ST_Azimuth(point1, point2)` | 方位角 | `ST_Azimuth(p1, p2)` |

## 空间关系函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Intersects(geom1, geom2)` | 是否相交 | `ST_Intersects(g1, g2)` |
| `ST_Contains(geom1, geom2)` | 是否包含 | `ST_Contains(poly, point)` |
| `ST_Within(geom1, geom2)` | 是否在被内 | `ST_Within(point, poly)` |
| `ST_Touches(geom1, geom2)` | 是否相切 | `ST_Touches(g1, g2)` |
| `ST_Crosses(geom1, geom2)` | 是否穿越 | `ST_Crosses(line1, line2)` |
| `ST_Overlaps(geom1, geom2)` | 是否重叠 | `ST_Overlaps(poly1, poly2)` |
| `ST_Equals(geom1, geom2)` | 是否相等 | `ST_Equals(g1, g2)` |
| `ST_Disjoint(geom1, geom2)` | 是否不相交 | `ST_Disjoint(g1, g2)` |
| `ST_DWithin(geom1, geom2, dist)` | 距离内 | `ST_DWithin(p1, p2, 1000)` |
| `ST_Relate(geom1, geom2, pattern)` | DE-9IM 关系 | `ST_Relate(g1, g2, 'T********')` |

## 几何处理函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Union(geom1, geom2)` | 并集 | `ST_Union(g1, g2)` |
| `ST_Intersection(geom1, geom2)` | 交集 | `ST_Intersection(g1, g2)` |
| `ST_Difference(geom1, geom2)` | 差集 | `ST_Difference(g1, g2)` |
| `ST_SymDifference(geom1, geom2)` | 对称差 | `ST_SymDifference(g1, g2)` |
| `ST_Buffer(geom, dist)` | 缓冲 | `ST_Buffer(geom, 100)` |
| `ST_Simplify(geom, tolerance)` | 简化 | `ST_Simplify(geom, 0.01)` |
| `ST_ConvexHull(geom)` | 凸包 | `ST_ConvexHull(geom)` |
| `ST_Centroid(geom)` | 质心 | `ST_Centroid(geom)` |
| `ST_Envelope(geom)` | 边界框 | `ST_Envelope(geom)` |
| `ST_Boundary(geom)` | 边界 | `ST_Boundary(geom)` |
| `ST_Rotate(geom, angle)` | 旋转 | `ST_Rotate(geom, 0.5)` |
| `ST_Scale(geom, fx, fy)` | 缩放 | `ST_Scale(geom, 2, 2)` |
| `ST_Translate(geom, dx, dy)` | 平移 | `ST_Translate(geom, 0.1, 0.1)` |
| `ST_FlipCoordinates(geom)` | 翻转坐标 | `ST_FlipCoordinates(geom)` |

## 坐标转换函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Transform(geom, srid)` | 投影转换 | `ST_Transform(geom, 3857)` |
| `ST_AsText(geom)` | 转 WKT | `ST_AsText(geom)` |
| `ST_AsGeoJSON(geom)` | 转 GeoJSON | `ST_AsGeoJSON(geom)` |
| `ST_AsGML(geom)` | 转 GML | `ST_AsGML(geom)` |
| `ST_AsKML(geom)` | 转 KML | `ST_AsKML(geom)` |
| `ST_AsSVG(geom)` | 转 SVG | `ST_AsSVG(geom)` |
| `ST_AsBinary(geom)` | 转 WKB | `ST_AsBinary(geom)` |
| `ST_FromGML(gml)` | 从 GML | `ST_FromGML(gml)` |
| `ST_Force2D(geom)` | 强制 2D | `ST_Force2D(geom)` |
| `ST_Force3D(geom)` | 强制 3D | `ST_Force3D(geom)` |

## 空间聚合函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_Extent(geom)` | 边界框聚合 | `ST_Extent(geom)` |
| `ST_Union(geom_array)` | 并集聚合 | `ST_Union(geom)` |
| `ST_Collect(geom_array)` | 收集聚合 | `ST_Collect(geom)` |

## 向量瓦片函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_AsMVT(geom, name)` | 生成 MVT | `ST_AsMVT(geom, 'layer')` |
| `ST_AsMVTGeom(geom, extent)` | 预处理 MVT | `ST_AsMVTGeom(geom, tile)` |
| `ST_TileEnvelope(z, x, y)` | 瓦片边界 | `ST_TileEnvelope(0, 0, 0)` |

## 空间分析函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_ClusterKMeans(geom, k)` | K-means 聚类 | `ST_ClusterKMeans(geom, 5)` |
| `ST_ClusterDBSCAN(geom, eps, min)` | DBSCAN 聚类 | `ST_ClusterDBSCAN(geom, 500, 3)` |
| `ST_ClusterWithin(geom, dist)` | 距离聚类 | `ST_ClusterWithin(geom, 100)` |
| `ST_ClusterIntersecting(geom)` | 连接聚类 | `ST_ClusterIntersecting(geom)` |
| `ST_VoronoiDiagram(geom)` | Voronoi 图 | `ST_VoronoiDiagram(geom)` |
| `ST_DelaunayTriangulation(geom)` | 三角化 | `ST_DelaunayTriangulation(geom)` |
| `ST_Subdivide(geom, max_vertices)` | 细分 | `ST_Subdivide(geom, 256)` |
| `ST_Split(geom, blade)` | 分割 | `ST_Split(poly, line)` |
| `ST_MakeValid(geom)` | 修复几何 | `ST_MakeValid(invalid_geom)` |

## 边界访问函数

| 函数 | 说明 | 示例 |
|------|------|------|
| `ST_StartPoint(geom)` | 起点 | `ST_StartPoint(line)` |
| `ST_EndPoint(geom)` | 终点 | `ST_EndPoint(line)` |
| `ST_PointN(geom, n)` | 第 N 个点 | `ST_PointN(line, 1)` |
| `ST_ExteriorRing(geom)` | 外边界 | `ST_ExteriorRing(poly)` |
| `ST_InteriorRingN(geom, n)` | 第 N 个内边界 | `ST_InteriorRingN(poly, 1)` |
| `ST_NumInteriorRings(geom)` | 内边界数量 | `ST_NumInteriorRings(poly)` |
| `ST_DumpPoints(geom)` | 提取所有点 | `ST_DumpPoints(geom)` |
| `ST_Dump(geom)` | 分解几何 | `ST_Dump(multi)` |