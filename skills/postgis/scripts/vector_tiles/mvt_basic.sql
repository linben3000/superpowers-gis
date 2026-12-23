-- ============================================================
-- 矢量瓦片基础模板
-- Vector Tiles Basic Template
-- ============================================================

-- ============================================================
-- 1. 基础 MVT 生成
-- Basic MVT Generation
-- ============================================================

-- 简单 MVT 查询
SELECT ST_AsMVT(
    ST_AsMVTGeom(
        geom,
        ST_TileEnvelope(0, 0, 0),
        4096, 0, true
    ),
    'layer_name'
)
FROM my_table;

-- 带属性
SELECT ST_AsMVT(
    ST_AsMVTGeom(
        geom,
        ST_TileEnvelope(0, 0, 0),
        4096, 0, true
    ),
    'buildings',
    4096,
    name,
    type,
    height
)
FROM buildings;

-- ============================================================
-- 2. 带过滤的 MVT 查询
-- MVT Query with Filtering
-- ============================================================

-- Zoom Level 0 (世界)
SELECT ST_AsMVT(
    ST_AsMVTGeom(
        ST_Simplify(geom, 10),
        ST_TileEnvelope(0, 0, 0),
        4096, 0, true
    ),
    'layer'
)
FROM countries;

-- Zoom Level 5-10
SELECT ST_AsMVT(
    ST_AsMVTGeom(
        geom,
        ST_TileEnvelope(z, x, y),
        4096, 0, true
    ),
    'layer'
)
FROM my_table
WHERE geom && ST_TileEnvelope(z, x, y);

-- ============================================================
-- 3. 动态 MVT 函数
-- Dynamic MVT Function
-- ============================================================

-- 创建瓦片函数
CREATE OR REPLACE FUNCTION public.get_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea
LANGUAGE plpgsql
AS $$
DECLARE
    mvt bytea;
BEGIN
    SELECT ST_AsMVT(
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'my_layer'
    )
    INTO mvt
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y);

    RETURN mvt;
END;
$$ IMMUTABLE;

-- ============================================================
-- 4. 多层 MVT
-- Multi-Layer MVT
-- ============================================================

-- 多层查询
SELECT ST_AsMVT(
    row,
    'default'
)
FROM (
    SELECT
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ) AS geom,
        name,
        'buildings' AS layer
    FROM buildings
    WHERE geom && ST_TileEnvelope(z, x, y)

    UNION ALL

    SELECT
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ) AS geom,
        name,
        'roads' AS layer
    FROM roads
    WHERE geom && ST_TileEnvelope(z, x, y)
) AS row;

-- ============================================================
-- 5. 简化级别控制
-- Simplification Level Control
-- ============================================================

CREATE OR REPLACE FUNCTION get_tile_advanced(
    z integer,
    x integer,
    y integer
)
RETURNS bytea
LANGUAGE plpgsql
AS $$
DECLARE
    mvt bytea;
    tolerance float;
BEGIN
    -- 根据缩放级别设置容差
    tolerance := CASE
        WHEN z <= 5 THEN 1.0
        WHEN z <= 10 THEN 0.1
        WHEN z <= 14 THEN 0.01
        ELSE 0.001
    END;

    SELECT ST_AsMVT(
        ST_AsMVTGeom(
            ST_SimplifyPreserveTopology(geom, tolerance),
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'layer'
    )
    INTO mvt
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y);

    RETURN mvt;
END;
$$ IMMUTABLE;

-- ============================================================
-- 6. 属性过滤 MVT
-- MVT with Attribute Filtering
-- ============================================================

CREATE OR REPLACE FUNCTION get_filtered_tile(
    z integer,
    x integer,
    y integer,
    filter_type text DEFAULT NULL
)
RETURNS bytea
LANGUAGE plpgsql
AS $$
DECLARE
    mvt bytea;
BEGIN
    SELECT ST_AsMVT(
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'layer'
    )
    INTO mvt
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y)
    AND (filter_type IS NULL OR type = filter_type);

    RETURN mvt;
END;
$$ IMMUTABLE;