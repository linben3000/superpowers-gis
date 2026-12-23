-- ============================================================
-- 空间索引模板
-- Spatial Index Template
-- ============================================================

-- ============================================================
-- 1. 创建 GiST 索引（推荐用于几何数据）
-- Create GiST Index (recommended for geometry)
-- ============================================================

-- 基本 GiST 索引
CREATE INDEX idx_locations_geom_gist
ON locations
USING GIST (geom);

-- 针对特定几何类型的优化索引
CREATE INDEX idx_roads_geom_gist
ON roads
USING GIST (geom);

CREATE INDEX idx_regions_geom_gist
ON regions
USING GIST (geom);

-- ============================================================
-- 2. 创建 BRIN 索引（适合大数据量）
-- Create BRIN Index (good for large datasets)
-- ============================================================

-- BRIN 索引（更小的存储空间）
CREATE INDEX idx_locations_geom_brin
ON locations
USING BRIN (geom);

-- 带页面范围的 BRIN 索引
CREATE INDEX idx_locations_geom_brin_pages
ON locations
USING BRIN (geom)
WITH (pages_per_range = 128);

-- ============================================================
-- 3. 创建分区索引
-- Create Partitioned Index
-- ============================================================

-- 在分区上创建索引
CREATE INDEX idx_observations_geom_gist
ON observations_2024
USING GIST (geom);

-- ============================================================
-- 4. 复合空间索引
-- Create Composite Spatial Index
-- ============================================================

-- 复合索引（空间 + 属性）
CREATE INDEX idx_locations_category_geom_gist
ON locations
USING GIST (geom)
WHERE category = 'important';  -- 部分索引

-- ============================================================
-- 5. 索引维护
-- Index Maintenance
-- ============================================================

-- 重建索引
REINDEX INDEX idx_locations_geom_gist;

-- 重建表的所有索引
REINDEX TABLE locations;

-- 分析表更新统计
ANALYZE locations;

-- 检查索引大小
SELECT
    indexname,
    pg_size_pretty(pg_relation_size(indexname::regclass))
FROM pg_indexes
WHERE tablename = 'locations';

-- ============================================================
-- 6. 索引使用分析
-- Index Usage Analysis
-- ============================================================

-- 查看查询计划
EXPLAIN ANALYZE
SELECT * FROM locations
WHERE ST_DWithin(
    geom,
    ST_SetSRID(ST_MakePoint(116.4, 39.9), 4326),
    10000  -- 10km
);

-- 强制使用索引
SET enable_seqscan = OFF;
EXPLAIN ANALYZE
SELECT * FROM locations
WHERE geom && ST_Buffer(ST_SetSRID(ST_MakePoint(116.4, 39.9), 4326), 0.1);

-- ============================================================
-- 7. 空间函数索引
-- Spatial Function Index
-- ============================================================

-- 创建基于空间函数的索引
CREATE INDEX idx_locations_centroid
ON locations
USING GIST (ST_Centroid(geom));

-- 用于 KNN 排序的索引
CREATE INDEX idx_locations_geom_ordered
ON locations
USING GIST (geom);

-- ============================================================
-- 8. Geography 索引
-- Create Geography Index
-- ============================================================

CREATE INDEX idx_places_geom_gist
ON places
USING GIST (geom);

-- 或使用 BRIN（大数据时）
CREATE INDEX idx_places_geom_brin
ON places
USING BRIN (geom);

-- ============================================================
-- 9. 3D/4D 几何索引
-- 3D/4D Geometry Index
-- ============================================================

-- 3D 点索引
CREATE INDEX idx_point_cloud_geom_gist
ON point_cloud
USING GIST (geom);

-- 4D 点索引
CREATE INDEX idx_tracked_vehicles_geom_gist
ON tracked_vehicles
USING GIST (geom);

-- ============================================================
-- 10. 约束与索引结合
-- Combine Constraints with Index
-- ============================================================

-- 确保几何有效的约束（自动创建索引）
ALTER TABLE locations
ADD CONSTRAINT valid_geom
CHECK (ST_IsValid(geom));

-- 确保在有效范围内
ALTER TABLE locations
ADD CONSTRAINT valid_bounds
CHECK (
    ST_XMin(geom) >= -180
    AND ST_XMax(geom) <= 180
    AND ST_YMin(geom) >= -90
    AND ST_YMax(geom) <= 90
);

-- ============================================================
-- 11. 并行创建索引（大数据量）
-- Parallel Index Creation (large datasets)
-- ============================================================

-- 并行创建索引
CREATE INDEX CONCURRENTLY idx_locations_geom_gist_parallel
ON locations
USING GIST (geom);

-- ============================================================
-- 12. 索引监控
-- Index Monitoring
-- ============================================================

-- 查看索引使用统计
SELECT
    schemaname,
    tablename,
    indexname,
    idx_tup_read,
    idx_tup_fetch,
    idx_scan
FROM pg_stat_user_indexes
WHERE schemaname = 'public'
ORDER BY idx_scan DESC;

-- 查看未使用的索引
SELECT
    schemaname || '.' || tablename AS table_name,
    indexname,
    pg_size_pretty(pg_relation_size(indexname::regclass)) AS index_size
FROM pg_stat_user_indexes
WHERE idx_scan = 0
AND indexname NOT LIKE '%_pkey%'
ORDER BY pg_relation_size(indexname::regclass) DESC;
