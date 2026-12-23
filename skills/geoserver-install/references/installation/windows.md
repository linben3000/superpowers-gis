# Windows 安装指南

Windows 系统上安装 GeoServer 的详细步骤。

## 系统要求

| 组件 | 最低要求 | 推荐配置 |
|------|----------|----------|
| 操作系统 | Windows 10/11 | Windows 10/11 |
| Java | Java 17 或 21 | Java 21 |
| 内存 | 4GB | 8GB+ |
| 磁盘 | 10GB | 20GB+ |

## 安装前检查

### 1. 检查 Java 版本

PowerShell:
```powershell
java -version
```

如果未安装，需要先安装 Java。

### 2. 下载 Java

推荐使用 Eclipse Temurin（Adoptium）:

1. 访问 https://adoptium.net/temurin/releases/
2. 选择版本: **17** 或 **21**
3. 选择 JDK: **JRE** 或 **JDK**
4. 操作系统: **Windows**
5. 架构: **x64**

### 3. 安装 Java

```powershell
# 使用 MSI 安装程序
# 或者解压并配置环境变量

# 配置 JAVA_HOME
[System.Environment]::SetEnvironmentVariable("JAVA_HOME", "C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot", "Machine")

# 添加到 PATH
$path = [System.Environment]::GetEnvironmentVariable("PATH", "Machine")
[System.Environment]::SetEnvironmentVariable("PATH", "$path;C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot\bin", "Machine")
```

---

## 方式 1: 使用安装脚本（推荐）

### 运行 install.ps1

```powershell
# 以管理员身份运行 PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 进入脚本目录
cd C:\path\to\geoserver-install\scripts

# 运行安装脚本
.\install.ps1
```

### 脚本功能

安装脚本会交互式引导以下步骤:

1. **检查 Java** - 验证 Java 17/21
2. **选择版本** - Stable / Nightly
3. **选择安装路径** - 默认 C:\geoserver
4. **配置端口** - 默认 8080
5. **配置内存** - 默认 2G 初始, 4G 最大
6. **选择扩展** - 可选安装扩展
7. **安装服务** - 可选安装为 Windows 服务

---

## 方式 2: 手动安装

### 步骤 1: 下载 GeoServer

```powershell
# 创建安装目录
New-Item -ItemType Directory -Force -Path C:\geoserver

# 下载 GeoServer (PowerShell)
$version = "2.28.3"
$url = "https://build.geoserver.org/geoserver/$version/bin/release/geoserver-$version-bin.zip"
Invoke-WebRequest -Uri $url -OutFile "geoserver-$version-bin.zip"
```

### 步骤 2: 解压

```powershell
# 解压到安装目录
Expand-Archive -Path "geoserver-$version-bin.zip" -DestinationPath "C:\geoserver" -Force

# 删除压缩包
Remove-Item "geoserver-$version-bin.zip"
```

### 步骤 3: 配置环境变量

```powershell
# GEOSERVER_HOME
[System.Environment]::SetEnvironmentVariable("GEOSERVER_HOME", "C:\geoserver", "Machine")

# JAVA_HOME
[System.Environment]::SetEnvironmentVariable("JAVA_HOME", "C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot", "Machine")

# 添加到 PATH
$path = [System.Environment]::GetEnvironmentVariable("PATH", "Machine")
[System.Environment]::SetEnvironmentVariable("PATH", "$path;C:\geoserver\bin", "Machine")
```

### 步骤 4: 配置内存

编辑 `C:\geoserver\bin\setenv.bat`:

```batch
set GEOSERVER_INITIAL_MEMORY=2048M
set GEOSERVER_MAXIMUM_MEMORY=4096M
```

### 步骤 5: 启动

```powershell
# 启动 GeoServer
C:\geoserver\bin\startup.bat

# 或者使用服务
Start-Process -FilePath "C:\geoserver\bin\startup.bat"
```

---

## 方式 3: Windows 服务安装

### 安装为服务

```powershell
# 使用 NSSM (Non-Sucking Service Manager)
# 或者使用安装脚本中的服务安装功能
.\install.ps1 -InstallAsService
```

### 服务管理

```powershell
# 启动服务
Start-Service -Name "GeoServer"

# 停止服务
Stop-Service -Name "GeoServer"

# 查看状态
Get-Service -Name "GeoServer"

# 设置为自动启动
Set-Service -Name "GeoServer" -StartupType Automatic
```

---

## 端口配置

### 修改端口

编辑 `C:\geoserver\bin\setenv.bat`:

```batch
set GEOSERVER_PORT=8081
```

### 检查端口占用

```powershell
# 查看 8080 端口占用
netstat -ano | findstr :8080

# 终止进程
taskkill /PID <PID> /F
```

---

## 防火墙配置

```powershell
# 添加防火墙规则
New-NetFirewallRule -DisplayName "GeoServer" -Direction Inbound -LocalPort 8080 -Protocol TCP -Action Allow
```

---

## 扩展安装

### 使用脚本

```powershell
# 安装扩展
.\install_extensions.ps1 -Extensions @("vectortiles", "monitor")
```

### 手动安装

```powershell
$version = "2.28.3"
$extension = "vectortiles"

# 下载扩展
$url = "https://build.geoserver.org/geoserver/$version/release/geoserver-$version-$extension-plugin.zip"
Invoke-WebRequest -Uri $url -OutFile "geoserver-$version-$extension-plugin.zip"

# 解压到 WEB-INF\lib
Expand-Archive -Path "geoserver-$version-$extension-plugin.zip" -DestinationPath "C:\geoserver\webapps\geoserver\WEB-INF\lib" -Force

# 删除压缩包
Remove-Item "geoserver-$version-$extension-plugin.zip"

# 重启
Restart-Service -Name "GeoServer"
```

---

## 故障排除

### Java 未找到

```powershell
# 检查 JAVA_HOME
$env:JAVA_HOME

# 设置 JAVA_HOME
$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-17.0.11.9-hotspot"
```

### 端口被占用

```powershell
# 找到占用进程
netstat -ano | findstr :8080

# 更改端口
# 编辑 bin\setenv.bat
set GEOSERVER_PORT=8081
```

### 权限不足

```powershell
# 以管理员身份运行 PowerShell
Start-Process powershell -Verb RunAs
```

### 内存错误

编辑 `bin\setenv.bat`:

```batch
set GEOSERVER_INITIAL_MEMORY=4096M
set GEOSERVER_MAXIMUM_MEMORY=8192M
```

### 日志位置

```
C:\geoserver\bin\startup.log
C:\geoserver\logs\geoserver.log
```

---

## 卸载

```powershell
# 停止服务（如果已安装服务）
Stop-Service -Name "GeoServer" -ErrorAction SilentlyContinue
sc.exe delete "GeoServer" -ErrorAction SilentlyContinue

# 删除目录
Remove-Item -Path C:\geoserver -Recurse -Force

# 清理环境变量
[System.Environment]::SetEnvironmentVariable("GEOSERVER_HOME", $null, "Machine")
$path = [System.Environment]::GetEnvironmentVariable("PATH", "Machine")
$newPath = $path -replace ";C:\geoserver\bin", ""
[System.Environment]::SetEnvironmentVariable("PATH", $newPath, "Machine")
```

---

## 常用命令快捷方式

```powershell
# 启动
C:\geoserver\bin\startup.bat

# 停止
C:\geoserver\bin\shutdown.bat

# 重启
C:\geoserver\bin\shutdown.bat
C:\geoserver\bin\startup.bat
```