---
name: 3d-tiles-tools
description: |
  3D Tiles 工具的使用指南。当用户提到 3D Tiles、3d-tiles-tools、tileset 优化、3D 数据转换、压缩 tileset 等关键词时触发此技能。
  提供 3D Tiles Tools 的安装、命令行使用、管道(pipeline)操作等完整指南。
---

# 3D Tiles Tools 使用指南

3D Tiles Tools 是 CesiumGS 开发的开源工具，用于转换、优化、处理和分析 3D Tiles 数据。

## 什么是 3D Tiles Tools

3D Tiles Tools 是一个 TypeScript 工具集，支持：
- Tileset 格式转换和打包
- GZIP 压缩/解压
- 多个 tileset 合并
- 版本升级
- tile content 格式转换
- glTF 优化
- Pipeline 批量处理

**GitHub**: https://github.com/CesiumGS/3d-tiles-tools

## 安装

### NPM 安装（推荐）

```bash
npm install 3d-tiles-tools
```

### 开发环境

```bash
git clone https://github.com/CesiumGS/3d-tiles-tools
cd 3d-tiles-tools
npm install
```

## 命令行通用选项

| 选项 | 说明 | 必需 |
|------|------|------|
| `-i`, `--input` | 输入文件或目录 | 是 |
| `-o`, `--output` | 输出文件或目录 | 是 |
| `-f`, `--force` | 覆盖已存在的输出 | 否 |
| `--logLevel` | 日志级别 (trace/debug/info/warn/error/fatal/silent) | 否 |
| `--logJson` | JSON 格式输出日志 | 否 |

## Tileset 操作命令

### gzip - 压缩

```bash
npx 3d-tiles-tools gzip -i ./input/tileset/ -o ./output/tileset-gzipped/
```

选项：
- `-t`, `--tilesOnly`: 仅压缩 tile 数据

### ungzip - 解压

```bash
npx 3d-tiles-tools ungzip -i ./input/tileset-gzipped/ -o ./output/tileset/
```

### combine - 合并外部 tileset

将所有外部引用的 tileset 内联到单个 tileset 中：

```bash
npx 3d-tiles-tools combine -i ./specs/data/combineTilesets/input -o ./output/combined/
```

### merge - 合并多个 tileset

创建引用输入 tileset 为外部 tileset 的新 tileset：

```bash
npx 3d-tiles-tools merge -i ./tilesetA -i ./tilesetB -o ./output/merged/
```

### mergeJson - 合并 JSON

仅创建合并的 tileset JSON，不复制数据文件：

```bash
npx 3d-tiles-tools mergeJson -i ./tilesetA/tileset.json -i ./tilesetB/tileset.json -o ./merged.json
```

### mergeJson3tz - 合并 3TZ

合并 .3tz 文件为单个 tileset JSON：

```bash
npx 3d-tiles-tools mergeJson3tz -i ./tilesetA.3tz -i ./tilesetB.3tz -o ./tileset.json
```

### upgrade - 升级版本

升级 tileset 到指定版本：

```bash
npx 3d-tiles-tools upgrade -i ./input/tileset.json -o ./output/upgraded/
```

选项：
- `--targetVersion`: 目标版本 (1.0 或 1.1，默认 1.0)
- `--options`: 传递给 gltf-pipeline 的选项

升级内容包括：
- asset version 设置
- `url` 转换为 `uri`
- `refine` 值转大写
- glTF 1.0 升级到 2.0

### convert - 格式转换

Tileset 与包格式之间的转换：

```bash
npx 3d-tiles-tools convert -i ./input/tileset.json -o ./output/tileset.3tz
```

支持的格式：
- 目录（包含 tileset.json）
- .3tz 文件
- .3dtiles 文件
- .zip 文件

选项：
- `--inputTilesetJsonFileName`: 指定顶层 JSON 文件名

### analyze - 分析

分析 tile 内容并输出详细信息：

```bash
npx 3d-tiles-tools analyze -i ./input.b3dm -o ./output/
```

输出内容包括：feature table, batch table, layout, GLB, JSON 等。

### createTilesetJson - 创建 tileset JSON

从文件或目录创建 tileset JSON：

```bash
npx 3d-tiles-tools createTilesetJson -i ./input/ -o ./tileset.json
```

选项：
- `--cartographicPositionDegrees`: 位置 [经度, 纬度, 高度]
- `--rotationDegrees`: 旋转 [heading, pitch, roll]

## Tile Content 操作命令

### glbToB3dm

```bash
npx 3d-tiles-tools glbToB3dm -i ./model.glb -o ./model.b3dm
```

### glbToI3dm

