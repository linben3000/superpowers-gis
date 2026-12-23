-- ============================================================
-- pgRouting 最短路径模板
-- pgRouting Shortest Path Template
-- ============================================================

-- ============================================================
-- 1. 创建路由网络表
-- Create Routing Network Table
-- ============================================================

-- 创建边表
CREATE TABLE edges (
    id BIGSERIAL PRIMARY KEY,
    source BIGINT,
    target BIGINT,
    cost FLOAT DEFAULT 1,
    reverse_cost FLOAT DEFAULT 1,
    x1 FLOAT NOT NULL,
    y1 FLOAT NOT NULL,
    x2 FLOAT NOT NULL,
    y2 FLOAT NOT NULL,
    geom GEOMETRY(LineString, 4326),
    name VARCHAR(255),
    highway VARCHAR(50)
);

-- 插入示例数据
INSERT INTO edges (source, target, cost, reverse_cost, x1, y1, x2, y2, geom, name, highway)
VALUES
    (1, 2, 100, 100, 116.4, 39.9, 116.5, 40.0,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.4, 39.9), ST_MakePoint(116.5, 40.0)), 4326),
     'Road A', 'primary'),
    (2, 3, 150, 150, 116.5, 40.0, 116.6, 39.8,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.5, 40.0), ST_MakePoint(116.6, 39.8)), 4326),
     'Road B', 'secondary'),
    (1, 3, 200, 200, 116.4, 39.9, 116.6, 39.8,
     ST_SetSRID(ST_MakeLine(ST_MakePoint(116.4, 39.9), ST_MakePoint(116.6, 39.8)), 4326),
     'Road C', 'primary');

-- ============================================================
-- 2. 创建拓扑
-- Create Topology
-- ============================================================

-- 自动创建拓扑（使用函数）
SELECT pgr_createTopology('edges', 0.0001, 'geom', 'id');

-- 手动创建顶点表
CREATE TABLE vertices AS
SELECT
    ROW_NUMBER() OVER () AS id,
    ST_SetSRID(ST_MakePoint(x, y), 4326) AS geom
FROM (
    SELECT DISTINCT x1 AS x, y1 AS y FROM edges
    UNION
    SELECT DISTINCT x2 AS x, y2 AS y FROM edges
) AS coords;

-- ============================================================
-- 3. 创建索引
-- Create Indexes
-- ============================================================

CREATE INDEX idx_edges_source ON edges(source);
CREATE INDEX idx_edges_target ON edges(target);
CREATE INDEX idx_edges_geom ON edges USING GIST(geom);

-- ============================================================
-- 4. Dijkstra 最短路径
-- Dijkstra Shortest Path
-- ============================================================

-- 基本最短路径
SELECT
    seq,
    path.seq AS edge_id,
    node,
    cost,
    agg_cost,
    edge.geom
FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    1,  -- 起点
    3,  -- 终点
    directed := false
) AS path
JOIN edges edge ON path.edge = edge.id
ORDER BY seq;

-- 返回几何路线
SELECT ST_Collect(edge.geom ORDER BY path.seq) AS route_geom
FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    1,
    3,
    directed := false
) AS path
JOIN edges edge ON path.edge = edge.id;

-- ============================================================
-- 5. A* 算法
-- A* Algorithm
-- ============================================================

-- A* 最短路径（适合长距离）
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1,
    3,
    directed := false
);

-- A* 成本
SELECT * FROM pgr_aStarCost(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1,
    3,
    directed := false
);

-- ============================================================
-- 6. 多起点多终点
-- Multiple Start and End Points
-- ============================================================

-- 多起点到单终点
SELECT * FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    ARRAY[1, 2, 3],  -- 多个起点
    10,                -- 单一终点
    directed := false
);

-- 多起点到多终点
SELECT * FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    ARRAY[1, 2],
    ARRAY[10, 20],
    directed := false
);

-- ============================================================
-- 7. 成本矩阵
-- Cost Matrix
-- ============================================================

-- 生成成本矩阵
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    ARRAY[1, 2, 3, 4, 5]
);

-- 保存为表
CREATE TABLE cost_matrix AS
SELECT
    start_vid,
    end_vid,
    agg_cost
FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    (SELECT ARRAY_AGG(id) FROM edges LIMIT 100)
);

-- ============================================================
-- 8. 行驶距离
-- Driving Distance
-- ============================================================

-- 计算可达区域
SELECT
    node,
    edge,
    cost,
    agg_cost
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    1,
    1000,  -- 最大距离（单位取决于 cost）
    directed := false
);

-- 可达区域可视化
SELECT ST_Collect(edge.geom)
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,
    1000
) AS dd
JOIN edges edge ON dd.edge = edge.id;

-- ============================================================
-- 9. K 短路
-- K Shortest Paths
-- ============================================================

SELECT * FROM pgr_KSP(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,  -- 起点
    10, -- 终点
    3,  -- 返回 3 条路径
    directed := false
);

-- ============================================================
-- 10. 多途经点路径
-- Via Path
-- ============================================================

SELECT * FROM pgr_dijkstraVia(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    ARRAY[1, 5, 10, 1],  -- 1->5->10->1
    directed := false
);

-- 带路径几何
SELECT
    path.seq,
    edge.geom
FROM pgr_dijkstraVia(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    ARRAY[1, 5, 10],
    directed := false
) AS path
JOIN edges edge ON path.edge = edge.id
ORDER BY path.path_id, path.seq;

-- ============================================================
-- 11. 双向 Dijkstra
-- Bidirectional Dijkstra
-- ============================================================

SELECT * FROM pgr_bdDijkstra(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,
    10
);