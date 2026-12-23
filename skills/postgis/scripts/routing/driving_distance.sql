-- ============================================================
-- 行驶距离模板
-- Driving Distance Template
-- ============================================================

-- ============================================================
-- 1. 基础行驶距离查询
-- Basic Driving Distance Query
-- ============================================================

-- 从单点出发
SELECT
    node,
    edge,
    cost,
    agg_cost
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    1,  -- 起点
    1000,  -- 最大距离
    directed := false
);

-- ============================================================
-- 2. 可达区域可视化
-- Driving Region Visualization
-- ============================================================

-- 获取可达区域边界
SELECT ST_ConvexHull(ST_Collect(edge.geom)) AS reachable_area
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,
    5000  -- 5km
) AS dd
JOIN edges edge ON dd.edge = edge.id;

-- 可达区域填充
SELECT ST_Union(ST_Buffer(edge.geom, 50)) AS service_area
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,
    1000
) AS dd
JOIN edges edge ON dd.edge = edge.id;

-- ============================================================
-- 3. 多起点行驶距离
-- Multiple Start Points
-- ============================================================

-- 多仓库覆盖区域
WITH distances AS (
    SELECT
        dd.*,
        w.id AS warehouse_id
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
        ARRAY[1, 5, 10],  -- 多个仓库
        10000  -- 10km
    ) AS dd
    JOIN warehouses w ON dd.from_vid = w.id
)
SELECT
    warehouse_id,
    ST_ConvexHull(ST_Collect(edge.geom)) AS coverage_area
FROM distances d
JOIN edges edge ON d.edge = edge.id
GROUP BY warehouse_id;

-- ============================================================
-- 4. 服务区域分析
-- Service Area Analysis
-- ============================================================

-- 划分服务区域
WITH reachable_nodes AS (
    SELECT
        node,
        MIN(agg_cost) AS distance
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5],
        5000
    )
    GROUP BY node
)
SELECT
    CASE
        WHEN distance <= 1000 THEN '5min'
        WHEN distance <= 2000 THEN '10min'
        WHEN distance <= 5000 THEN '30min'
        ELSE 'out_of_range'
    END AS service_level,
    COUNT(*) AS node_count
FROM reachable_nodes
GROUP BY 1;

-- ============================================================
-- 5. 行驶距离时间分析
-- Driving Time Analysis
-- ============================================================

-- 使用不同速度计算时间
WITH distance_result AS (
    SELECT
        node,
        agg_cost AS distance_m
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        1,
        10000
    )
)
SELECT
    node,
    distance_m,
    distance_m / 500 / 60 AS time_hours,  -- 假设 500m/min
    CASE
        WHEN distance_m / 500 / 60 <= 0.25 THEN 'immediate'
        WHEN distance_m / 500 / 60 <= 0.5 THEN 'short'
        WHEN distance_m / 500 / 60 <= 1 THEN 'medium'
        ELSE 'long'
    END AS category
FROM distance_result;

-- ============================================================
-- 6. 覆盖范围分析
-- Coverage Analysis
-- ============================================================

-- 计算覆盖率
WITH distance_result AS (
    SELECT
        node,
        MIN(agg_cost) AS distance
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        1,
        10000
    )
    GROUP BY node
)
SELECT
    COUNT(*) AS total_nodes,
    SUM(CASE WHEN distance <= 1000 THEN 1 ELSE 0 END) AS covered,
    ROUND(
        100.0 * SUM(CASE WHEN distance <= 1000 THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS coverage_percent
FROM distance_result;

-- ============================================================
-- 7. 连续行驶距离分析
-- Continuous Driving Distance
-- ============================================================

-- 每 5 分钟行驶距离分析
SELECT
    time_period,
    SUM(distance) AS total_distance
FROM (
    SELECT
        CASE
            WHEN agg_cost <= 500 * 5 THEN '0-5min'
            WHEN agg_cost <= 500 * 10 THEN '5-10min'
            WHEN agg_cost <= 500 * 15 THEN '10-15min'
            ELSE '>15min'
        END AS time_period,
        cost AS distance
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        1,
        15000
    )
) sub
GROUP BY time_period
ORDER BY time_period;

-- ============================================================
-- 8. 行驶距离与需求点
-- Driving Distance and Demand Points
-- ============================================================

-- 统计每个节点可达的需求点数量
WITH distance_matrix AS (
    SELECT
        node,
        agg_cost AS distance
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY(SELECT id FROM warehouses),
        3000  -- 3km
    )
    GROUP BY node
)
SELECT
    h.id AS warehouse_id,
    COUNT(DISTINCT dm.node) AS reachable_demand_points
FROM distance_matrix dm
JOIN warehouses h ON dm.agg_cost = (
    SELECT MIN(d.agg_cost)
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        h.id,
        3000
    ) d
)
GROUP BY h.id;

-- ============================================================
-- 9. 等时线图 (Isochrone)
-- Isochrone Map
-- ============================================================

-- 生成等时线图数据
WITH isochrone_data AS (
    SELECT
        CASE
            WHEN agg_cost <= 1000 THEN 5
            WHEN agg_cost <= 2000 THEN 10
            WHEN agg_cost <= 5000 THEN 20
            ELSE 30
        END AS minutes,
        edge.geom
    FROM pgr_drivingDistance(
        'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
        1,
        10000
    ) AS dd
    JOIN edges edge ON dd.edge = edge.id
)
SELECT
    minutes,
    ST_Buffer(ST_Union(geom), 100) AS isochrone
FROM isochrone_data
GROUP BY minutes
ORDER BY minutes;

-- ============================================================
-- 10. 行驶距离优化
-- Driving Distance Optimization
-- ============================================================

-- 找到最优仓库位置
WITH warehouse_distances AS (
    SELECT
        candidate_id,
        SUM(min_distance) AS total_distance,
        MAX(min_distance) AS max_distance
    FROM (
        SELECT
            c.id AS candidate_id,
            d.node,
            MIN(d.agg_cost) AS min_distance
        FROM candidates c
        CROSS JOIN pgr_drivingDistance(
            'SELECT id, source, target, cost, reverse_cost FROM edges',
            c.id,
            10000
        ) d
        GROUP BY c.id, d.node
    ) sub
    GROUP BY candidate_id
)
SELECT
    candidate_id,
    total_distance,
    max_distance
FROM warehouse_distances
ORDER BY total_distance
LIMIT 10;