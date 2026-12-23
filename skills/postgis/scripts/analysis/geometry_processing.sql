-- ============================================================
-- 几何处理模板
-- Geometry Processing Template
-- ============================================================

-- ============================================================
-- 1. 合并 (Union)
-- Union Operations
-- ============================================================

-- 两个几何合并
SELECT ST_Union(geom1, geom2);

-- 多个几何合并
SELECT ST_Union(ST_Collect(geom))
FROM locations;

-- 并集（保留内部边界）
SELECT ST_Union(geom)
FROM overlapping_polygons;

-- 融合（相同属性聚合）
SELECT
    category,
    ST_Union(geom) AS geom
FROM regions
GROUP BY category;

-- ============================================================
-- 2. 交集 (Intersection)
-- Intersection Operations
-- ============================================================

-- 计算交集
SELECT ST_Intersection(geom1, geom2);

-- 交集面积
SELECT ST_Area(
    ST_Intersection(geom1, geom2)
);

-- 多重交集分析
SELECT
    a.id AS a_id,
    b.id AS b_id,
    ST_Intersection(a.geom, b.geom) AS intersection
FROM polygons a
CROSS JOIN polygons b
WHERE a.id < b.id
AND ST_Intersects(a.geom, b.geom);

-- ============================================================
-- 3. 差集 (Difference)
-- Difference Operations
-- ============================================================

-- A 减去 B
SELECT ST_Difference(geom1, geom2);

-- 裁剪到边界
SELECT ST_Difference(
    geom,
    ST_GeomFromText('POLYGON((0 0, 100 0, 100 100, 0 100, 0 0))', 4326)
);

-- ============================================================
-- 4. 对称差集 (Symmetric Difference)
-- Symmetric Difference
-- ============================================================

SELECT ST_SymDifference(geom1, geom2);

-- ============================================================
-- 5. 缓冲 (Buffer)
-- Buffer Operations
-- ============================================================

-- 正缓冲（扩大）
SELECT ST_Buffer(geom, 1000);

-- 负缓冲（缩小）
SELECT ST_Buffer(geom, -1000);

-- 单侧缓冲
SELECT ST_Buffer(geom, 1000, 'left_side');

-- 端点样式
SELECT ST_Buffer(geom, 1000, 'end_cap_style=round');
SELECT ST_Buffer(geom, 1000, 'end_cap_style=square');

-- 角点样式
SELECT ST_Buffer(geom, 1000, 'join_style=mitre');
SELECT ST_Buffer(geom, 1000, 'join_style=round');

-- ============================================================
-- 6. 简化 (Simplification)
-- Simplification Operations
-- ============================================================

-- 快速简化（可能有自交）
SELECT ST_Simplify(geom, 0.01);

-- 保拓扑简化
SELECT ST_SimplifyPreserveTopology(geom, 0.01);

-- 线简化（保留关键点）
SELECT ST_SimplifyVW(geom, 0.01);

-- ============================================================
-- 7. 分割 (Split)
-- Split Operations
-- ============================================================

-- 按线分割点
SELECT ST_Split(point.geom, line.geom)
FROM points point
JOIN lines line ON ST_Intersects(point.geom, line.geom);

-- 按线分割面
SELECT ST_Split(polygon.geom, line.geom)
FROM polygons polygon
JOIN lines line ON ST_Intersects(polygon.geom, line.geom);

-- ============================================================
-- 8. 翻转与旋转
-- Flip and Rotate
-- ============================================================

-- 翻转坐标
SELECT ST_FlipCoordinates(geom);

-- 旋转（绕原点）
SELECT ST_Rotate(geom, 3.14159 / 4);  -- 45 度

-- 绕点旋转
SELECT ST_Rotate(
    geom,
    3.14159 / 4,
    ST_MakePoint(116.4, 39.9)  -- 旋转中心
);

-- ============================================================
-- 9. 缩放与平移
-- Scale and Translate
-- ============================================================

-- 缩放
SELECT ST_Scale(geom, 2, 2);           -- 等比
SELECT ST_Scale(geom, 2, 1);          -- X 方向 2 倍
SELECT ST_Scale(geom, 2, 2, 1.5);      -- 3D 缩放

-- 平移
SELECT ST_Translate(geom, 0.1, 0.1);   -- 平面平移
SELECT ST_Translate(geom, 0.1, 0.1, 10);  -- 3D 平移

-- ============================================================
-- 10. 边界处理
-- Boundary Handling
-- ============================================================

-- 获取边界
SELECT ST_Boundary(geom);

-- 边界框
SELECT ST_Envelope(geom);

-- 边界框角点
SELECT
    ST_Envelope(geom) AS bbox,
    ST_Point(ST_XMin(geom), ST_YMin(geom)) AS sw,
    ST_Point(ST_XMax(geom), ST_YMax(geom)) AS ne
FROM locations;

-- ============================================================
-- 11. 凹凸包
-- Convex and Concave Hull
-- ============================================================

-- 凸包
SELECT ST_ConvexHull(ST_Collect(geom))
FROM locations;

-- 凹包（Alpha Shape）
SELECT ST_ConcaveHull(ST_Collect(geom), 0.5);  -- 0.5 = 平滑度

-- ============================================================
-- 12. 三角化与细分
-- Triangulation and Subdivision
-- ============================================================

-- Delaunay 三角化
SELECT ST_DelaunayTriangulation(geom);

-- 细分
SELECT ST_Subdivide(geom, 100);  -- 最大顶点数

-- ============================================================
-- 13. 几何收集
-- Geometry Collection
-- ============================================================

-- 收集
SELECT ST_Collect(geom)
FROM locations;

-- 多点收集
SELECT ST_Multi(ST_Collect(geom))
FROM locations;

-- 转 Multi
SELECT ST_Multi(geom)
FROM locations
WHERE ST_GeometryType(geom) = 'ST_Point';

-- ============================================================
-- 14. 几何验证
-- Geometry Validation
-- ============================================================

-- 检查有效性
SELECT
    id,
    ST_IsValid(geom) AS is_valid
FROM locations;

-- 获取无效原因
SELECT
    id,
    ST_IsValidReason(geom)
FROM locations
WHERE NOT ST_IsValid(geom);

-- 修复无效几何
SELECT ST_MakeValid(geom)
FROM invalid_geometries;