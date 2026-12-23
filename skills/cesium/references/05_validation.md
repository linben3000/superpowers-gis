# 3D Tiles 校验指南

本文档介绍 3D Tiles tileset 的校验方法和工具。

## 校验工具

### 3d-tiles-validator

官方校验工具：

```bash
# 安装
npm install -g 3d-tiles-validator

# 校验 tileset
3d-tiles-validator -i path/to/tileset/
```

### Cesium ion 校验

上传到 Cesium ion 自动校验：

1. 访问 https://ion.cesium.com/
2. 上传 tileset
3. 查看校验报告

## 常见错误

### 1. 路径错误

```json
// 错误：相对路径不正确
"uri": "tiles/0/0.b3dm"

// 修正：确保与 tileset.json 位置一致
"uri": "./tiles/0/0.b3dm"
```

### 2. Bounding Volume 错误

```json
// 错误：缺少 boundingVolume
{ "content": { "uri": "0.b3dm" } }

// 修正：添加 boundingVolume
{
    "boundingVolume": {
        "box": [0, 0, 0, 100, 100, 100]
    },
    "content": { "uri": "0.b3dm" }
}
```

### 3. geometricError 错误

```json
// 错误：根瓦片 geometricError 为 0
{ "geometricError": 0, "children": [...] }

// 修正：设置合理的 geometricError
{ "geometricError": 1024, "children": [...] }
```

### 4. 内容 URI 重复

确保每个 content URI 唯一：

```json
// 错误：重复 URI
"children": [
    { "content": { "uri": "tile.b3dm" } },
    { "content": { "uri": "tile.b3dm" } }
]

// 修正：使用唯一 URI
"children": [
    { "content": { "uri": "tile0.b3dm" } },
    { "content": { "uri": "tile1.b3dm" } }
]
```

## 校验脚本

```bash
#!/bin/bash
# validate_tileset.sh

TILESET_DIR=$1

if [ -z "$TILESET_DIR" ]; then
    echo "Usage: $0 <tileset_directory>"
    exit 1
fi

echo "Validating tileset at: $TILESET_DIR"

# 检查 tileset.json 是否存在
if [ ! -f "$TILESET_DIR/tileset.json" ]; then
    echo "Error: tileset.json not found"
    exit 1
fi

# 使用 validator
3d-tiles-validator -i "$TILESET_DIR"

echo "Validation complete"
```

## 在线校验

- Cesium ion: https://ion.cesium.com/
- Cesium Inspector (CesiumJS): 在 viewer 中启用 Cesium Inspector

## 性能校验

使用 CesiumJS 开发者工具：

```javascript
// 开启性能显示
viewer.scene.performanceDisplay = true;

// 获取瓦片统计
const tiles = viewer.scene.primitives.get(0);
console.log(tiles);

// 内存使用
console.log(viewer.scene.frameState.creditDisplay);
```