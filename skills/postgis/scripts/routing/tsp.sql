-- ============================================================
-- 旅行商问题 (TSP) 模板
-- Traveling Salesman Problem (TSP) Template
-- ============================================================

-- ============================================================
-- 1. 基础 TSP 查询
-- Basic TSP Query
-- ============================================================

-- 使用成本矩阵解决 TSP
WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5]
    )
)
SELECT * FROM pgr_TSP(
    'SELECT * FROM matrix',
    start_id := 1
);

-- ============================================================
-- 2. 欧几里得 TSP
-- Euclidean TSP
-- ============================================================

-- 直接使用坐标
SELECT * FROM pgr_TSPeuclidean(
    'SELECT id, ST_X(geom) AS x, ST_Y(geom) AS y FROM locations'
);

-- 带城市坐标
CREATE TABLE cities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    lat FLOAT,
    lon FLOAT,
    geom GEOMETRY(Point, 4326)
);

INSERT INTO cities (name, lat, lon, geom) VALUES
    ('Beijing', 39.9042, 116.4074, ST_SetSRID(ST_MakePoint(116.4074, 39.9042), 4326)),
    ('Shanghai', 31.2304, 121.4737, ST_SetSRID(ST_MakePoint(121.4737, 31.2304), 4326)),
    ('Guangzhou', 23.1291, 113.2644, ST_SetSRID(ST_MakePoint(113.2644, 23.1291), 4326));

-- 欧几里得 TSP
SELECT * FROM pgr_TSPeuclidean(
    'SELECT id, lon, lat FROM cities'
);

-- ============================================================
-- 3. 指定起点终点的 TSP
-- TSP with Start and End
-- ============================================================

-- 从北京出发回到北京
WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        (SELECT ARRAY_AGG(id) FROM edges LIMIT 10)
    )
)
SELECT * FROM pgr_TSP(
    'SELECT * FROM matrix',
    start_id := 1,
    end_id := 1  -- 回到起点
);

-- ============================================================
-- 4. 环形 TSP
-- Circular TSP
-- ============================================================

WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5, 6, 7, 8]
    )
)
SELECT * FROM pgr_TSP(
    'SELECT * FROM matrix',
    start_id := 1,
    end_id := 1  -- 形成环路
)
ORDER BY seq;

-- ============================================================
-- 5. TSP 优化参数
-- TSP Optimization Parameters
-- ============================================================

WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5]
    )
)
SELECT * FROM pgr_TSP(
    'SELECT * FROM matrix',
    start_id := 1,
    end_id := 1,
    max_cycle := true,      -- 最大循环
    distance := 1.5        -- 距离系数
);

-- ============================================================
-- 6. TSP 结果可视化
-- TSP Result Visualization
-- ============================================================

-- 创建 TSP 路线
WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        (SELECT ARRAY_AGG(id) FROM edges LIMIT 10)
    ),
    tsp AS (
        SELECT * FROM pgr_TSP('SELECT * FROM matrix', start_id := 1)
    ),
    edges AS (
        SELECT
            e.id,
            e.source,
            e.target,
            e.geom
        FROM edges e
    )
)
SELECT ST_Collect(e.geom) AS route_geom
FROM tsp
JOIN edges e ON tsp.node = e.source
ORDER BY tsp.seq;

-- ============================================================
-- 7. 实际应用：配送路线优化
-- Real Application: Delivery Route Optimization
-- ============================================================

-- 创建配送点
CREATE TABLE delivery_points (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    address TEXT,
    geom GEOMETRY(Point, 4326),
    time_window_start TIME,
    time_window_end TIME
);

-- 创建配送点之间的距离
CREATE TABLE delivery_matrix AS
SELECT
    a.id AS from_id,
    b.id AS to_id,
    ST_Distance(a.geom::geography, b.geom::geography) AS distance_meters,
    ST_Distance(a.geom::geography, b.geom::geography) / 500 AS time_minutes  -- 假设 500m/min
FROM delivery_points a
CROSS JOIN delivery_points b
WHERE a.id <> b.id;

-- 计算最优路线
WITH ordered_points AS (
    SELECT
        seq,
        id,
        name,
        address
    FROM pgr_TSP(
        'SELECT from_id, to_id, time_minutes FROM delivery_matrix',
        1  -- 从配送中心出发
    )
    JOIN delivery_points ON node = delivery_points.id
)
SELECT * FROM ordered_points;

-- ============================================================
-- 8. TSP 与实际交通结合
-- TSP with Real Traffic
-- ============================================================

-- 使用实时交通成本
WITH traffic_matrix AS (
    SELECT
        a.id AS from_id,
        b.id AS to_id,
        ST_Distance(a.geom, b.geom) * COALESCE(t.traffic_factor, 1) AS travel_time
    FROM delivery_points a
    CROSS JOIN delivery_points b
    LEFT JOIN traffic_factors t ON t.road_segment = a.road_segment
    WHERE a.id <> b.id
)
SELECT * FROM pgr_TSP(
    'SELECT from_id, to_id, travel_time FROM traffic_matrix',
    start_id := 1
);

-- ============================================================
-- 9. 多车辆 TSP
-- Multi-Vehicle TSP
-- ============================================================

-- 简单多车辆分配
WITH tsp_result AS (
    SELECT
        seq,
        node,
        agg_cost,
        NTILE(3) OVER (ORDER BY seq) AS vehicle_id
    FROM pgr_TSP(
        'SELECT * FROM delivery_matrix',
        start_id := 1
    )
)
SELECT
    vehicle_id,
    array_agg(node ORDER BY seq) AS route,
    MAX(agg_cost) AS total_cost
FROM tsp_result
GROUP BY vehicle_id
ORDER BY vehicle_id;

-- ============================================================
-- 10. TSP 结果分析
-- TSP Result Analysis
-- ============================================================

WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5, 6, 7, 8]
    ),
    tsp AS (
        SELECT * FROM pgr_TSP('SELECT * FROM matrix')
    )
SELECT
    tsp.seq,
    tsp.node,
    tsp.cost,
    tsp.agg_cost,
    matrix.start_vid AS from_node,
    matrix.end_vid AS to_node
FROM tsp
JOIN matrix ON tsp.node = matrix.start_vid
ORDER BY tsp.seq;