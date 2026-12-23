---
name: postgis
description: PostGIS 是 PostgreSQL 的空间扩展，提供地理空间数据存储、索引、查询和分析功能。包括空间数据类型（Geometry/Geography）、空间索引（GiST）、空间函数（ST_Distance, ST_Intersects, ST_Buffer 等）、空间分析（聚类、Voronoi、凸包）、矢量瓦片（MVT/ST_AsMVT）、路径分析（pgRouting）等。适用于 GIS 应用开发、空间数据库管理、路径规划、位置服务等场景。当用户提到 PostGIS、空间数据库、pgRouting、空间查询、MVT 矢量瓦片、路径规划、地理编码时使用此技能。
---

# PostGIS 技能指南

PostGIS 是 PostgreSQL 的空间扩展，为 PostgreSQL 添加了存储、索引和查询地理空间数据的能力。

## 1. 安装

### 1.1 PostgreSQL 安装

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

**Windows:**
- 下载 PostgreSQL: https://www.postgresql.org/download/windows/
- 或使用 EDB 安装器: https://www.enterprisedb.com/downloads/postgres-postgresql-downloads

**Docker:**
```bash
docker run -d --name postgres \
  -e POSTGRES_PASSWORD=secret \
  -e POSTGRES_DB=gisdb \
  postgres:15
```

### 1.2 PostGIS 安装

**Ubuntu/Debian:**
```bash
sudo apt-get install postgis postgresql-15-postgis-3
```

**Windows:**
- 在 PostgreSQL 安装时勾选 PostGIS 扩展

**Docker:**
```bash
# 方式1: 使用官方 PostGIS 镜像
docker run -d --name postgis \
  -e POSTGRES_PASSWORD=secret \
  -e POSTGRES_DB=gisdb \
  postgis/postgis:15-3.4

# 方式2: 在已有 PostgreSQL 容器中安装
docker exec -it postgres psql -U postgres -c "CREATE EXTENSION postgis;"
```

### 1.3 pgRouting 安装

**Ubuntu/Debian:**
```bash
sudo apt-get install postgresql-15-pgrouting
```

**Docker:**
```bash
docker run -d --name pgrouting \
  -e POSTGRES_PASSWORD=secret \
  crunchydata/pgrouting:pg15
```

**源码编译:**
```bash
# 下载源码
git clone https://github.com/pgRouting/pgrouting.git
cd pgrouting
mkdir build && cd build
cmake ..
make && sudo make install
```

## 2. 启用扩展

```sql
-- 创建数据库
CREATE DATABASE gisdb;

-- 连接数据库
\c gisdb

-- 启用 PostGIS
CREATE EXTENSION postgis;

-- 启用其他扩展（可选）
CREATE EXTENSION postgis_raster;      -- 栅格支持
CREATE EXTENSION postgis_topology;    -- 拓扑支持
CREATE EXTENSION postgis_tiger_geocoder; -- 地址编码
CREATE EXTENSION pgrouting;          -- 路由支持

-- 验证安装
SELECT PostGIS_Full_Version();
SELECT pgr_version();
```

## 3. 基础操作

### 3.1 数据类型

PostGIS 提供两种主要的空间数据类型：

- **Geometry**: 平面坐标系，适合小范围区域
- **Geography**: 球面坐标系（WGS84），适合大范围全球数据

```sql
-- 创建带几何列的表
CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    geom GEOMETRY(Point, 4326)
);

-- Geography 类型
CREATE TABLE places (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    geom GEOGRAPHY(Point, 4326)
);
```

### 3.2 常用 SRID

| SRID | 说明 |
|------|------|
| 4326 | WGS84 经纬度 |
| 3857 | Web Mercator (Google Maps) |
| 4490 | China Geodetic Coordinate System 2000 (CGCS2000) |
| 32650 | UTM Zone 50N |
| 32649 | UTM Zone 49N |

### 3.3 插入空间数据

```sql
-- WKT 插入
INSERT INTO locations (name, geom)
VALUES ('Beijing', ST_GeomFromText('POINT(116.4074 39.9042)', 4326));

-- GeoJSON 插入
INSERT INTO locations (name, geom)
VALUES ('Shanghai', ST_GeomFromGeoJSON('{"type":"Point","coordinates":[121.4737,31.2304]}'));

-- 使用 ST_MakePoint
INSERT INTO locations (name, geom)
VALUES ('Guangzhou', ST_SetSRID(ST_MakePoint(113.2644, 23.1291), 4326));
```

