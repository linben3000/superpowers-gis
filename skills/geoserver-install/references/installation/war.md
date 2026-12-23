# WAR 部署指南

将 GeoServer 部署到现有 Servlet 容器（Tomcat、Jetty 等）。

## Tomcat 部署

### 系统要求

| 组件 | 要求 |
|------|------|
| Tomcat | 9.0.x 或 10.1.x |
| Java | Java 17 或 21 |
| 内存 | 4GB+ |

### 步骤 1: 安装 Tomcat

```bash
# 下载 Tomcat 9
wget https://archive.apache.org/dist/tomcat/tomcat-9/v9.0.98/bin/apache-tomcat-9.0.98.tar.gz

# 解压
tar -xzf apache-tomcat-9.0.98.tar.gz -C /opt/

# 重命名
mv /opt/apache-tomcat-9.0.98 /opt/tomcat
```

Windows:
```powershell
# 下载 ZIP
Invoke-WebRequest -Uri "https://archive.apache.org/dist/tomcat/tomcat-9/v9.0.98/bin/apache-tomcat-9.0.98.zip" -OutFile "tomcat.zip"
Expand-Archive -Path tomcat.zip -DestinationPath C:\
Rename-Item -Path C:\apache-tomcat-9.0.98 -NewName tomcat
```

### 步骤 2: 部署 WAR

```bash
# 下载 GeoServer WAR
VERSION="2.28.3"
wget https://build.geoserver.org/geoserver/$VERSION/war/geoserver-$VERSION.war

# 部署
cp geoserver-$VERSION.war $CATALINA_HOME/webapps/

# 重命名（可选）
cp geoserver-$VERSION.war $CATALINA_HOME/webapps/geoserver.war
```

Windows:
```powershell
Copy-Item geoserver-$VERSION.war $CATALINA_HOME\webapps\
```

### 步骤 3: 配置

编辑 `$CATALINA_HOME/bin/setenv.sh`:

```bash
# Linux
export GEOSERVER_HOME=/opt/tomcat/webapps/geoserver
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
export CATALINA_OPTS="-Xms2g -Xmx4g"
```

Windows (`setenv.bat`):
```batch
set GEOSERVER_HOME=C:\tomcat\webapps\geoserver
set JAVA_HOME=C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot
set CATALINA_OPTS=-Xms2g -Xmx4g
```

### 步骤 4: 启动

```bash
# 启动 Tomcat
$CATALINA_HOME/bin/startup.sh

# 访问
# http://localhost:8080/geoserver
```

Windows:
```powershell
# 启动
& $env:CATALINA_HOME\bin\startup.bat

# 访问
# http://localhost:8080/geoserver
```

---

## 数据目录配置

### 使用默认目录

```
{Tomcat}/webapps/geoserver/data/
```

### 使用外部数据目录

编辑 `$GEOSERVER_HOME/WEB-INF/web.xml`:

```xml
<context-param>
    <param-name>GEOSERVER_DATA_DIR</param-name>
    <param-value>/data/geoserver</param-value>
</context-param>
```

或者使用系统属性:

```bash
export GEOSERVER_DATA_DIR=/data/geoserver
```

---

## 内存配置

### Tomcat 内存

编辑 `$CATALINA_HOME/bin/setenv.sh`:

```bash
export CATALINA_OPTS="-Xms2g -Xmx4g -XX:+UseG1GC"
export GEOSERVER_OPTS="-Xms2g -Xmx4g"
```

---

## 安全配置

### 生产环境建议

1. **禁用示例数据**

```bash
# 删除示例数据
rm -rf $GEOSERVER_HOME/dataDir/
```

2. **修改管理员密码**

通过 Web 界面或 REST API:

```bash
curl -u admin:geoserver -X PUT \
  -H "Content-Type: application/json" \
  -d '{"user":{"password":"new_password"}}' \
  http://localhost:8080/geoserver/rest/security/self/password
```

3. **启用 HTTPS**

使用反向代理（nginx）或配置 Tomcat SSL:

```xml
<!-- server.xml -->
<Connector port="8443" protocol="HTTP/1.1" SSLEnabled="true">
  <SSLEnabledProtocol>TLS</SSLEnabledProtocol>
  <KeystoreFile>/path/to/keystore.jks</KeystoreFile>
  <KeystorePassword>password</KeystorePassword>
</Connector>
```

---

## 故障排除

### 启动失败

1. **检查 Java 版本**
```bash
java -version  # 必须是 17 或 21
```

2. **检查日志**
```bash
# Tomcat 日志
tail -f $CATALINA_HOME/logs/catalina.out

# GeoServer 日志
tail -f $GEOSERVER_HOME/data/logs/geoserver.log
```

### 404 错误

- 检查 WAR 是否正确解压
- 等待几秒钟让 Tomcat 解压

### 内存问题

编辑 `$CATALINA_HOME/bin/setenv.sh`:

```bash
export CATALINA_OPTS="-Xms4g -Xmx8g"
```

### 端口冲突

编辑 `$CATALINA_HOME/conf/server.xml`:

```xml
<Connector port="8081" protocol="HTTP/1.1" connectionTimeout="20000" redirectPort="8443" />
```

---

## 升级

```bash
# 1. 停止 Tomcat
$CATALINA_HOME/bin/shutdown.sh

# 2. 备份
cp -r $GEOSERVER_HOME/data $GEOSERVER_HOME/data.backup

# 3. 移除旧版本
rm -rf $CATALINA_HOME/webapps/geoserver
rm -f $CATALINA_HOME/webapps/geoserver.war

# 4. 部署新版本
cp geoserver-NEW_VERSION.war $CATALINA_HOME/webapps/

# 5. 启动
$CATALINA_HOME/bin/startup.sh
```

---

## Docker 中的 Tomcat

```bash
# 使用 Tomcat 镜像
FROM tomcat:9.0-jdk17

# 下载 GeoServer
RUN wget https://build.geoserver.org/geoserver/2.28.3/war/geoserver-2.28.3.war \
  -O /usr/local/tomcat/webapps/geoserver.war

# 暴露端口
EXPOSE 8080

# 启动
CMD ["catalina.sh", "run"]
```

---

## 常用容器对比

| 容器 | 优点 | 缺点 |
|------|------|------|
| Jetty (内嵌) | 简单、快速 | 扩展性有限 |
| Tomcat | 广泛使用、文档丰富 | 需要额外安装 |
| WildFly | Jakarta EE 支持 | 较重 |
| Liberty | IBM 支持 | 特定供应商 |