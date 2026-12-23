---
name: geoserver-install
description: 帮助用户安装和配置 GeoServer：Docker 部署、本地二进制安装（Linux/Windows）、WAR 部署（Tomcat）；安装和管理 GeoServer 扩展（Vector Tiles、Monitoring、WPS Download、GeoPackage、NetCDF、Importer、Geofence、CSS 样式等）；管理社区模块（OGC API、GSR、Backup/Restore、GeoParquet 等）；版本升级和故障排除。
---

# GeoServer 安装与扩展管理技能

本技能帮助用户安装、配置和管理 GeoServer。GeoServer 是一个开源的空间数据发布服务器，支持 WMS、WFS、WCS 等 OGC 标准。

## 前置要求

### Java 环境

GeoServer 需要 **Java 17** 或 **Java 21**。

```bash
# Linux - 检查 Java 版本
java -version

# Linux - 安装 Java 17 (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install openjdk-17-jdk

# Linux - 安装 Java 21
sudo apt-get install openjdk-21-jdk

# Windows - 使用 Adoptium 下载
# https://adoptium.net/temurin/releases/?version=17
```

## 安装方式

### 方式 1: Docker 安装（推荐）

```bash
# 单容器快速启动
docker run -d -p 8080:8080 \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver

# 使用 Docker Compose（项目已提供）
docker-compose up -d
```

详细说明见: `references/installation/docker.md`

### 方式 2: Linux 本地安装

```bash
# 1. 下载 GeoServer
wget https://build.geoserver.org/geoserver/2.28.0/bin/release/geoserver-2.28.0-bin.zip

# 2. 解压到安装目录
sudo unzip -o geoserver-2.28.0-bin.zip -d /usr/share/

# 3. 设置环境变量
export GEOSERVER_HOME=/usr/share/geoserver
export GEOSERVER_PORT=8080
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk

# 4. 启动 GeoServer
cd $GEOSERVER_HOME/bin
sh startup.sh
```

详细说明见: `references/installation/linux.md`

### 方式 3: Windows 本地安装

```powershell
# PowerShell 安装脚本
# 运行 install.ps1 脚本，按提示操作
.\scripts\install.ps1
```

详细说明见: `references/installation/windows.md`

### 方式 4: WAR 部署到 Tomcat

```bash
# 1. 下载 WAR
wget https://build.geoserver.org/geoserver/2.28.0/war/geoserver-2.28.0.war

# 2. 部署到 Tomcat
cp geoserver-2.28.0.war $CATALINA_HOME/webapps/

# 3. 访问
# http://localhost:8080/geoserver
```

详细说明见: `references/installation/war.md`

## 扩展管理

### 常用稳定扩展列表

| 扩展 | 用途 | 文件名 |
|------|------|--------|
| Vector Tiles | Mapbox/GeoJSON 切片 | `*vectortiles*` |
| WPS Download | 数据下载 | `*wps-download*` |
| GeoPackage | SQLite 格式 | `*geopkg*` |
| Monitoring | 请求监控 | `*monitor*` |
| Importer | 数据导入 | `*importer*` |
| NetCDF | NetCDF 栅格 | `*netcdf*` |
| KML | KML 输出 | `*kml*` |
| GRIB | GRIB 栅格 | `*grib*` |
| GeoFence | 权限控制 | `*geofence*` |
| CSS Styling | CSS 样式 | `*css*` |

扩展完整列表见: `references/extensions.md`

### 安装扩展

#### 方法 1: 使用脚本安装

```bash
# Linux
./scripts/install_extensions.sh vectortiles monitor

# Windows PowerShell
.\scripts\install_extensions.ps1 -Extensions @("vectortiles", "monitor")
```

#### 方法 2: 手动安装

```bash
# 1. 确定版本
VERSION="2.28.0"

# 2. 下载扩展
wget https://build.geoserver.org/geoserver/$VERSION/release/geoserver-$VERSION-vectortiles-plugin.zip

# 3. 解压到 WEB-INF/lib
unzip -o geoserver-$VERSION-vectortiles-plugin.zip \
  -d $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/

# 4. 重启
cd $GEOSERVER_HOME/bin
sh shutdown.sh
sh startup.sh
```

#### Docker 环境变量安装

```bash
# 使用环境变量安装扩展
docker run -d -p 8080:8080 \
  -e STABLE_EXTENSIONS="vectortiles,monitor,netcdf" \
  -e COMMUNITY_EXTENSIONS="ogcapi-features" \
  kartoza/geoserver
```

