-- ============================================================
-- MVT 瓦片服务函数模板
-- MVT Tile Service Functions Template
-- ============================================================

-- ============================================================
-- 1. 基础瓦片服务函数
-- Basic Tile Service Function
-- ============================================================

CREATE OR REPLACE FUNCTION public.my_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea AS $$
    SELECT ST_AsMVT(
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'default'
    )
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y);
$$ LANGUAGE SQL IMMUTABLE;

-- ============================================================
-- 2. 带属性的瓦片服务
-- Tile Service with Attributes
-- ============================================================

CREATE OR REPLACE FUNCTION public.buildings_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea AS $$
    SELECT ST_AsMVT(q, 'default')
    FROM (
        SELECT
            ST_AsMVTGeom(
                geom,
                ST_TileEnvelope(z, x, y),
                4096, 0, true
            ) AS geom,
            name,
            height,
            type
        FROM buildings
        WHERE geom && ST_TileEnvelope(z, x, y)
    ) AS q;
$$ LANGUAGE SQL IMMUTABLE;

-- ============================================================
-- 3. 多层瓦片服务
-- Multi-Layer Tile Service
-- ============================================================

CREATE OR REPLACE FUNCTION public.combined_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea AS $$
    SELECT ST_AsMVT(q, 'default')
    FROM (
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

        UNION ALL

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
            'water' AS layer
        FROM water_bodies
        WHERE geom && ST_TileEnvelope(z, x, y)
    ) AS q;
$$ LANGUAGE SQL IMMUTABLE;

-- ============================================================
-- 4. 简化级别控制函数
-- Simplification Level Control Function
-- ============================================================

CREATE OR REPLACE FUNCTION public.adaptive_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea AS $$
DECLARE
    tolerance float;
    scale_factor float;
BEGIN
    -- 根据缩放级别设置简化参数
    scale_factor := 10 ^ (-z * 0.2);
    tolerance := scale_factor;

    SELECT ST_AsMVT(
        ST_AsMVTGeom(
            ST_SimplifyPreserveTopology(geom, tolerance),
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'default'
    )
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y);
$$ LANGUAGE plpgsql IMMUTABLE;

-- ============================================================
-- 5. 样式化瓦片（带分类颜色）
-- Styled Tile Function
-- ============================================================

CREATE OR REPLACE FUNCTION public.styled_buildings_tile(
    z integer,
    x integer,
    y integer
)
RETURNS bytea AS $$
    SELECT ST_AsMVT(q, 'default')
    FROM (
        SELECT
            ST_AsMVTGeom(
                geom,
                ST_TileEnvelope(z, x, y),
                4096, 0, true
            ) AS geom,
            name,
            height,
            -- 根据高度设置颜色类别
            CASE
                WHEN height > 100 THEN 'tall'
                WHEN height > 50 THEN 'medium'
                ELSE 'low'
            END AS category
        FROM buildings
        WHERE geom && ST_TileEnvelope(z, x, y)
    ) AS q;
$$ LANGUAGE SQL IMMUTABLE;

-- ============================================================
-- 6. GeoJSON 瓦片服务
-- GeoJSON Tile Service
-- ============================================================

CREATE OR REPLACE FUNCTION public.geojson_tile(
    z integer,
    x integer,
    y integer
)
RETURNS jsonb AS $$
DECLARE
    bounds geometry;
BEGIN
    bounds := ST_TileEnvelope(z, x, y);

    RETURN (
        SELECT jsonb_build_object(
            'type', 'FeatureCollection',
            'features', jsonb_agg(feature)
        )
        FROM (
            SELECT jsonb_build_object(
                'type', 'Feature',
                'geometry', ST_AsGeoJSON(geom),
                'properties', to_jsonb(t.*)
            ) AS feature
            FROM my_table t
            WHERE geom && bounds
        ) AS features
    );
$$ LANGUAGE plpgsql IMMUTABLE;

-- ============================================================
-- 7. 瓦片统计函数
-- Tile Statistics Function
-- ============================================================

CREATE OR REPLACE FUNCTION public.tile_stats(
    z integer,
    x integer,
    y integer
)
RETURNS jsonb AS $$
DECLARE
    bounds geometry;
BEGIN
    bounds := ST_TileEnvelope(z, x, y);

    RETURN (
        SELECT jsonb_build_object(
            'zoom', z,
            'x', x,
            'y', y,
            'feature_count', COUNT(*),
            'bounds', ST_AsGeoJSON(bounds)
        )
        FROM my_table
        WHERE geom && bounds
    );
$$ LANGUAGE plpgsql IMMUTABLE;

-- ============================================================
-- 8. 缓存键生成
-- Cache Key Generation
-- ============================================================

CREATE OR REPLACE FUNCTION public.tile_cache_key(
    z integer,
    x integer,
    y integer,
    layer text DEFAULT 'default'
)
RETURNS text AS $$
BEGIN
    RETURN layer || '/' || z || '/' || x || '/' || y;
END;
$$ LANGUAGE plpgsql IMMUTABLE STRICT;

-- ============================================================
-- 9. 瓦片坐标转换
-- Tile Coordinate Conversion
-- ============================================================

-- 像素坐标转地理坐标
CREATE OR REPLACE FUNCTION public.pixel_to_geo(
    z integer,
    x integer,
    y integer,
    pixel_x integer,
    pixel_y integer,
    tile_size integer DEFAULT 256
)
RETURNS geometry AS $$
DECLARE
    n float;
    x_origin float;
    y_origin float;
    res float;
    px float;
    py float;
    lon float;
    lat float;
BEGIN
    n := 2 ^ z;
    res := 360 / n / tile_size;
    x_origin := -180;
    y_origin := 180;

    px := pixel_x * res + x_origin + x * tile_size * res;
    py := y_origin - pixel_y * res - y * tile_size * res;

    lat := degrees(atan(exp(py * 2 * 3.14159 / 360)) * 90 - 90;
    lon := px;

    RETURN ST_SetSRID(ST_MakePoint(lon, lat), 4326);
END;
$$ LANGUAGE plpgsql IMMUTABLE;