### 3.4 空间索引

```sql
-- 创建空间索引
CREATE INDEX idx_locations_geom ON locations USING GIST (geom);

-- 分析表以更新统计信息
ANALYZE locations;
```

## 4. 空间函数

### 4.1 几何构造

```sql
-- 点
ST_Point(x, y)
ST_MakePoint(x, y, z, m)

-- 线
ST_MakeLine(geom1, geom2)
ST_LineFromText('LINESTRING(0 0, 1 1, 2 2)', 4326)

-- 面
ST_PolygonFromText('POLYGON((0 0, 1 0, 1 1, 0 1, 0 0))', 4326)
ST_MakePolygon(linestring)
```

### 4.2 空间关系

```sql
-- 相交
SELECT ST_Intersects(
    ST_Buffer(geom1, 0.1),
    geom2
);

-- 包含
SELECT ST_Contains(
    ST_GeomFromText('POLYGON((0 0, 10 0, 10 10, 0 10, 0 0))', 4326),
    ST_GeomFromText('POINT(5 5)', 4326)
);

-- 在范围内（距离）
SELECT ST_DWithin(
    geom1,
    geom2,
    1000  -- 米
);
```

### 4.3 度量函数

```sql
-- 距离（Geometry - 单位取决于 SRID）
SELECT ST_Distance(
    ST_GeomFromText('POINT(116.4074 39.9042)', 4326),
    ST_GeomFromText('POINT(121.4737 31.2304)', 4326)
);

-- 距离（Geography - 单位：米）
SELECT ST_Distance(
    ST_GeographyFromText('SRID=4326;POINT(116.4074 39.9042)'),
    ST_GeographyFromText('SRID=4326;POINT(121.4737 31.2304)')
);

-- 面积
SELECT ST_Area(geom);

-- 长度
SELECT ST_Length(geom);
```

### 4.4 坐标转换

```sql
-- 投影转换
SELECT ST_Transform(
    ST_GeomFromText('POINT(116.4074 39.9042)', 4326),
    3857  -- Web Mercator
);

-- SRID 设置/获取
SELECT ST_SRID(geom);
SELECT ST_SetSRID(geom, 4326);
```

## 5. 空间分析

### 5.1 聚类分析

```sql
-- K-means 聚类
SELECT
    id,
    name,
    geom,
    ST_ClusterKMeans(geom, 5) OVER () AS cluster_id
FROM locations;

-- DBSCAN 聚类
SELECT
    id,
    geom,
    ST_ClusterDBSCAN(geom, eps := 1000, minpoints := 3) OVER () AS cluster_id
FROM locations;

-- 聚类统计
SELECT
    cluster_id,
    COUNT(*) AS count,
    ST_Centroid(ST_Collect(geom)) AS centroid
FROM (
    SELECT
        geom,
        ST_ClusterKMeans(geom, 5) OVER () AS cluster_id
    FROM locations
) sub
GROUP BY cluster_id;
```

### 5.2 Voronoi 图

```sql
-- 生成 Voronoi 图
SELECT ST_VoronoiDiagram(
    ST_Collect(geom)
) AS voronoi
FROM locations;
```

### 5.3 凸包与边界

```sql
-- 凸包
SELECT ST_ConvexHull(
    ST_Collect(geom)
) AS convex_hull
FROM locations;

-- 边界框
SELECT ST_Envelope(geom);

-- 边界
SELECT ST_Boundary(geom);
```

### 5.4 几何处理

```sql
-- 合并
SELECT ST_Union(geom1, geom2);

-- 交集
SELECT ST_Intersection(geom1, geom2);

-- 差集
SELECT ST_Difference(geom1, geom2);

-- 对称差集
SELECT ST_SymDifference(geom1, geom2);

-- 缓冲
SELECT ST_Buffer(geom, 1000);  -- 1000 米

-- 简化
SELECT ST_Simplify(geom, 0.01);

-- 分割
SELECT ST_Split(geom, blade);
```

## 6. 矢量瓦片

