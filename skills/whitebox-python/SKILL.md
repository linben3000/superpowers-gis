---
name: whitebox-python
description: |
  whitebox-python 是 WhiteboxTools 的 Python 前端接口，用于地理空间分析（包括 DEM 处理、流域分析、地形湿周、水文学工具等）。使用此 skill 当用户提到 whitebox、wbt、WhiteboxTools、GIS、地理空间、 raster、 DEM、流域、流域分析、流域提取、流向分析、汇水区、湿周、地形分析、激光雷达点云、LiDAR、栅格处理等问题时。也用于帮助安装配置 whitebox-python 及其依赖 WhiteboxTools 可执行文件，排查下载、安装、运行问题。
---

# whitebox-python Skill

本 skill 用于帮助用户使用 whitebox-python 库进行地理空间分析，以及解决安装配置问题。

## 核心功能

### 1. 地理空间分析

whitebox-python 提供 400+ 地理空间分析工具，主要类别包括：

- **DEM 工具**: 坡度、坡向、曲率、山体阴影、viewshed 等
- **水文工具**: 流向分析、汇水区提取、流域划分、河网分级、水文学工具等
- **激光雷达工具**: 点云分类、归一化、DEM 生成等
- **栅格工具**: 重分类、滤波、运算等
- **矢量工具**: 缓冲区、融合、裁剪等

### 2. 常用工作流

#### 初始化 WhiteboxTools

```python
from whitebox import WhiteboxTools
wbt = WhiteboxTools()
```

#### 首次下载 WhiteboxTools 可执行文件

```python
from whitebox import download_wbt
download_wbt()  # 自动下载适配平台的二进制文件
```

#### DEM 分析示例

```python
from whitebox import WhiteboxTools

wbt = WhiteboxTools()
# 设置工作目录
wbt.work_dir = "/path/to/data"

# 计算坡度
wbt.slope("DEM.tif", "slope.tif")

# 计算山体阴影
wbt.hillshade("DEM.tif", "hillshade.tif", azimuth=315, altitude=45)

# 流向分析
wbt.flow_direction("DEM.tif", "flow_dir.tif")

# 汇水区提取
wbt.flow_accumulation("flow_dir.tif", "accum.tif")
wbt.watershed("flow_dir.tif", "pour_points.tif", "watersheds.tif")
```

#### 流域分析示例

```python
# 完整流域分析流程
from whitebox import WhiteboxTools

wbt = WhiteboxTools()
wbt.work_dir = "/path/to/data"

# 1. 计算流向
wbt.flow_direction("DEM.tif", "flow_dir.tif")

# 2. 计算汇水区
wbt.flow_accumulation("flow_dir.tif", "accum.tif")

# 3. 提取河网
wbt.extract_streams("accum.tif", "streams.tif", threshold=100)

# 4. 流域分割
wbt.watershed("flow_dir.tif", "pour_points.tif", "watersheds.tif")

# 5. 计算流域几何属性
wbt.drainage_boundary("watersheds.tif", "boundary.tif")
```

## 安装与配置

### 手动安装

```bash
pip install whitebox
```

### Conda 安装

```bash
conda install -c conda-forge whitebox
```

### 首次使用

首次使用时需要下载 WhiteboxTools 二进制文件：

```python
from whitebox import download_wbt
download_wbt()
```

下载会自动检测操作系统并下载对应版本。

### 环境变量

- `WBT_PATH`: 指定 WhiteboxTools 可执行文件路径
- `WBT_LINUX`: 设置为 `MUSL` 在 Linux 上使用 musl 版本

### 常见问题排查

#### 下载失败

如果自动下载失败，可以手动下载：
- Windows: https://www.whiteboxgeo.com/WBT_Windows/WhiteboxTools_win_amd64.zip
- Mac: https://www.whiteboxgeo.com/WBT_Darwin/WhiteboxTools_darwin_amd64.zip
- Linux: https://www.whiteboxgeo.com/WBT_Linux/WhiteboxTools_linux_amd64.zip

解压后将 `WhiteboxTools` 可执行文件路径添加到 `WBT_PATH` 环境变量。

#### 运行错误

常见错误：
- **"WhiteboxTools executable not found"**: 使用 `download_wbt()` 下载或设置 `WBT_PATH`
- **权限错误**: 给可执行文件添加执行权限 `chmod +x WhiteboxTools`
- **路径错误**: Windows 上使用正斜杠或raw字符串

## 工具使用模式

### 基本模式

```python
wbt.tool_name(input_file, output_file, param1=value1, param2=value2)
```

### 常用参数

通过查看工具帮助：

```python
help(wbt.tool_name)  # 或
wbt.tool_name(help_mode=True)
```

### 批处理

```python
import os
from whitebox import WhiteboxTools

wbt = WhiteboxTools()
input_dir = "dem_files/"
output_dir = "output/"

for f in os.listdir(input_dir):
    if f.endswith(".tif"):
        wbt.slope(os.path.join(input_dir, f), os.path.join(output_dir, f))
```

## CLI 使用

安装后可以使用命令行工具：

```bash
whitebox -h  # 查看帮助
whitebox -run Tools.Tools[slope] input.tif output.tif
```

## 资源

- 文档: https://whitebox.readthedocs.io
- 官网: https://www.whiteboxgeo.com
- GitHub: https://github.com/opengeos/whitebox-python
- 用户手册: https://www.whiteboxgeo.com/manual/wbt_book/intro.html