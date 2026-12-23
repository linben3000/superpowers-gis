# SRID 参考

## 常用坐标系

### 地理坐标系

| SRID | 名称 | 单位 | 说明 |
|------|------|------|------|
| 4326 | WGS 84 | 度 | GPS 标准，全球通用 |
| 4267 | NAD 27 | 度 | 北美 Datum 1927 |
| 4269 | NAD 83 | 度 | 北美 Datum 1983 |
| 4490 | CGCS2000 | 度 | 中国 2000 大地坐标系 |
| 4610 | Hong Kong 1980 | 度 | 香港 1980 |
| 4833 | Taiwan 1997 | 度 | 台湾 |

### 投影坐标系

| SRID | 名称 | 区域 |
|------|------|------|
| 3857 | Web Mercator | 全球 (Google Maps, OSM) |
| 3395 | Mercator | 全球 |
| 32601-32660 | UTM Zone 1N-60N | 北半球 |
| 32701-32760 | UTM Zone 1S-60S | 南半球 |
| 32649 | UTM Zone 49N | 中国东部 |
| 32650 | UTM Zone 50N | 中国中部 |
| 32651 | UTM Zone 51N | 中国西部 |

### 中国常用坐标系

| SRID | 名称 | 说明 |
|------|------|------|
| 4490 | CGCS2000 / China Geodetic System 2000 | 中国官方坐标系 |
| 4326 | WGS84 | GPS 通用 |
| 3857 | Web Mercator | Web 地图 |
| 32649 | UTM Zone 49N | 中国 (73-78°E) |
| 32650 | UTM Zone 50N | 中国 (78-84°E) |
| 32651 | UTM Zone 51N | 中国 (84-90°E) |
| 32652 | UTM Zone 52N | 中国 (90-96°E) |
| 32653 | UTM Zone 53N | 中国 (96-102°E) |

### 本地坐标系

| SRID | 名称 | 区域 |
|------|------|------|
| 2326 | Hong Kong 1980 Grid System | 香港 |
| 2327 | Hong Kong 1980 Grid System (OBS) | 香港 |
| 24100 | Macau 1920 | 澳门 |
| 102100 | ESRI:102100 | Web Mercator Auxiliary Sphere |

## 坐标系查询

```sql
-- 查看可用坐标系
SELECT * FROM spatial_ref_sys
WHERE srtext LIKE '%China%'
   OR proj4text LIKE '%China%'
   OR auth_name = 'EPSG';

-- 搜索特定坐标系
SELECT srtext, proj4text
FROM spatial_ref_sys
WHERE srid = 4326;

-- 搜索国家
SELECT srid, srtext
FROM spatial_ref_sys
WHERE srtext ILIKE '%beijing%';
```

## 坐标系转换

```sql
-- WGS84 转 Web Mercator
SELECT ST_Transform(
    ST_GeomFromText('POINT(116.4074 39.9042)', 4326),
    3857
);

-- Web Mercator 转 WGS84
SELECT ST_Transform(
    ST_GeomFromText('POINT(12957628.1 4825473.9)', 3857),
    4326
);

-- CGCS2000 转 WGS84
SELECT ST_Transform(
    ST_GeomFromText('POINT(116.4074 39.9042)', 4490),
    4326
);

-- UTM Zone 50N
SELECT ST_Transform(
    ST_GeomFromText('POINT(116.4074 39.9042)', 4326),
    32650
);
```

## 坐标系选择建议

| 用途 | 推荐 SRID |
|------|----------|
| 全球地图 | 4326 (WGS84) |
| Web 地图 | 3857 (Web Mercator) |
| 中国区域 | 4490 (CGCS2000) 或 4326 |
| 本地区域 | 对应 UTM Zone |
| 距离计算（大范围） | Geography 类型 (4326) |
| 距离计算（小范围） | 对应 UTM Zone |

## 注意事项

1. **SRID 必须匹配**: 几何的 SRID 必须与空间参考系统表中的 SRID 一致
2. **单位**: 地理坐标系使用度，投影坐标系使用米
3. **中国坐标系**: 境内项目推荐使用 CGCS2000 (4490) 或 WGS84 (4326)
4. **Web 地图**: 主流 Web 地图使用 Web Mercator (3857)