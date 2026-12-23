-- ============================================================
-- A* 算法模板
-- A* Algorithm Template
-- ============================================================

-- ============================================================
-- 1. A* 最短路径
-- A* Shortest Path
-- ============================================================

-- 基本 A* 查询
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1,  -- 起点
    10, -- 终点
    directed := false
);

-- 返回几何路线
SELECT ST_Collect(edge.geom ORDER BY path.seq) AS route_geom
FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2, geom FROM edges',
    1,
    10,
    directed := false
) AS path
JOIN edges edge ON path.edge = edge.id;

-- ============================================================
-- 2. A* 成本查询
-- A* Cost Query
-- ============================================================

SELECT * FROM pgr_aStarCost(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1,
    10,
    directed := false
);

-- 多起点到多终点成本矩阵
SELECT * FROM pgr_aStarCostMatrix(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    ARRAY[1, 2, 3],
    ARRAY[10, 20, 30]
);

-- ============================================================
-- 3. A* 启发式参数
-- A* Heuristic Parameters
-- ============================================================

-- 默认启发式（无）
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1, 10
);

-- 自定义启发式因子
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1, 10,
    heuristic := 2  -- 曼哈顿距离启发式
);

-- ============================================================
-- 4. A* 成本控制
-- A* Cost Control
-- ============================================================

-- 设置最大限制成本
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1, 10,
    max_cost := 1000
);

-- 允许部分路径
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1, 10,
    only_cost := false,
    global := true
);

-- ============================================================
-- 5. 带节点的 A*
-- A* with Points
-- ============================================================

-- 最近节点查询
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    (SELECT id FROM vertices ORDER BY geom <-> ST_MakePoint(116.4, 39.9) LIMIT 1),
    (SELECT id FROM vertices ORDER BY geom <-> ST_MakePoint(116.6, 39.8) LIMIT 1)
);

-- ============================================================
-- 6. 限制条件的 A*
-- A* with Restrictions
-- ============================================================

-- 创建限制表
CREATE TABLE restrictions (
    id BIGSERIAL PRIMARY KEY,
    cost FLOAT,
    to_edge BIGINT,
    from_edge BIGINT
);

-- 禁止左转
INSERT INTO restrictions (cost, to_edge, from_edge)
VALUES (-1, 3, 2);  -- 从边 2 到边 3 禁止

SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    1, 10,
    restrictions := 'SELECT cost, to_edge, from_edge FROM restrictions'
);

-- ============================================================
-- 7. 性能优化
-- Performance Optimization
-- ============================================================

-- 使用 BRIN 索引加速
CREATE INDEX idx_vertices_geom_brin ON vertices USING BRIN(geom);

-- 使用分区
CREATE INDEX idx_edges_source ON edges(source);
CREATE INDEX idx_edges_target ON edges(target);

-- 预计算成本
ALTER TABLE edges ADD COLUMN computed_cost FLOAT;
UPDATE edges SET computed_cost = ST_Distance(
    ST_MakePoint(x1, y1),
    ST_MakePoint(x2, y2)
);

-- ============================================================
-- 8. 分析查询
-- Analysis Query
-- ============================================================

-- 到达率分析
WITH a_star_result AS (
    SELECT * FROM pgr_aStar(
        'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
        1, 10
    )
)
SELECT
    COUNT(DISTINCT node) AS nodes_reached,
    SUM(cost) AS total_cost,
    MAX(agg_cost) AS max_cost
FROM a_star_result;

-- 路径比较
SELECT
    path_type,
    SUM(cost) AS total_cost
FROM (
    SELECT 'A*' AS path_type, * FROM pgr_aStar(...)
    UNION ALL
    SELECT 'Dijkstra' AS path_type, * FROM pgr_dijkstra(...)
) AS combined
GROUP BY path_type;