-- ============================================================
-- 创建空间表模板
-- Create Spatial Table Template
-- ============================================================

-- 1. 创建带几何列的基础表
-- Basic table with geometry column
CREATE TABLE IF NOT EXISTS locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    geom GEOMETRY(Point, 4326)  -- WGS84 经纬度
);

-- 2. 创建线表（道路、河流等）
-- Line table (roads, rivers, etc.)
CREATE TABLE IF NOT EXISTS roads (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    road_type VARCHAR(50),  -- 'highway', 'local', 'railway'
    one_way BOOLEAN DEFAULT false,
    speed_limit INTEGER,    -- km/h
    geom GEOMETRY(LineString, 4326)
);

-- 3. 创建面表（区域、行政区划等）
-- Polygon table (regions, admin boundaries)
CREATE TABLE IF NOT EXISTS regions (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    code VARCHAR(20),       -- 区域代码
    level INTEGER,          -- 行政级别
    population INTEGER,
    geom GEOMETRY(Polygon, 4326)
);

-- 4. 创建 Geography 类型表（大范围数据）
-- Geography table (large scale data)
CREATE TABLE IF NOT EXISTS places (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    place_type VARCHAR(50),  -- 'city', 'town', 'village'
    geom GEOGRAPHY(Point, 4326)
);

-- 5. 创建带 M 值的路线表（用于路径分析）
-- Route table with M values (for routing)
CREATE TABLE IF NOT EXISTS routes (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    mode VARCHAR(50),  -- 'driving', 'walking', 'cycling'
    geom GEOMETRY(LineStringM, 4326)
);

-- 6. 创建 3D 点云表
-- 3D Point Cloud table
CREATE TABLE IF NOT EXISTS point_cloud (
    id SERIAL PRIMARY KEY,
    intensity FLOAT,
    classification INTEGER,
    geom GEOMETRY(PointZ, 4326)
);

-- 7. 创建带时间维度的时空表
-- Spatio-temporal table
CREATE TABLE IF NOT EXISTS tracked_vehicles (
    id SERIAL PRIMARY KEY,
    vehicle_id VARCHAR(50),
    timestamp TIMESTAMP,
    speed FLOAT,
    geom GEOMETRY(PointZM, 4326)
);

-- 8. 创建几何集合表
-- Geometry Collection table
CREATE TABLE IF NOT EXISTS landmarks (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    category VARCHAR(50),
    geom GEOMETRY(GeometryCollection, 4326)
);

-- 9. 创建带约束的表
-- Table with constraints
CREATE TABLE IF NOT EXISTS validated_locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    geom GEOMETRY(Point, 4326) NOT NULL,
    CONSTRAINT valid_geom CHECK (ST_IsValid(geom))
);

-- 10. 创建分区表（大数据量）
-- Partitioned table (large datasets)
CREATE TABLE IF NOT EXISTS observations (
    id BIGSERIAL,
    sensor_id VARCHAR(50),
    observed_at TIMESTAMP,
    value FLOAT,
    geom GEOMETRY(Point, 4326),
    PRIMARY KEY (id, observed_at)
) PARTITION BY RANGE (observed_at);

-- 创建分区
CREATE TABLE observations_2024 PARTITION OF observations
    FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

-- ============================================================
-- 添加空间索引
-- Add Spatial Indexes
-- ============================================================

-- GiST 索引（通用）
CREATE INDEX idx_locations_geom_gist ON locations USING GIST (geom);
CREATE INDEX idx_roads_geom_gist ON roads USING GIST (geom);
CREATE INDEX idx_regions_geom_gist ON regions USING GIST (geom);

-- BRIN 索引（大数据时更高效）
CREATE INDEX idx_locations_geom_brin ON locations USING BRIN (geom);

-- 带过滤条件的索引
CREATE INDEX idx_roads_type_geom ON roads (road_type) WHERE road_type = 'highway';

-- Geography 索引
CREATE INDEX idx_places_geom_geog ON places USING GIST (geom);

-- ============================================================
-- 添加空间约束
-- Add Spatial Constraints
-- ============================================================

-- 确保几何有效
ALTER TABLE locations
ADD CONSTRAINT valid_geometry
CHECK (ST_IsValid(geom));

-- 确保在指定范围内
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