### 6.1 ST_AsMVT 基本用法

```sql
-- 基础 MVT 生成
SELECT ST_AsMVT(
    ST_AsMVTGeom(
        geom,
        ST_TileEnvelope(0, 0, 0),
        4096, 0, true
    ),
    'layer_name'
)
FROM my_table;

-- 多层 MVT
SELECT ST_AsMVT(row, 'layer_name')
FROM (
    SELECT
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ) AS geom,
        name,
        type
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y)
) AS row;
```

### 6.2 瓦片查询示例

```sql
-- 创建瓦片查询函数
CREATE OR REPLACE FUNCTION get_tile(
    z int, x int, y int
)
RETURNS bytea AS $$
BEGIN
    RETURN ST_AsMVT(
        ST_AsMVTGeom(
            geom,
            ST_TileEnvelope(z, x, y),
            4096, 0, true
        ),
        'my_layer'
    )
    FROM my_table
    WHERE geom && ST_TileEnvelope(z, x, y);
END;
$$ LANGUAGE plpgsql IMMUTABLE;
```

### 6.3 pg_tileserv 安装

**Docker:**
```bash
docker run -d -p 7800:7800 \
  -e DATABASE_URL=postgres://user:pass@host:5432/gisdb \
  crunchydata/pg_tileserv
```

**访问:** http://localhost:7800

## 7. 路径分析 (pgRouting)

### 7.1 准备工作

```sql
-- 创建边表
CREATE TABLE edges (
    id BIGSERIAL PRIMARY KEY,
    source BIGINT,
    target BIGINT,
    cost FLOAT,
    reverse_cost FLOAT,
    x1 FLOAT,
    y1 FLOAT,
    x2 FLOAT,
    y2 FLOAT,
    geom GEOMETRY(LineString, 4326)
);

-- 创建拓扑
SELECT pgr_createTopology('edges', 0.0001, 'geom', 'id');

-- 创建索引
CREATE INDEX idx_edges_source ON edges(source);
CREATE INDEX idx_edges_target ON edges(target);
```

### 7.2 最短路径 (Dijkstra)

```sql
-- 最短路径查询
SELECT
    seq,
    edge,
    node,
    cost,
    agg_cost,
    ST_AsText(geom) AS geom
FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,  -- 起点 ID
    10,  -- 终点 ID
    directed := true
) AS result
JOIN edges ON result.edge = edges.id;

-- 多起点到多终点
SELECT * FROM pgr_dijkstra(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    ARRAY[1, 2, 3],  -- 多个起点
    ARRAY[10, 20],     -- 多个终点
    directed := true
);
```

### 7.3 A* 算法

```sql
-- A* 最短路径（更适合长距离）
SELECT * FROM pgr_aStar(
    'SELECT id, source, target, cost, reverse_cost, x1, y1, x2, y2 FROM edges',
    start_vertex,
    end_vertex,
    directed := true
);
```

### 7.4 成本矩阵

```sql
-- 生成成本矩阵
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    ARRAY[1, 2, 3, 4, 5]
);

-- 保存为表
CREATE TABLE cost_matrix AS
SELECT * FROM pgr_dijkstraCostMatrix(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    (SELECT ARRAY_AGG(id) FROM edges)
);
```

### 7.5 行驶距离

```sql
-- 计算从起点可到达的所有节点及其距离
SELECT
    node,
    edge,
    cost,
    agg_cost
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    1,    -- 起点
    1000, -- 最大距离（米）
    directed := true
);

-- 可达区域可视化
SELECT ST_Collect(geom)
FROM pgr_drivingDistance(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    1,
    1000
) AS result
JOIN edges ON result.edge = edges.id;
```

### 7.6 K 短路

```sql
-- K 条最短路径
SELECT * FROM pgr_KSP(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    start_vertex,
    end_vertex,
    k := 3  -- 返回 3 条路径
);
```

### 7.7 多途经点路径

```sql
-- 途径多个点的路径
SELECT * FROM pgr_dijkstraVia(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    ARRAY[1, 5, 10, 1],  -- 起点->途经点1->途经点2->返回起点
    directed := true
);
```

### 7.8 旅行商问题 (TSP)

