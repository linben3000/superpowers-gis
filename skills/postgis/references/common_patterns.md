# PostGIS 常用模式

## 1. 距离查询

```sql
-- 查找附近 10km 内的所有点
SELECT
    id,
    name,
    ST_Distance(geom, my_point) AS distance
FROM locations
WHERE ST_DWithin(geom, my_point, 10000)
ORDER BY distance;

-- KNN 排序查询（使用 GiST 索引）
SELECT
    id,
    name,
    geom
FROM locations
ORDER BY geom <-> my_point
LIMIT 10;
```

## 2. 空间连接

```sql
-- 点在面内
SELECT
    points.id,
    points.name,
    polygons.name AS region
FROM points
JOIN polygons ON ST_Contains(polygons.geom, points.geom);

-- 交叉连接（获取重叠区域）
SELECT
    a.id AS a_id,
    b.id AS b_id,
    ST_Intersection(a.geom, b.geom) AS overlap
FROM polygons a
JOIN polygons b ON ST_Overlaps(a.geom, b.geom)
WHERE a.id < b.id;
```

## 3. 聚合分析

```sql
-- 按区域聚合
SELECT
    region_id,
    COUNT(*) AS count,
    ST_Union(geom) AS geom
FROM locations
GROUP BY region_id;

-- 带统计的聚合
SELECT
    category,
    COUNT(*) AS count,
    AVG(population) AS avg_pop,
    SUM(ST_Area(ST_Transform(geom, 3857))) AS total_area
FROM regions
GROUP BY category;
```

## 4. 路径分析准备

```sql
-- 创建路由网络
CREATE TABLE roads (
    id BIGSERIAL PRIMARY KEY,
    source BIGINT,
    target BIGINT,
    cost FLOAT,
    geom GEOMETRY(LineString, 4326)
);

-- 创建拓扑
SELECT pgr_createTopology('roads', 0.0001, 'geom', 'id');

-- 创建顶点索引
CREATE INDEX idx_roads_source ON roads(source);
CREATE INDEX idx_roads_target ON roads(target);
CREATE INDEX idx_roads_geom ON roads USING GIST(geom);
```

## 5. 区域划分

```sql
-- Voronoi 区域
WITH points AS (
    SELECT id, geom FROM locations
)
SELECT
    (ST_Dump(ST_VoronoiDiagram(ST_Collect(geom)))).geom AS voronoi
FROM points;

-- 网格划分
SELECT
    id,
    ST_Intersection(geom, grid) AS geom
FROM locations, generate_series(0, 100, 10) AS step(x)
CROSS JOIN generate_series(0, 100, 10) AS step(y)
CROSS JOIN ST_MakeEnvelope(x, y, x + 10, y + 10, 4326) AS grid;
```

## 6. 数据更新触发器

```sql
-- 自动更新几何边界
CREATE OR REPLACE FUNCTION update_geom_bounds()
RETURNS TRIGGER AS $$
BEGIN
    NEW.xmin := ST_XMin(NEW.geom);
    NEW.xmax := ST_XMax(NEW.geom);
    NEW.ymin := ST_YMin(NEW.geom);
    NEW.ymax := ST_YMax(NEW.geom);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_bounds
    BEFORE INSERT OR UPDATE ON locations
    FOR EACH ROW
    EXECUTE FUNCTION update_geom_bounds();
```

## 7. 分区表

```sql
-- 创建分区表
CREATE TABLE observations (
    id BIGSERIAL,
    observed_at TIMESTAMP NOT NULL,
    value FLOAT,
    geom GEOMETRY(Point, 4326),
    PRIMARY KEY (id, observed_at)
) PARTITION BY RANGE (observed_at);

-- 创建分区
CREATE TABLE observations_2024 PARTITION OF observations
    FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

CREATE TABLE observations_2025 PARTITION OF observations
    FOR VALUES FROM ('2025-01-01') TO ('2026-01-01');

-- 创建分区索引
CREATE INDEX idx_obs_2024 ON observations_2024 (observed_at);
CREATE INDEX idx_obs_2024_geom ON observations_2024 USING GIST(geom);
```

## 8. 性能优化模式

```sql
-- 分块查询
SELECT * FROM large_table
WHERE id > (SELECT MAX(id) / 2 FROM large_table)
AND geom && ST_MakeEnvelope(xmin, ymin, xmax, ymax, 4326);

-- 使用 BRIN 索引（大数据时）
CREATE INDEX idx_large_table_brin ON large_table USING BRIN(geom);

-- 预计算常用聚合
CREATE MATERIALIZED VIEW location_stats AS
SELECT
    region_id,
    COUNT(*) AS count,
    ST_Union(geom) AS geom
FROM locations
GROUP BY region_id;

CREATE UNIQUE INDEX idx_location_stats ON location_stats(region_id);
```

## 9. 数据导入导出

```sql
-- 从 GeoJSON 导入
INSERT INTO locations (name, geom)
SELECT
    feature->>'name',
    ST_GeomFromGeoJSON(feature->'geometry')
FROM (
    SELECT jsonb_array_elements(
        ST_AsGeoJSON('{"type":"FeatureCollection"}')::jsonb->'features'
    ) AS feature
) AS features;

-- 导出为 GeoJSON
SELECT jsonb_build_object(
    'type', 'FeatureCollection',
    'features', jsonb_agg(feature)
)
FROM (
    SELECT jsonb_build_object(
        'type', 'Feature',
        'geometry', ST_AsGeoJSON(geom),
        'properties', jsonb_build_object('id', id, 'name', name)
    ) AS feature
    FROM locations
) AS features;
```

## 10. 空间约束

```sql
-- 确保几何在有效范围内
ALTER TABLE locations
ADD CONSTRAINT valid_bounds
CHECK (
    ST_X(geom) BETWEEN -180 AND 180
    AND ST_Y(geom) BETWEEN -90 AND 90
);

-- 确保几何类型
ALTER TABLE locations
ADD CONSTRAINT point_only
CHECK (ST_GeometryType(geom) = 'ST_Point');

-- 确保几何有效
ALTER TABLE locations
ADD CONSTRAINT valid_geom
CHECK (ST_IsValid(geom));
```