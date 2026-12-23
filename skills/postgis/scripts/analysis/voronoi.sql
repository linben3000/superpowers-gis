-- ============================================================
-- Voronoi 图与凸包模板
-- Voronoi Diagram and Convex Hull Template
-- ============================================================

-- ============================================================
-- 1. Voronoi 图
-- Voronoi Diagram
-- ============================================================

-- 基础 Voronoi 图
SELECT ST_VoronoiDiagram(
    ST_Collect(geom)
) AS voronoi
FROM locations;

-- 带容差的 Voronoi 图
SELECT ST_VoronoiDiagram(
    ST_Collect(geom),
    0.01  -- 容差
) AS voronoi
FROM locations;

-- 带边界的 Voronoi 图
SELECT ST_VoronoiDiagram(
    ST_Collect(geom),
    0.0,
    ST_GeomFromText('POLYGON((-180 -90, 180 -90, 180 90, -180 90, -180 -90))', 4326)
) AS voronoi
FROM locations;

-- ============================================================
-- 2. 凸包
-- Convex Hull
-- ============================================================

-- 基础凸包
SELECT ST_ConvexHull(
    ST_Collect(geom)
) AS convex_hull
FROM locations;

-- 3D 凸包
SELECT ST_ConvexHull(
    ST_Collect(geom)
) AS convex_hull_3d
FROM point_cloud;

-- 缓冲后的凸包
SELECT ST_ConvexHull(
    ST_Buffer(
        ST_Collect(geom),
        1000  -- 1km 缓冲
    )
) AS buffered_hull
FROM locations;

-- ============================================================
-- 3. 边界
-- Boundary
-- ============================================================

-- 几何边界
SELECT ST_Boundary(geom) AS boundary
FROM polygons;

-- 外边界
SELECT ST_ExteriorRing(geom) AS exterior
FROM polygons;

-- 内边界（孔洞）
SELECT ST_InteriorRingN(geom, 1) AS hole
FROM polygons
WHERE ST_NumInteriorRings(geom) > 0;

-- ============================================================
-- 4. 边界框
-- Bounding Box
-- ============================================================

-- 边界框
SELECT ST_Envelope(geom) AS envelope
FROM locations;

-- 边界框中心
SELECT ST_Centroid(ST_Envelope(geom)) AS center
FROM locations;

-- 边界框角点
SELECT
    ST_Point(
        ST_XMin(geom),
        ST_YMin(geom)
    ) AS sw_corner,
    ST_Point(
        ST_XMax(geom),
        ST_YMax(geom)
    ) AS ne_corner
FROM (
    SELECT ST_Envelope(geom) AS geom
    FROM locations
) sub;

-- ============================================================
-- 5. 几何处理
-- Geometry Processing
-- ============================================================

-- 合并多个几何
SELECT ST_Union(geom1, geom2);
SELECT ST_Union(ST_Collect(geom_array));

-- 交集
SELECT ST_Intersection(geom1, geom2);

-- 差集
SELECT ST_Difference(geom1, geom2);

-- 对称差集
SELECT ST_SymDifference(geom1, geom2);

-- 缓冲
SELECT ST_Buffer(geom, 1000);  -- 1000米

-- 简化
SELECT ST_Simplify(geom, 0.01);
SELECT ST_SimplifyPreserveTopology(geom, 0.01);

-- ============================================================
-- 6. 几何验证与修复
-- Geometry Validation and Repair
-- ============================================================

-- 检查几何有效性
SELECT
    id,
    name,
    geom,
    ST_IsValid(geom) AS is_valid,
    ST_IsValidReason(geom) AS reason
FROM locations;

-- 修复无效几何
SELECT ST_MakeValid(geom) AS geom
FROM invalid_geometries;

-- 修复自相交
SELECT ST_Buffer(geom, 0) AS geom
FROM self_intersecting_geoms;

-- ============================================================
-- 7. 分割与提取
-- Split and Extract
-- ============================================================

-- 按点分割线
SELECT ST_Split(line.geom, point.geom)
FROM lines line
JOIN points point
ON ST_Intersects(line.geom, point.geom);

-- 提取线起点/终点
SELECT
    ST_StartPoint(geom) AS start_point,
    ST_EndPoint(geom) AS end_point
FROM lines;

-- 提取点
SELECT ST_DumpPoints(geom) AS points
FROM lines;

-- 提取外边界
SELECT ST_ExteriorRing(geom) AS exterior
FROM polygons;

-- ============================================================
-- 8. 几何转换
-- Geometry Transformation
-- ============================================================

-- 坐标投影转换
SELECT ST_Transform(geom, 4326, 3857);

-- 类型转换
SELECT
    ST_Centroid(geom) AS centroid,      -- 点
    ST_Boundary(geom) AS boundary,      -- 线
    ST_Polygonize(geom) AS polygonized  -- 面

-- 维度转换
SELECT
    ST_Force2D(geom) AS 2d,
    ST_Force3D(geom) AS 3d,
    ST_Force4D(geom) AS 4d;

-- ============================================================
-- 9. 几何属性
-- Geometry Properties
-- ============================================================

SELECT
    ST_GeometryType(geom) AS type,
    ST_Dimension(geom) AS dimension,
    ST_NumPoints(geom) AS num_points,
    ST_NumGeometries(geom) AS num_geometries,
    ST_NumInteriorRings(geom) AS num_holes,
    ST_Area(geom) AS area,
    ST_Length(geom) AS length,
    ST_Perimeter(geom) AS perimeter;

-- ============================================================
-- 10. 空间填充
-- Spatial Filling
-- ============================================================

-- 在边界框内生成网格点
SELECT ST_Point(
    x, y
)
FROM generate_series(0, 100) AS x
CROSS JOIN generate_series(0, 100) AS y
WHERE ST_Contains(
    ST_Transform(
        ST_GeomFromText('POLYGON((0 0, 100 0, 100 100, 0 100, 0 0))', 4326),
        3857
    ),
    ST_Transform(ST_Point(x, y), 3857)
);

-- 生成六边形网格
SELECT ST_HexagonGrid(1000, ST_Envelope(geom))
FROM locations;