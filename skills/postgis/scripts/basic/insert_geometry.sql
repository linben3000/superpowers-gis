-- ============================================================
-- 插入几何数据模板
-- Insert Geometry Data Template
-- ============================================================

-- 1. 插入点数据
-- Insert Point Data

-- 使用 WKT
INSERT INTO locations (name, geom)
VALUES ('Beijing', ST_GeomFromText('POINT(116.4074 39.9042)', 4326));

-- 使用 ST_MakePoint
INSERT INTO locations (name, geom)
VALUES ('Shanghai', ST_SetSRID(ST_MakePoint(121.4737, 31.2304), 4326));

-- 使用 GeoJSON
INSERT INTO locations (name, geom)
VALUES ('Guangzhou', ST_GeomFromGeoJSON('{"type":"Point","coordinates":[113.2644,23.1291]}'));

-- 使用 JSONB
INSERT INTO locations (name, geom)
VALUES ('Shenzhen', ST_GeomFromGeoJSON('{"type":"Point","coordinates":[114.0579,22.5431]}'::jsonb));

-- 批量插入
INSERT INTO locations (name, geom)
VALUES
    ('Chengdu', ST_GeomFromText('POINT(104.0657 30.6595)', 4326)),
    ('Hangzhou', ST_GeomFromText('POINT(120.1551 30.2741)', 4326)),
    ('Wuhan', ST_GeomFromText('POINT(114.3055 30.5928)', 4326));

-- 2. 插入线数据
-- Insert Line Data

-- 简单直线
INSERT INTO roads (name, geom)
VALUES ('G104', ST_GeomFromText('LINESTRING(116.4 39.9, 117.2 39.4, 118.1 39.2)', 4326));

-- 复杂路线
INSERT INTO routes (name, geom)
VALUES (
    'Route A1',
    ST_GeomFromText('LINESTRING(116.4074 39.9042, 116.48 39.95, 116.55 40.00, 116.62 40.05)', 4326)
);

-- 3. 插入面数据
-- Insert Polygon Data

-- 简单矩形
INSERT INTO regions (name, code, geom)
VALUES (
    'Beijing',
    '110000',
    ST_GeomFromText('POLYGON((116.2 39.8, 116.6 39.8, 116.6 40.1, 116.2 40.1, 116.2 39.8))', 4326)
);

-- 复杂多边形（带孔洞）
INSERT INTO regions (name, code, geom)
VALUES (
    'Complex Region',
    '120000',
    ST_GeomFromText('POLYGON((0 0, 10 0, 10 10, 0 10, 0 0), (2 2, 8 2, 8 8, 2 8, 2 2))', 4326)
);

-- 4. 插入多几何类型
-- Insert Multi Geometry

-- MultiPoint
INSERT INTO landmarks (name, category, geom)
VALUES (
    'Multiple Markers',
    'markers',
    ST_GeomFromText('MULTIPOINT(116.4 39.9, 116.5 40.0, 116.6 40.1)', 4326)
);

-- MultiLineString
INSERT INTO landmarks (name, category, geom)
VALUES (
    'River System',
    'river',
    ST_GeomFromText('MULTILINESTRING((0 0, 1 1), (2 2, 3 3))', 4326)
);

-- MultiPolygon
INSERT INTO landmarks (name, category, geom)
VALUES (
    'Island Group',
    'island',
    ST_GeomFromText('MULTIPOLYGON(((0 0, 1 0, 1 1, 0 1, 0 0)), ((2 0, 3 0, 3 1, 2 1, 2 0)))', 4326)
);

-- 5. 从现有几何创建新几何
-- Create from Existing Geometry

-- 几何缩放
INSERT INTO locations (name, geom)
SELECT
    name || '_scaled',
    ST_Scale(geom, 1.5, 1.5)
FROM locations
WHERE name = 'Beijing';

-- 几何旋转
INSERT INTO locations (name, geom)
SELECT
    name || '_rotated',
    ST_Rotate(geom, 3.14159 / 4)  -- 45 度
FROM locations
WHERE name = 'Beijing';

-- 几何平移
INSERT INTO locations (name, geom)
SELECT
    name || '_translated',
    ST_Translate(geom, 0.1, 0.1)
FROM locations
WHERE name = 'Beijing';

-- 6. 从 WKB 插入
-- Insert from WKB

INSERT INTO locations (name, geom)
VALUES (
    'From WKB',
    ST_GeomFromWKB('\x010100000000000000000000000000000000000000'::bytea, 4326)
);

-- 7. 从 KML 插入
-- Insert from KML

INSERT INTO locations (name, geom)
VALUES (
    'From KML',
    ST_GeomFromKML('<Point><coordinates>116.4074,39.9042</coordinates></Point>')
);

-- ============================================================
-- 更新几何数据
-- Update Geometry Data
-- ============================================================

-- 更新单个几何
UPDATE locations
SET geom = ST_SetSRID(ST_MakePoint(116.5, 40.0), 4326)
WHERE name = 'Beijing';

-- 批量更新（平移）
UPDATE locations
SET geom = ST_Translate(geom, 0.01, 0.01)
WHERE category = 'to_update';

-- 设置几何 SRID
UPDATE locations
SET geom = ST_SetSRID(geom, 4326);

-- ============================================================
-- 删除几何数据
-- Delete Geometry Data
-- ============================================================

-- 删除空几何
DELETE FROM locations
WHERE ST_IsEmpty(geom);

-- 删除无效几何
DELETE FROM locations
WHERE NOT ST_IsValid(geom);

-- 删除在某范围内的数据
DELETE FROM locations
WHERE ST_Within(
    geom,
    ST_GeomFromText('POLYGON((0 0, 100 0, 100 100, 0 100, 0 0))', 4326)
);