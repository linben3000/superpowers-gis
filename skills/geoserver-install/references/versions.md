# GeoServer 版本指南

GeoServer 版本信息、升级指南和新功能。

## 当前版本

| 状态 | 版本 | 发布日期 |
|------|------|----------|
| 稳定版 | 2.28.3 | 2026-03-20 |
| 维护版 | 2.27.5 | 2026-02-18 |
| 开发版 | 3.0-RC | 2026-04-20 |

---

## 版本命名规则

- **Stable**: 稳定生产版本
- **Maintenance**: 长期维护版本（如 2.27.x）
- **Nightly/Dev**: 开发快照版本（如 2.28.x, 3.0-SNAPSHOT）

---

## 下载源

### 稳定版本

```
# 稳定版
https://build.geoserver.org/geoserver/2.28.0/bin/release/geoserver-2.28.0-bin.zip
https://build.geoserver.org/geoserver/2.28.0/war/geoserver-2.28.0.war

# Docker
kartoza/geoserver:2.28.0
```

### 维护版本

```
https://build.geoserver.org/geoserver/2.27.5/bin/release/geoserver-2.27.5-bin.zip

# Docker
kartoza/geoserver:2.27.5
```

### 开发版本 (Nightly)

```
# 最新的 2.28.x 开发版
https://build.geoserver.org/geoserver/2.28.x/bin/release/geoserver-2.28.x-bin.zip

# 3.0 开发版
https://build.geoserver.org/geoserver/3.0-SNAPSHOT/bin/release/geoserver-3.0-SNAPSHOT-bin.zip

# Docker
kartoza/geoserver:latest
kartoza/geoserver:2.28.x
```

---

## 版本选择建议

### 生产环境

使用 **Stable** 或 **Maintenance** 版本:

```bash
# 推荐
VERSION="2.28.3"

# 长期维护（如果需要更稳定）
VERSION="2.27.5"
```

### 开发/测试环境

可以使用 **Nightly** 版本尝试新功能:

```bash
# 试用新功能
VERSION="2.28.x"
# 或
VERSION="3.0-SNAPSHOT"
```

---

## 版本升级流程

### 二进制安装升级

```bash
# 1. 备份当前版本
cp -r $GEOSERVER_HOME $GEOSERVER_HOME.backup

# 2. 关闭 GeoServer
cd $GEOSERVER_HOME/bin
./shutdown.sh

# 3. 下载新版本
NEW_VERSION="2.28.3"
wget https://build.geoserver.org/geoserver/$NEW_VERSION/bin/release/geoserver-$NEW_VERSION-bin.zip

# 4. 解压覆盖
unzip -o geoserver-$NEW_VERSION-bin.zip -d /usr/share/

# 5. 恢复配置
# 复制旧配置文件到新版本
cp $GEOSERVER_HOME.backup/bin/setenv.sh $GEOSERVER_HOME/bin/

# 6. 重新安装扩展（新版本需要重新安装）
./install_extensions.sh vectortiles monitor

# 7. 启动
cd $GEOSERVER_HOME/bin
./startup.sh
```

### Docker 升级

```bash
# 1. 拉取新镜像
docker pull kartoza/geoserver:2.28.3

# 2. 停止当前容器
docker-compose stop geoserver

# 3. 修改版本
# 编辑 docker-compose.yml
# image: kartoza/geoserver:2.28.3

# 4. 启动新版本
docker-compose up -d

# 数据会自动保留（在数据卷中）
```

### WAR 升级

```bash
# 1. 停止 Tomcat
$CATALINA_HOME/bin/shutdown.sh

# 2. 备份数据目录
cp -r $GEOSERVER_HOME/data $GEOSERVER_HOME/data.backup

# 3. 移除旧版本
rm -rf $CATALINA_HOME/webapps/geoserver*

# 4. 部署新版本
wget https://build.geoserver.org/geoserver/2.28.3/war/geoserver-2.28.3.war
cp geoserver-2.28.3.war $CATALINA_HOME/webapps/

# 5. 启动
$CATALINA_HOME/bin/startup.sh
```

---

## 升级注意事项

### 1. 扩展兼容性

**重要**: 扩展必须与 GeoServer 版本完全匹配。

```bash
# 检查当前扩展
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json | grep plugin

# 升级后需要重新安装所有扩展
./install_extensions.sh vectortiles monitor netcdf
```

### 2. 数据目录迁移

```bash
# 备份
cp -r $GEOSERVER_HOME/data_dir $GEOSERVER_HOME/data_dir.backup

# 版本差异大时可能需要数据迁移
# 查看 release notes 中��迁移说明
```

### 3. Java 版本

| GeoServer 版本 | Java 要求 |
|--------------|----------|
| 2.26+ | Java 17+ |
| 2.23-2.25 | Java 11+ |
| 2.22 及之前 | Java 8+ |

### 4. 回滚

```bash
# 二进制回滚
rm -rf $GEOSERVER_HOME
cp -r $GEOSERVER_HOME.backup $GEOSERVER_HOME

# Docker 回滚
# 修改 docker-compose.yml 使用旧版本
docker-compose up -d
```

---

## GeoServer 3.0 新功能

GeoServer 3.0 是重大更新版本。

### 主要变化

- **Java 17+**: 最低要求 Java 17
- **Jakarta EE**: 从 Java EE 迁移到 Jakarta EE
- **模块化**: 更模块化的架构
- **OGC API**: 完整的 OGC API 支持

### 新功能

- OGC API - Tiles
- OGC API - Maps
- OGC API - Coverages
- OGC API - Processes
- OGC API - Styles
- 改进的安全模块

### 升级到 3.0

```bash
# 1. 备份数据
cp -r $GEOSERVER_HOME/data_dir $GEOSERVER_HOME/data_dir.backup

# 2. 注意不兼容变化
# - web.xml 配置可能有变化
# - 扩展不兼容旧版本
# - 数据格式可能需要迁移

# 3. 使用测试环境先测试
```

---

## 版本历史

### 2.28.x

- 2.28.3 (当前稳定)
- 2.28.2
- 2.28.1
- 2.28.0

### 2.27.x (LTS)

- 2.27.5
- 2.27.4
- 2.27.3
- 2.27.2
- 2.27.1
- 2.27.0

### 2.26.x

- 2.26.0 - 重大更新

---

## 获取版本信息

### 通过管理界面

http://localhost:8080/geoserver/about

### 通过 REST API

```bash
curl http://localhost:8080/geoserver/rest/about/version.json
curl http://localhost:8080/geoserver/rest/about/manifest.json
```

### 通过 Docker

```bash
docker inspect kartoza/geoserver --format='{{.Config.Image}}'
```

---

## 发布说明

查看完整发布说明:

- https://geoserver.org/release/2.28.3/
- https://geoserver.org/release/stable/
- https://geoserver.org/release/maintain/
- https://geoserver.org/release/dev/