# Linux 二进制安装指南

Linux 系统上安装 GeoServer 的详细步骤。

## 系统要求

| 组件 | 最低要求 | 推荐配置 |
|------|----------|----------|
| 操作系统 | Ubuntu 20.04+ / RHEL 8+ | Ubuntu 22.04+ |
| Java | Java 17 或 21 | Java 21 |
| 内存 | 4GB | 8GB+ |
| 磁盘 | 10GB | 20GB+ |

## 安装前检查

### 1. 检查 Java 版本

```bash
java -version
```

输出应类似:
```
openjdk version "17.0.x"
OpenJDK Runtime Environment (build 17.0.x+)
OpenJDK 64-Bit Server VM (build 17.0.x+, mixed mode)
```

### 2. 安装 Java

如果未安装，使用以下方法:

#### Ubuntu/Debian

```bash
# 更新包列表
sudo apt-get update

# 安装 OpenJDK 17
sudo apt-get install -y openjdk-17-jdk

# 或者安装 OpenJDK 21
sudo apt-get install -y openjdk-21-jdk
```

#### RHEL/CentOS/Fedora

```bash
# 安装 Java 17
sudo dnf install -y java-17-openjdk java-17-openjdk-devel
```

#### 检查安装

```bash
# 验证 Java
java -version

# 查看JAVA_HOME
update-alternatives --config java
```

---

## 方式 1: 使用安装脚本（推荐）

### 运行 install.sh

```bash
# 克隆或下载安装包
cd /path/to/geoserver-install/scripts

# 给脚本执行权限
chmod +x install.sh

# 运行安装脚本（需要 sudo）
sudo ./install.sh
```

### 脚本功能

交互式引导以下步骤:

1. **检查 Java** - 验证 Java 17/21 已安装并配置
2. **选择版本** - 输入版本号 (如 2.28.3)
3. **选择安装路径** - 默认 /usr/share/geoserver
4. **配置端口** - 默认 8080
5. **配置内存** - 默认 2G 初始, 4G 最大
6. **选择扩展** - 可选 vectortiles, monitor 等
7. **创建系统服务** - 可选 systemd 服务
8. **启动 GeoServer**

---

## 方式 2: 手动安装

### 步骤 1: 创建安装目录

```bash
# 创建安装目录
sudo mkdir -p /usr/share/geoserver
sudo mkdir -p /var/log/geoserver

# 创建用户（可选）
sudo useradd -r -d /usr/share/geoserver geoserver
```

### 步骤 2: 下载 GeoServer

```bash
# 进入临时目录
cd /tmp

# 定义版本
VERSION="2.28.3"

# 下载 GeoServer（二进制）
wget https://build.geoserver.org/geoserver/$VERSION/bin/release/geoserver-$VERSION-bin.zip
```

### 步骤 3: 解压

```bash
# 解压到安装目录
sudo unzip -o geoserver-$VERSION-bin.zip -d /usr/share/

# 设置权限
sudo chown -R $(whoami):$(whoami) /usr/share/geoserver
```

### 步骤 4: 配置环境变量

添加到 `~/.bashrc` 或 `/etc/profile`:

```bash
# GeoServer 环境变量
export GEOSERVER_HOME=/usr/share/geoserver
export GEOSERVER_PORT=8080
export GEOSERVER_DATA_DIR=$GEOSERVER_HOME/data_dir
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk

# 添加到 PATH（可选）
export PATH=$PATH:$GEOSERVER_HOME/bin
```

使配置生效:

```bash
# 加载配置
source ~/.bashrc
# 或
source /etc/profile
```

### 步骤 5: 配置内存

创建 `/usr/share/geoserver/bin/setenv.sh`:

```bash
#!/bin/bash
export GEOSERVER_INITIAL_MEMORY=2048M
export GEOSERVER_MAXIMUM_MEMORY=4096M
```

添加执行权限:

```bash
chmod +x /usr/share/geoserver/bin/setenv.sh
```

### 步骤 6: 防火墙配置

```bash
# Ubuntu (UFW)
sudo ufw allow 8080/tcp

# RHEL/CentOS (firewalld)
sudo firewall-cmd --permanent --add-port=8080/tcp
sudo firewall-cmd --reload
```

### 步骤 7: 启动

