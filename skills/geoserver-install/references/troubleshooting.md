# GeoServer 故障排除指南

常见问题及其解决方案。

## 启动问题

### GeoServer 无法启动

#### 检查项

```bash
# 1. 检查 Java 版本
java -version
# 必须 Java 17 或 21

# 2. 检查端口占用
netstat -tlnp | grep 8080
lsof -i :8080

# 3. 检查日志
tail -f $GEOSERVER_HOME/bin/startup.log

# 4. 检查端口
# Windows
netstat -ano | findstr :8080
```

#### 解决方案

**端口被占用**:
```bash
# 查找并终止占用进程
kill -9 <PID>

# 或更改 GeoServer 端口
# 编辑 bin/setenv.sh
export GEOSERVER_PORT=8081
```

**Java 版本不对**:
```bash
# Ubuntu
sudo apt-get install openjdk-17-jdk

# 设置 JAVA_HOME
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
```

**权限问题**:
```bash
sudo chown -R $(whoami):$(whoami) $GEOSERVER_HOME
```

---

### 页面空白或加载缓慢

#### 可能原因

- 内存不足
- 数据库连接问题
- 数据目录权限问题

#### 解决方案

```bash
# 增加内存
# 编辑 bin/setenv.sh
export GEOSERVER_INITIAL_MEMORY=4096M
export GEOSERVER_MAXIMUM_MEMORY=8192M

# 检查数据目录权限
ls -la $GEOSERVER_HOME/data_dir
sudo chown -R $(whoami):$(whoami) $GEOSERVER_HOME/data_dir
```

---

### OutOfMemoryError

```bash
# 增加 JVM 内存
# bin/setenv.sh
export GEOSERVER_INITIAL_MEMORY=4096M
export GEOSERVER_MAXIMUM_MEMORY=8192M
```

Docker:
```bash
docker run -d -p 8080:8080 \
  -e INITIAL_MEMORY=4G \
  -e MAXIMUM_MEMORY=8G \
  kartoza/geoserver
```

---

## 扩展问题

### 扩展安装后功能不可用

1. **重启 GeoServer**:
```bash
cd $GEOSERVER_HOME/bin
./shutdown.sh
./startup.sh
```

2. **检查版本匹配**:
```bash
# 查看 GeoServer 版本
curl http://localhost:8080/geoserver/rest/about/version.json

# 下载匹配的扩展
VERSION="2.28.3"
wget https://build.geoserver.org/geoserver/$VERSION/release/geoserver-$VERSION-$EXTENSION-plugin.zip
```

3. **验证安装**:
```bash
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json
```

---

### 扩展冲突

```bash
# 检查冲突的 jar
ls -la $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/*$EXTENSION*.jar

# 删除旧版本
rm $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/geoserver-*-$EXTENSION*.jar

# 重新安装正确的版本
```

---

## 网络问题

### 无法连接到 GeoServer

```bash
# 检查服务状态
curl http://localhost:8080/geoserver/

# 检查防火墙
sudo ufw status
sudo iptables -L

# 开放端口
sudo ufw allow 8080/tcp
```

Docker:
```bash
# 检查端口映射
docker port geoserver

# 检查容器状态
docker ps | grep geoserver
docker logs geoserver
```

---

### 外部无法访问

```bash
# 检查绑定地址
# bin/setenv.sh
export GEOSERVER_HOST=0.0.0.0
```

Docker:
```bash
docker run -d -p 8080:8080 \
  -e ALLOW_IP_RANGE=0.0.0.0/0 \
  kartoza/geoserver
```

---

## 数据问题

### 数据发布失败

```bash
# 1. 检查文件权限
ls -la /path/to/data.*
chmod 644 /path/to/data.*

# 2. 检查数据格式
file data.shp
file data.tif

# 3. 检查编码
file -bi data.shp
```

### 图层显示错误

1. **SRS 不匹配**: 重新设置坐标系统
2. **范围错误**: 检查 bounding box
3. **样式问题**: 检查 SLD 样式

---

## 性能问题

### GeoServer 运行缓慢

```bash
# 1. 增加内存
# 2. 启用 GWC 缓存
# 3. 优化数据
# 4. 使用空间索引
```

### 内存使用过高

```bash
# 监控
jstat -gc <PID>

# 减少内存
export GEOSERVER_INITIAL_MEMORY=1024M
export GEOSERVER_MAXIMUM_MEMORY=2048M
```

---

## Docker 问题

### 容器无法启动

```bash
# 查看日志
docker logs geoserver

# 检查端口
netstat -tlnp | grep 8080

# 重启
docker-compose restart geoserver
```

### 数据丢失

```bash
# 使用命名卷持久化数据
docker run -d -p 8080:8080 \
  -v geoserver_data:/geoserver_data \
  -e GEOSERVER_ADMIN_USER=admin \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver
```

---

## 安全问题

### 忘记管理员密码

```bash
# Docker: 重置为默认密码
docker stop geoserver
docker rm geoserver
docker run -d -p 8080:8080 \
  -e GEOSERVER_ADMIN_PASSWORD=geoserver \
  kartoza/geoserver

# 本地: 编辑 security/user/users.xml
# $GEOSERVER_HOME/data_dir/security/user/users.xml
```

---

## 诊断命令

### 系统信息

```bash
# Java 版本
java -version

# 系统内存
free -h

# 磁盘空间
df -h

# CPU 信息
cat /proc/cpuinfo
```

### GeoServer 信息

```bash
# 版本
curl http://localhost:8080/geoserver/rest/about/version.json

# 状态
curl http://localhost:8080/geoserver/rest/about/status.json

# 工作区
curl http://admin:geoserver@localhost:8080/geoserver/rest/workspaces.json

# 扩展列表
curl http://admin:geoserver@localhost:8080/geoserver/rest/about/manifest.json
```

### 日志

```bash
# GeoServer 日志
tail -n 100 $GEOSERVER_HOME/logs/geoserver.log

# Tomcat/Jetty 日志
tail -n 100 $GEOSERVER_HOME/bin/startup.log

# Docker 日志
docker logs geoserver --tail 100 -f
```

---

## 获取帮助

### 官方资源

- 文档: https://docs.geoserver.org/
- 下载: https://geoserver.org/download/
- 社区: https://geoserver.org/comm/

### 社区支持

- 邮件列表: geoserver-users@lists.sourceforge.net
- IRC: #geoserver on Libera.Chat
- 问题跟踪: https://github.com/geoserver/geoserver/issues

### 调试模式

```bash
# 启用调试日志
# 编辑 logging.xml
# $GEOSERVER_HOME/data_dir/logging.xml
```