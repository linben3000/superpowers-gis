# Docker 安装指南

使用 Docker 安装 GeoServer。

## 方式 1: Docker Compose（推荐）

项目已提供 `docker-compose.yml` 文件。

### 文件结构

```yaml
version: "3.8"
services:
  geoserver:
    image: kartoza/geoserver:latest
    ports:
      - 8080:8080
    environment:
      - HOST=postgis
    depends_on:
      postgis:
        condition: service_healthy
    healthcheck:
      test: curl --fail -s http://localhost:8080/ || exit 1

  postgis:
    image: kartoza/postgis:latest
    ports:
      - 5432:5432
    healthcheck:
      test: "PGPASSWORD=${POSTGRES_PASSWORD} pg_isready -h 127.0.0.1"

  pgadmin:
    image: dpage/pgadmin4:latest
    ports:
      - 5050:80
```

### 启动

```bash
# 复制环境变量文件
cp .env.example .env

# 启动所有服务
docker-compose up -d

# 查看状态
docker-compose ps

# 查看日志
docker-compose logs -f geoserver
```

### 访问

| 服务 | URL | 凭据 |
|------|-----|------|
| GeoServer | http://localhost:8080/geoserver | admin / geoserver |
| pgAdmin | http://localhost:5050 | admin@admin.com / pgadmin |

---

## 方式 2: 单容器

### 基本启动

```bash
docker run -d -p 8080:8080 \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver
```

### 带扩展安装

```bash
docker run -d -p 8080:8080 \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  -e STABLE_EXTENSIONS="vectortiles,monitor,netcdf" \
  -e INITIAL_MEMORY=2G \
  -e MAXIMUM_MEMORY=4G \
  kartoza/geoserver
```

### 带持久化数据

```bash
# 创建数据卷
docker volume create geoserver_data

# 运行并持久化
docker run -d -p 8080:8080 \
  -v geoserver_data:/geoserver_data \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver
```

---

## 环境变量

### GeoServer 配置

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `GEOSERVER_ADMIN_USER` | admin | 管理员用户名 |
| `GEOSERVER_ADMIN_PASSWORD` | geoserver | 管理员密码 |
| `INITIAL_MEMORY` | 2G | 初始内存 |
| `MAXIMUM_MEMORY` | 4G | 最大内存 |
| `STABLE_EXTENSIONS` | - | 稳定扩展列表 |
| `COMMUNITY_EXTENSIONS` | - | 社区扩展列表 |
| `GEOSERVER_PORT` | 8080 | 端口 |

### PostGIS 配置

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `POSTGRES_DB` | db | 数据库名 |
| `POSTGRES_USER` | admin | 用户名 |
| `POSTGRES_PASSWORD` | postgres | 密码 |
| `POSTGRES_MULTIPLE_EXTENSIONS` | postgis,hstore | PostGIS 扩展 |

### 扩展列表（STABLE_EXTENSIONS）

```bash
# 可用扩展
STABLE_EXTENSIONS="h2,pyramid,css,sqlserver,monitor,netcdf,ogcapi-features"

# 常用组合
STABLE_EXTENSIONS="vectortiles,monitor,netcdf"          # 基础 GIS
STABLE_EXTENSIONS="vectortiles,monitor,netcdf,geopkg"  # 加 GeoPackage
STABLE_EXTENSIONS="vectortiles,monitor,netcdf,geofence"  # 加 GeoFence
```

---

## 数据持久化

### 方式 1: Docker Volume

```bash
# 创建命名卷
docker volume create geoserver_data

# 使用卷
docker run -d -p 8080:8080 \
  -v geoserver_data:/geoserver_data \
  kartoza/geoserver
```

### 方式 2: 主机目录

```bash
# 主机目录
mkdir -p ~/geoserver/data

# 挂载
docker run -d -p 8080:8080 \
  -v ~/geoserver/data:/geoserver_data \
  kartoza/geoserver
```

---

## 网络配置

### 外部访问

```bash
docker run -d -p 8080:8080 \
  -e ALLOW_IP_RANGE=0.0.0.0/0 \
  kartoza/geoserver
```

### HTTPS

需要反向代理（如 nginx）配置 SSL。

---

## 常用命令

### 启动/停止

```bash
# 启动
docker-compose start geoserver

# 停止
docker-compose stop geoserver

# 重启
docker-compose restart geoserver
```

### 日志

```bash
# 查看日志
docker-compose logs -f geoserver

# 最近 100 行
docker-compose logs --tail=100 geoserver
```

### 进入容器

```bash
docker exec -it geoserver_geoserver_1 bash
```

---

## 升级

### 拉取新版本

```bash
# 拉取新镜像
docker pull kartoza/geoserver:2.28.x

# 修改 docker-compose.yml
# image: kartoza/geoserver:2.28.x

# 重启
docker-compose up -d
```

### 迁移数据

```bash
# 备份数据
docker cp geoserver_geoserver_1:/geoserver_data ~/backup/

# 在新版本中恢复
docker run -d -p 8080:8080 \
  -v ~/geoserver_data:/geoserver_data \
  kartoza/geoserver:2.28.x
```

---

## 健康检查

```bash
# 检查健康状态
curl -f http://localhost:8080/geoserver/api/health

# Docker 健康检查
docker inspect geoserver_geoserver_1 --format='{{.State.Health}}'
```

---

## 故障排除

### 容器无法启动

```bash
# 查看日志
docker-compose logs geoserver

# 检查端口占用
netstat -tlnp | grep 8080
```

### 内存不足

```bash
# 增加内存
docker run -d -p 8080:8080 \
  -e INITIAL_MEMORY=4G \
  -e MAXIMUM_MEMORY=8G \
  kartoza/geoserver
```

### 扩展安装失败

```bash
# 检查扩展列表
docker exec geoserver_geoserver_1 cat /var/geoserver/extensions.log