```bash
# 进入 GeoServer 目录
cd $GEOSERVER_HOME

# 启动
./bin/startup.sh

# 检查日志
tail -f $GEOSERVER_HOME/bin/startup.log
```

---

## 方式 3: Systemd 服务

### 创建服务文件

创建 `/etc/systemd/system/geoserver.service`:

```ini
[Unit]
Description=GeoServer
After=network.target

[Service]
Type=simple
User=geoserver
Group=geoserver
ExecStart=/usr/share/geoserver/bin/startup.sh
ExecStop=/usr/share/geoserver/bin/shutdown.sh
WorkingDirectory=/usr/share/geoserver
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### 启用服务

```bash
# 重载 systemd
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start geoserver

# 设置开机自启
sudo systemctl enable geoserver

# 查看状态
sudo systemctl status geoserver

# 查看日志
sudo journalctl -u geoserver -f
```

---

## 端口配置

### 修改端口

编辑 `bin/setenv.sh`:

```bash
export GEOSERVER_PORT=8081
```

### 检查端口

```bash
# 查看端口使用
sudo netstat -tlnp | grep 8080
sudo lsof -i :8080
```

---

## 扩展安装

### 使用脚本

```bash
# 安装扩展
sudo ./install_extensions.sh vectortiles monitor netcdf
```

### 手动安装

```bash
VERSION="2.28.3"
EXTENSION="vectortiles"

# 下载
wget https://build.geoserver.org/geoserver/$VERSION/release/geoserver-$VERSION-$EXTENSION-plugin.zip

# 解压到 WEB-INF/lib
sudo unzip -o geoserver-$VERSION-$EXTENSION-plugin.zip \
  -d $GEOSERVER_HOME/webapps/geoserver/WEB-INF/lib/

# 重启
cd $GEOSERVER_HOME/bin
./shutdown.sh
./startup.sh
```

---

## 故障排除

### Java 未找到

```bash
# 检查 JAVA_HOME
echo $JAVA_HOME

# 设置 JAVA_HOME
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
```

### 端口被占用

```bash
# 找到进程
sudo netstat -tlnp | grep 8080
# 或
sudo lsof -i :8080

# 杀掉进程
sudo kill -9 <PID>
```

### 权限问题

```bash
# 修复权限
sudo chown -R $(whoami):$(whoami) /usr/share/geoserver

# 或者创建专用用户
sudo useradd -r -d /usr/share/geoserver geoserver
sudo chown -R geoserver:geoserver /usr/share/geoserver
```

### 内存问题

编辑 `bin/setenv.sh`:

```bash
export GEOSERVER_INITIAL_MEMORY=4096M
export GEOSERVER_MAXIMUM_MEMORY=8192M
```

### 日志位置

```bash
# 查看日志
tail -f /usr/share/geoserver/bin/startup.log
ls -la /usr/share/geoserver/logs/
```

---

## 升级

```bash
VERSION="2.28.x"

# 1. 停止 GeoServer
cd $GEOSERVER_HOME
./bin/shutdown.sh

# 2. 备份数据目录
cp -r $GEOSERVER_HOME/data_dir $GEOSERVER_HOME/data_dir.backup

# 3. 下载新版本
cd /tmp
wget https://build.geoserver.org/geoserver/$VERSION/bin/release/geoserver-$VERSION-bin.zip

# 4. 解压覆盖
sudo unzip -o geoserver-$VERSION-bin.zip -d /usr/share/

# 5. 重新安装扩展（匹配新版本）
./install_extensions.sh vectortiles

# 6. 启动
./bin/startup.sh
```

---

## 卸载

```bash
# 停止 GeoServer
cd $GEOSERVER_HOME
./bin/shutdown.sh

# 停止服务（如果使用 systemd）
sudo systemctl stop geoserver
sudo systemctl disable geoserver
sudo rm /etc/systemd/system/geoserver.service

# 删除目录
sudo rm -rf /usr/share/geoserver

# 清理环境变量
# 编辑 ~/.bashrc 或 /etc/profile 移除相关行
```

---

## 常用命令

```bash
# 启动
$GEOSERVER_HOME/bin/startup.sh

# 停止
$GEOSERVER_HOME/bin/shutdown.sh

# 重启
$GEOSERVER_HOME/bin/shutdown.sh && $GEOSERVER_HOME/bin/startup.sh

# 检查状态
curl http://localhost:8080/geoserver/
```