### 验证扩展安装

```bash
# 方法 1: 管理界面
# 登录 http://localhost:8080/geoserver
# 查看 "About & Status" -> "Server Status"

# 方法 2: REST API
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json
```

## 社区模块

社区模块是正在开发中的功能，需要安装匹配的 nightly 版本。

| 模块 | 用途 |
|------|------|
| ogcapi-features | OGC API Features |
| gsr | GeoServer REST API |
| backup-restore | 备份恢复 |
| geoparquet | Parquet 格式 |
| stac | STAC API |

```bash
# 下载社区模块（需要 nightly 版本）
VERSION="2.28.x"
wget https://build.geoserver.org/geoserver/$VERSION/community-latest/geoserver-$VERSION-ogcapi-features-plugin.zip
```

## 配置管理

### JVM 内存配置

```bash
# Linux - 编辑 startup.sh
export GEOSERVER_INITIAL_MEMORY=2048
export GEOSERVER_MAXIMUM_MEMORY=4096

# Windows - 系统属性 -> 环境变量
GEOSERVER_INITIAL_MEMORY=2048M
GEOSERVER_MAXIMUM_MEMORY=4096M
```

### 数据目录

```bash
# 设置数据目录
export GEOSERVER_DATA_DIR=/data/geoserver
```

### 端口配置

```bash
# 修改端口
# Linux: startup.sh 或 bin/setenv.sh
export GEOSERVER_PORT=8081

# Windows: service.xml 或系统属性
```

## 版本升级

### 升级步骤

```bash
# 1. 备份数据目录
cp -r $GEOSERVER_DATA_DIR $GEOSERVER_DATA_DIR.backup

# 2. 停止 GeoServer
cd $GEOSERVER_HOME/bin
sh shutdown.sh

# 3. 下载新版本
wget https://build.geoserver.org/geoserver/2.28.x/bin/release/geoserver-2.28.x-bin.zip

# 4. 解压覆盖
sudo unzip -o geoserver-2.28.x-bin.zip -d /usr/share/geoserver

# 5. 重新安装扩展（匹配新版本）
./scripts/install_extensions.sh vectortiles monitor

# 6. 启动
cd $GEOSERVER_HOME/bin
sh startup.sh
```

### Docker 升级

```bash
# 拉取新镜像
docker pull kartoza/geoserver:2.28.x

# 重新运行（数据持久化）
docker run -d -p 8080:8080 \
  -v geoserver_data:/geoserver_data \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver:2.28.x
```

详细版本信息见: `references/versions.md`

## 故障排除

### 常见问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 启动失败 | Java 版本不对 | 安装 Java 17/21 |
| 内存不足 | JVM 内存配置 | 增加 -Xmx 值 |
| 端口占用 | 8080 被占用 | 修改端口或关闭占用进程 |
| 扩展冲突 | 扩展版本不匹配 | 重新安装匹配版本 |
| 页面空白 | 数据目录权限 | 检查目录权限 |

### 诊断命令

```bash
# 检查 Java 版本
java -version

# 检查端口
netstat -tlnp | grep 8080
lsof -i :8080

# 查看日志
tail -f $GEOSERVER_HOME/bin/startup.log

# 检查扩展
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json | grep -i plugin
```

详细故障排除见: `references/troubleshooting.md`

## 脚本工具

### 可用脚本

| 脚本 | 用途 |
|------|------|
| `scripts/check_java.py` | 检查 Java 版本 |
| `scripts/check_version.py` | 检查 GeoServer 版本 |
| `scripts/download_extension.py` | 下载扩展 |
| `scripts/install.sh` | Linux 安装 |
| `scripts/install.ps1` | Windows 安装 |
| `scripts/install_extensions.sh` | 安装扩展 |
| `scripts/validate.py` | 验证安装 |

### 使用示例

```bash
# 检查 Java 版本
python scripts/check_java.py

# 检查 GeoServer 版本
python scripts/check_version.py -u http://localhost:8080/geoserver

# 下���扩展
python scripts/download_extension.py vectortiles

# 验证安装
python scripts/validate.py -u http://localhost:8080/geoserver -U admin -P geoserver
```

## 默认凭据

- 用户名: `admin`
- 密码: `geoserver`

## 相关文件

- 安装详细指南: `references/installation/`
- 扩展列表: `references/extensions.md`
- 版本信息: `references/versions.md`
- 故障排除: `references/troubleshooting.md`