-- ============================================================
-- 成本矩阵模板
-- Cost Matrix Template
-- ============================================================

-- ============================================================
-- 1. 创建边表（带成本）
-- Create Edge Table with Costs
-- ============================================================

CREATE TABLE edges_cost (
    id BIGSERIAL PRIMARY KEY,
    source BIGINT,
    target BIGINT,
    cost FLOAT,
    reverse_cost FLOAT,
    x1 FLOAT,
    y1 FLOAT,
    x2 FLOAT,
    y2 FLOAT,
    geom GEOMETRY(LineString, 4326),
    highway VARCHAR(50),
    speed_kmh FLOAT
);

-- 插入示例数据
INSERT INTO edges_cost (source, target, cost, reverse_cost, x1, y1, x2, y2, geom, highway, speed_kmh)
VALUES
    (1, 2, 100, 100, 116.4, 39.9, 116.5, 40.0,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.4, 39.9), ST_MakePoint(116.5, 40.0)), 4326), 'primary', 60),
    (2, 3, 150, 150, 116.5, 40.0, 116.6, 39.8,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.5, 40.0), ST_MakePoint(116.6, 39.8)), 4326), 'secondary', 40),
    (1, 3, 200, 200, 116.4, 39.9, 116.6, 39.8,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.4, 39.9), ST_MakePoint(116.6, 39.8)), 4326), 'primary', 80);

-- 计算实际成本（距离/速度）
UPDATE edges_cost
SET cost = ST_Distance(
    ST_MakePoint(x1, y1),
    ST_MakePoint(x2, y2)
) / (speed_kmh / 60),  -- 转换为分钟
    reverse_cost = ST_Distance(
    ST_MakePoint(x1, y1),
    ST_MakePoint(x2, y2)
) / (speed_kmh / 60);

-- ============================================================
-- 2. Dijkstra 成本矩阵
-- Dijkstra Cost Matrix
-- ============================================================

-- 基础成本矩阵
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    ARRAY[1, 2, 3, 4, 5]
);

-- 保存为表
CREATE TABLE cost_matrix_result AS
SELECT
    start_vid,
    end_vid,
    agg_cost
FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- ============================================================
-- 3. A* 成本矩阵
-- A* Cost Matrix
-- ============================================================

SELECT * FROM pgr_aStarCostMatrix(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges_cost',
    ARRAY[1, 2, 3, 4, 5]
);

-- ============================================================
-- 4. 双向成本矩阵
-- Bidirectional Cost Matrix
-- ============================================================

SELECT * FROM pgr_bdDijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    ARRAY[1, 2, 3, 4, 5]
);

-- ============================================================
-- 5. 成本矩阵可视化
-- Cost Matrix Visualization
-- ============================================================

-- 创建热力图数据
SELECT
    start_vid AS from_node,
    end_vid AS to_node,
    agg_cost AS cost,
    CASE
        WHEN agg_cost < 10 THEN 'fast'
        WHEN agg_cost < 30 THEN 'medium'
        ELSE 'slow'
    END AS category
FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
)
ORDER BY agg_cost;

-- ============================================================
-- 6. 多模式成本矩阵
-- Multi-Modal Cost Matrix
-- ============================================================

-- 步行成本（慢速）
CREATE TABLE walking_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target,
     ST_Distance(ST_MakePoint(x1, y1), ST_MakePoint(x2, y2)) / 5 * 60 AS cost,  -- 5 km/h
     ST_Distance(ST_MakePoint(x1, y1), ST_MakePoint(x2, y2)) / 5 * 60 AS reverse_cost
     FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- 驾车成本
CREATE TABLE driving_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- 骑行成本
CREATE TABLE cycling_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target,
     ST_Distance(ST_MakePoint(x1, y1), ST_MakePoint(x2, y2)) / 15 * 60 AS cost,  -- 15 km/h
     ST_Distance(ST_MakePoint(x1, y1), ST_MakePoint(x2, y2)) / 15 * 60 AS reverse_cost
     FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- ============================================================
-- 7. 时间依赖成本矩阵
-- Time-Dependent Cost Matrix
-- ============================================================

-- 早高峰成本（1.5倍）
CREATE TABLE peak_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost * 1.5 AS cost, reverse_cost * 1.5 AS reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- 非高峰成本（正常）
CREATE TABLE off_peak_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- ============================================================
-- 8. 成本矩阵查询优化
-- Cost Matrix Query Optimization
-- ============================================================

-- 使用缓存的矩阵
CREATE TABLE cached_cost_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost WHERE id <= 100)
);

-- 定期更新矩阵
CREATE OR REPLACE FUNCTION refresh_cost_matrix()
RETURNS void AS $$
BEGIN
    TRUNCATE TABLE cached_cost_matrix;
    INSERT INTO cached_cost_matrix
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
        (SELECT ARRAY_AGG(id) FROM edges_cost WHERE id <= 100)
    );
END;
$$ LANGUAGE plpgsql;

-- ============================================================
-- 9. 成本矩阵分析
-- Cost Matrix Analysis
-- ============================================================

-- 找出最远节点对
SELECT
    start_vid,
    end_vid,
    agg_cost
FROM (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
        (SELECT ARRAY_AGG(id) FROM edges_cost)
    )
) sub
ORDER BY agg_cost DESC
LIMIT 10;

-- 找出平均成本
SELECT
    AVG(agg_cost) AS average_cost,
    MIN(agg_cost) AS min_cost,
    MAX(agg_cost) AS max_cost,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY agg_cost) AS median_cost
FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
    (SELECT ARRAY_AGG(id) FROM edges_cost)
);

-- ============================================================
-- 10. OD 矩阵可视化
-- OD Matrix Visualization
-- ============================================================

-- 创建 OD 矩阵热力图数据
WITH od_matrix AS (
    SELECT
        start_vid,
        end_vid,
        agg_cost
    FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges_cost',
        ARRAY[1, 2, 3, 4, 5]
    )
)
SELECT
    f.geom AS from_geom,
    t.geom AS to_geom,
    od.agg_cost AS travel_time
FROM od_matrix od
JOIN vertices f ON od.start_vid = f.id
JOIN vertices t ON od.end_vid = t.id;