```sql
-- 使用成本矩阵解决 TSP
WITH matrix AS (
    SELECT * FROM pgr_dijkstraCostMatrix(
        'SELECT id, source, target, cost, reverse_cost FROM edges',
        ARRAY[1, 2, 3, 4, 5]
    )
)
SELECT * FROM pgr_TSP(
    'SELECT * FROM matrix',
    start_id := 1
);

-- 欧几里得 TSP（直接使用坐标）
SELECT * FROM pgr_TSPeuclidean(
    'SELECT id, x, y FROM locations'
);
```

### 7.9 路径限制 (TRSP)

```sql
-- 带转向限制的路径
SELECT * FROM pgr_trsp(
    'SELECT id, source, target, cost, reverse_cost FROM edges',
    start_vertex,
    end_vertex,
    'SELECT restrictions FROM restrictions_table',  -- 限制规则
    directed := true
);
```

### 7.10 双向 Dijkstra

```sql
-- 双向搜索（更快）
SELECT * FROM pgr_bdDijkstra(
    'SELECT id, source, target, cost, reverse_cost, geom FROM edges',
    start_vertex,
    end_vertex
);
```

### 7.11 其他分析

```sql
-- 最小生成树
SELECT * FROM pgr_prim(
    'SELECT id, source, target, cost FROM edges'
);

-- 最大流
SELECT * FROM pgr_maxFlow(
    'SELECT id, source, target, capacity FROM edges',
    source_vertex,
    sink_vertex
);

-- 图收缩优化（大数据集预处理）
SELECT * FROM pgr_contraction(
    'SELECT id, source, target, cost FROM edges',
    'SELECT * FROM (VALUES (1, 1), (2, 2)) AS t(type, degree)'
);
```

## 8. 常用 SQL 模式

### 8.1 距离查询

```sql
-- 查找附近 N 个点
SELECT id, name,
    ST_Distance(geom, point_geom) AS distance
FROM locations
ORDER BY distance
LIMIT 10;

-- 查找范围内所有点
SELECT * FROM locations
WHERE ST_DWithin(geom, point_geom, 5000);  -- 5km
```

### 8.2 空间连接

```sql
-- 点在面内
SELECT
    points.name,
    polygons.name AS region
FROM points
JOIN polygons
ON ST_Contains(polygons.geom, points.geom);
```

### 8.3 聚合分析

```sql
-- 按区域聚合
SELECT
    region,
    COUNT(*) AS count,
    ST_Collect(geom) AS geom
FROM locations
GROUP BY region;
```

## 9. 性能优化

### 9.1 索引维护

```sql
-- 重建索引
REINDEX INDEX idx_locations_geom;

-- 检查索引使用
EXPLAIN ANALYZE
SELECT * FROM locations
WHERE ST_DWithin(geom, point_geom, 1000);
```

### 9.2 查询优化

```sql
-- 使用空间边界过滤
SELECT * FROM large_table
WHERE geom && ST_Buffer(point_geom, 0.1)
AND ST_DWithin(geom, point_geom, 0.1);

-- 分页优化
SELECT * FROM locations
ORDER BY geom <-> point_geom  -- KNN 排序
LIMIT 100;
```

## 10. 参考资料

- PostGIS 文档: https://postgis.net/documentation/
- pgRouting 文档: https://docs.pgrouting.org/
- PostGIS 速查表: https://postgis.net/docs/postgis_cheatsheet.html

## 11. 预置脚本

技能包含以下 SQL 脚本模板，位于 `scripts/` 目录：

**基础 (basic/):**
- `create_spatial_table.sql` - 创建空间表
- `insert_geometry.sql` - 插入几何数据
- `spatial_index.sql` - 空间索引

**空间分析 (analysis/):**
- `clustering.sql` - 聚类分析
- `voronoi.sql` - Voronoi 图
- `geometry_processing.sql` - 几何处理

**矢量瓦片 (vector_tiles/):**
- `mvt_basic.sql` - 基础 MVT
- `mvt_function.sql` - MVT 函数

**路径分析 (routing/):**
- `dijkstra.sql` - Dijkstra 最短路径
- `a_star.sql` - A* 算法
- `driving_distance.sql` - 行驶距离
- `tsp.sql` - 旅行商问题
- `cost_matrix.sql` - 成本矩阵
