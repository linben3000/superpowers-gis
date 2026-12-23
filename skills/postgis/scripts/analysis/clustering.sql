-- ============================================================
-- 聚类分析模板
-- Clustering Analysis Template
-- ============================================================

-- ============================================================
-- 1. K-means 聚类
-- K-means Clustering
-- ============================================================

-- 基础 K-means 聚类
SELECT
    id,
    name,
    geom,
    ST_ClusterKMeans(geom, 5) OVER () AS cluster_id
FROM locations;

-- 带权重的 K-means 聚类
SELECT
    id,
    name,
    population,
    geom,
    ST_ClusterKMeans(
        ST_Force4D(ST_Transform(ST_Force3D(geom), 4326)),
        10,
        max_radius := 300000  -- 300km
    ) OVER () AS cluster_id
FROM cities;

-- 聚类统计
SELECT
    cluster_id,
    COUNT(*) AS count,
    AVG(ST_X(ST_Centroid(ST_Collect(geom)))) AS avg_lon,
    AVG(ST_Y(ST_Centroid(ST_Collect(geom)))) AS avg_lat,
    ST_Collect(geom) AS cluster_geom
FROM (
    SELECT
        geom,
        ST_ClusterKMeans(geom, 5) OVER () AS cluster_id
    FROM locations
) sub
GROUP BY cluster_id;

-- ============================================================
-- 2. DBSCAN 聚类
-- DBSCAN Clustering
-- ============================================================

-- 基础 DBSCAN
SELECT
    id,
    name,
    geom,
    ST_ClusterDBSCAN(
        geom,
        eps := 1000,      -- 1km
        minpoints := 3    -- 最少 3 个点
    ) OVER () AS cluster_id
FROM locations;

-- 大范围 DBSCAN（使用投影坐标系）
SELECT
    id,
    name,
    geom,
    ST_ClusterDBSCAN(
        ST_Transform(geom, 3857),
        eps := 1000,
        minpoints := 5
    ) OVER () AS cluster_id
FROM locations;

-- DBSCAN 带噪声标记
SELECT
    id,
    name,
    geom,
    cluster_id,
    CASE WHEN cluster_id IS NULL THEN 'noise' ELSE 'cluster' END AS status
FROM (
    SELECT
        id, name, geom,
        ST_ClusterDBSCAN(geom, eps := 500, minpoints := 3) OVER () AS cluster_id
    FROM locations
) sub;

-- ============================================================
-- 3. 距离聚类
-- Distance-based Clustering
-- ============================================================

-- 指定距离的聚类
SELECT
    id,
    name,
    geom,
    ST_ClusterWithin(geom, 5000) OVER () AS cluster_id
FROM locations;

-- 连接的聚类（相交）
SELECT
    id,
    name,
    geom,
    ST_ClusterIntersecting(geom) OVER () AS cluster_id
FROM polygons;

-- ============================================================
-- 4. 聚类结果可视化
-- Cluster Visualization
-- ============================================================

-- 创建聚类中心表
CREATE TABLE cluster_centers AS
SELECT
    cluster_id,
    COUNT(*) AS count,
    ST_Centroid(ST_Collect(geom)) AS centroid,
    ST_Collect(geom) AS convex_hull
FROM (
    SELECT
        geom,
        ST_ClusterKMeans(geom, 10) OVER () AS cluster_id
    FROM locations
) sub
GROUP BY cluster_id;

-- 创建聚类边界
SELECT
    cluster_id,
    ST_ConvexHull(ST_Collect(geom)) AS boundary
FROM (
    SELECT
        geom,
        ST_ClusterKMeans(geom, 5) OVER () AS cluster_id
    FROM locations
) sub
GROUP BY cluster_id;

-- ============================================================
-- 5. 3D/时间序列聚类
-- 3D/Time Series Clustering
-- ============================================================

-- 3D 聚类
SELECT
    id,
    geom,
    ST_ClusterKMeans(
        ST_Force4D(ST_Transform(ST_Force3D(geom), 4978)),
        20
    ) OVER () AS cluster_id
FROM point_cloud_3d;

-- 时序数据聚类（带 M 值）
SELECT
    id,
    geom,
    ST_ClusterKMeans(
        ST_Force4D(geom),
        5
    ) OVER () AS cluster_id
FROM tracked_points;

-- ============================================================
-- 6. 递进聚类分析
-- Progressive Clustering Analysis
-- ============================================================

-- 不同 K 值分析
WITH cluster_analysis AS (
    SELECT
        k,
        unnest(
            ARRAY[
                (SELECT COUNT(*) FROM (SELECT ST_ClusterKMeans(geom, k) OVER () FROM locations t) c WHERE cluster_id = i)
            ]
        ) AS sizes
    FROM generate_series(2, 20) AS k(k)
)
SELECT * FROM cluster_analysis;

-- 肘部法则找最优 K
SELECT
    k,
    sum_of_squared_errors
FROM (
    SELECT
        k,
        (SELECT SUM(distance * distance) FROM (
            SELECT
                cluster_id,
                ST_Distance(
                    ST_Centroid(ST_Collect(geom)),
                    geom
                ) AS distance
            FROM (
                SELECT
                    geom,
                    ST_ClusterKMeans(geom, k) OVER () AS cluster_id
                FROM locations
            ) sub
            GROUP BY cluster_id
        ) c
    ) AS sse
    FROM generate_series(2, 15) AS k(k)
) sub
ORDER BY sum_of_squared_errors;

-- ============================================================
-- 7. 聚类过滤与查询
-- Cluster Filtering and Querying
-- ============================================================

-- 查询特定聚类
SELECT * FROM locations
WHERE ST_ClusterKMeans(geom, 5) OVER () = 2;

-- 查询噪声点
SELECT * FROM locations
WHERE ST_ClusterDBSCAN(geom, 500, 3) OVER () IS NULL;

-- 查询稀疏聚类
SELECT
    cluster_id,
    COUNT(*) AS count
FROM (
    SELECT
        geom,
        ST_ClusterDBSCAN(geom, 1000, 5) OVER () AS cluster_id
    FROM locations
) sub
WHERE cluster_id IS NOT NULL
GROUP BY cluster_id
HAVING COUNT(*) < 3;

-- ============================================================
-- 8. 聚类空间关系
-- Cluster Spatial Relationships
-- ============================================================

-- 聚类间距离
WITH centers AS (
    SELECT
        ST_ClusterKMeans(geom, 5) OVER () AS cluster_id,
        ST_Centroid(ST_Collect(geom)) AS centroid
    FROM locations
    GROUP BY cluster_id
)
SELECT
    c1.cluster_id AS cluster1,
    c2.cluster_id AS cluster2,
    ST_Distance(c1.centroid, c2.centroid) AS distance
FROM centers c1
JOIN centers c2 ON c1.cluster_id < c2.cluster_id
ORDER BY distance;