```bash
npx 3d-tiles-tools glbToI3dm -i ./model.glb -o ./model.i3dm
```

### b3dmToGlb

```bash
npx 3d-tiles-tools b3dmToGlb -i ./model.b3dm -o ./model.glb
```

### i3dmToGlb

```bash
npx 3d-tiles-tools i3dmToGlb -i ./model.i3dm -o ./model.glb
```

### cmptToGlb

```bash
npx 3d-tiles-tools cmptToGlb -i ./composite.cmpt -o ./output.glb
```

### splitCmpt - 拆分复合 tile

```bash
npx 3d-tiles-tools splitCmpt -i ./composite.cmpt -o ./inner --recursive
```

### convertB3dmToGlb

转换为带 metadata 扩展的 glTF：

```bash
npx 3d-tiles-tools convertB3dmToGlb -i ./model.b3dm -o ./model.glb
```

### convertPntsToGlb

点云转换为 glTF：

```bash
npx 3d-tiles-tools convertPntsToGlb -i ./points.pnts -o ./points.glb
```

### convertI3dmToGlb

实例化模型转换为 glTF：

```bash
npx 3d-tiles-tools convertI3dmToGlb -i ./model.i3dm -o ./model.glb
```

### optimizeB3dm - 优化

使用 gltf-pipeline 优化 B3DM：

```bash
npx 3d-tiles-tools optimizeB3dm -i ./model.b3dm -o ./optimized.b3dm
```

Draco 压缩示例：

```bash
npx 3d-tiles-tools optimizeB3dm -i ./model.b3dm -o ./optimized.b3dm --options --draco.compressMeshes --draco.compressionLevel=9
```

### optimizeI3dm - 优化

```bash
npx 3d-tiles-tools optimizeI3dm -i ./model.i3dm -o ./optimized.i3dm
```

### updateAlignment - 校准

确保 batch/feature table 对齐：

```bash
npx 3d-tiles-tools updateAlignment -i ./model.b3dm -o ./aligned.b3dm
```

## Pipeline 管道

Pipeline 支持执行一系列操作，配置在 JSON 文件中定义：

### 基本结构

```json
{
  "input": "./input/tileset/",
  "output": "./output/",
  "tilesetStages": [
    {
      "name": "阶段名称",
      "description": "描述",
      "contentStages": [
        {
          "name": "操作名称",
          "description": "描述"
        }
      ]
    }
  ]
}
```

### Tileset Stages

| 名称 | 说明 |
|------|------|
| `upgrade` | 升级版本 |
| `combine` | 合并外部 tileset |
| `gzip` | GZIP 压缩 |
| `ungzip` | GZIP 解压 |

### Content Stages

| 名称 | 说明 |
|------|------|
| `glbToB3dm` | GLB → B3DM |
| `glbToI3dm` | GLB → I3DM |
| `b3dmToGlb` | B3DM → GLB |
| `i3dmToGlb` | I3DM → GLB |
| `separateGltf` | 分离 GLB 资源 |
| `optimizeGlb` | 优化 GLB |
| `optimizeB3dm` | 优化 B3DM |
| `optimizeI3dm` | 优化 I3DM |

### Pipeline 示例

```bash
npx 3d-tiles-tools pipeline -i ./pipeline.json
```

## 常用工作流

### 压缩 tileset 并打包

```bash
# 1. 压缩
npx 3d-tiles-tools gzip -i ./tileset/ -o ./tileset-gzipped/

# 2. 打包为 3TZ
npx 3d-tiles-tools convert -i ./tileset-gzipped/ -o ./tileset.3tz
```

### 升级到 3D Tiles 1.1

```bash
npx 3d-tiles-tools upgrade -i ./tileset.json -o ./tileset-v1.1/ --targetVersion 1.1
```

### 合并多个区域 tileset

```bash
npx 3d-tiles-tools merge -i ./regionA/tileset.json -i ./regionB/tileset.json -o ./merged/
```

### 优化并压缩

```bash
npx 3d-tiles-tools optimizeB3dm -i ./input.b3dm -o ./opt.b3dm --options --draco.compressMeshes
npx 3d-tiles-tools gzip -i ./tileset/ -o ./tileset-optimized/
```

## 注意事项

1. **路径大小写敏感**: 所有输入输出路径区分大小写
2. **输入格式**: 输入可以是目录、.3tz、.3dtiles 或 .zip 文件
3. **GLB vs GLTF**: GLB 是二进制格式，GLTF 是文本格式

## 参考资源

- **GitHub**: https://github.com/CesiumGS/3d-tiles-tools
- **3D Tiles 规范**: https://cesium.com/3d-tiles/
- **gltf-pipeline**: https://github.com/CesiumGS/gltf-pipeline