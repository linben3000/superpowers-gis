# 转换工具对比

本文档对比主流 3D Tiles 转换工具。

## 工具概览

| 工具 | 语言 | 输入 | 输出 | 特点 |
|------|------|------|------|------|
| **py3dtilers** | Python | GLB, LAS, GeoJSON | B3DM, Pnts | 功能全面 |
| **gluon** | Node.js | GLB | B3DM | 命令行友好 |
| **Cesium ion** | 云服务 | 多种 | B3DM | 无需本地转换 |
| **osgb2tiles3** | C++ | OSGB | B3DM | 倾斜摄影 |
| **gltf-pipeline** | Node.js | GLB | Draco压缩 | 压缩优化 |

## py3dtilers (推荐)

### 安装

```bash
pip install py3dtilers
```

### 基本用法

```bash
# GLB 转换
py3dtilers model.glb -o tileset/

# LAS 点云
py3dtilers points.las -o tileset/

# GeoJSON
py3dtilers buildings.geojson -o tileset/
```

### 高级选项

```bash
# 指定 LOD 级别
py3dtilers model.glb -o tileset/ --lod 3

# 颜色属性
py3dtilers buildings.geojson -o tileset/ --color-by-attribute height

# 坐标系转换
py3dtilers model.glb -o tileset/ --crs-transformation EPSG:4490

# 输出精度
py3dtilers model.glb -o tileset/ --decimation 0.01
```

### 编程使用

```python
from py3dtilers import GltfTiler

# 转换 GLB
tiler = GltfTiler()
tileset = tiler.tile('/path/to/model.glb')
tileset.write('/path/to/output/')
```

## gluon

### 安装

```bash
npm install -g @cesium/gluon
```

### 基本用法

```bash
# 基本转换
gluon convert input.glb -o output/

# 指定坐标系
gluon convert input.glb -o output/ --crs EPSG:4326

# 验证输出
gluon validate tileset.json
```

## Cesium ion

### 使用流程

1. **注册账号**: https://ion.cesium.com/
2. **上传数据**
3. **选择转换选项**
4. **获取 tileset URL**

### API 调用

```bash
# 获取 token
curl -X POST https://api.cesium.com/v1/oauth2/token \
  -d "grant_type=password&username=user&password=pass"
```

## gltf-pipeline (压缩)

### 安装

```bash
npm install -g gltf-pipeline
```

### Draco 压缩

```bash
# 压缩
gltf-pipeline -i model.glb -o modelDraco.glb --draco.compressionLevel 4

# 解压预览
gltf-pipeline -i modelDraco.glb -o model.glb --draco.decoder
```

### KTX2 纹理

```bash
# 转换为 KTX2
gltf-pipeline -i model.glb -o modelKTX2.glb --ktx2Texture
```

## osgb2tiles3 (倾斜摄影)

### 安装

下载预编译版本或源码编译：

```bash
git clone https://github.com/CesiumGS/3d-tiles-tools.git
cd 3d-tiles-tools
npm install
```

### 用法

```bash
osgb2tiles3 -i /path/to/osgb -o /path/to/tileset
```

## 工具选择建议

| 场景 | 推荐工具 |
|------|----------|
| 通用模型转换 | py3dtilers |
| 快速测试 | gluon |
| 云端处理 | Cesium ion |
| 倾斜摄影 | osgb2tiles3 |
| 压缩优化 | gltf-pipeline |

## 批量转换脚本

```bash
#!/bin/bash
# batch_convert.sh

for file in models/*.glb; do
    output="${file%.glb}"
    echo "Converting: $file"
    py3dtilers "$file" -o "tilesets/$output"
done
```

## 常见问题

### Q: 转换后模型颜色丢失

**A**: 检查源文件材质，使用 `gltf-pipeline` 重新处理纹理

### Q: 坐标系偏移

**A**: 使用 `--crs-transformation` 参数指定正确的源坐标系

### Q: 瓦片数量过多

**A**: 使用 `--decimation` 或 `--lod` 参数控制细节层次