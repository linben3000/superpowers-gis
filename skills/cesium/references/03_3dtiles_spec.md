# 3D Tiles 规范详解

本文档详细介绍 3D Tiles 规范的结构和使用。

## 核心概念

### Tileset

Tileset 是 3D Tiles 数据集的根容器：

```json
{
    "asset": {
        "version": "1.0",
        "tilesetVersion": "1.0.0"
    },
    "geometricError": 512,
    "root": { }
}
```

### Tile

Tile 是空间数据的基本单元：

```json
{
    "boundingVolume": {
        "box": [x, y, z, halfX, halfY, halfZ]
    },
    "geometricError": 256,
    "content": {
        "uri": "0/0_0.b3dm"
    },
    "children": [ ]
}
```

### Bounding Volume

边界体定义瓦片的地理范围：

**Box (立方体)**
```json
"boundingVolume": {
    "box": [centerX, centerY, centerZ, halfX, halfY, halfZ]
}
```

**Sphere (球体)**
```json
"boundingVolume": {
    "sphere": [centerX, centerY, centerZ, radius]
}
```

**Region (区域)**
```json
"boundingVolume": {
    "region": [west, south, east, north, minHeight, maxHeight]
}
```

## 内容格式

### B3DM (Batched 3D Model)

批量 3D 模型，包含多个几何体：

```json
{
    "magic": "b3dm",
    "version": 1,
    "byteLength": 124,
    "featureTableJsonByteLength": 48,
    "featureTableBinaryByteLength": 64,
    "batchTableJsonByteLength": 32,
    "batchTableBinaryByteLength": 0
}
```

**特征表字段：**
- BATCH_ID
- POSITION
- NORMAL
- UV0

### Pnts (Points)

点云数据：

```json
{
    "magic": "pnts",
    "version": 1,
    "byteLength": 100,
    "featureTableJsonByteLength": 40,
    "featureTableBinaryByteLength": 32
}
```

**特征表字段：**
- POSITION (必需)
- COLOR (RGB/RGBA)
- NORMAL
- CLASSIFICATION

### I3S (Indexed 3D Scene)

Indexed 3D Scene 格式：

```json
{
    "indexed": true,
    "indexedTimestamp": "2024-01-01T00:00:00Z"
}
```

## LOD 结构

### QuadTree (四叉树)

适用于大范围地形：

```
root
├── 0/ (1x1)
│   ├── 0/0/ (2x2)
│   └── 1/0/
└── 1/
```

### Octree (八叉树)

适用于点云：

```
root
├── 0/
│   ├── 0_0_0/
│   │   └── 0_0_0_0/
│   ├── 0_0_1/
│   └── ...
```

### Tiled LOD

显式定义每级 LOD：

```json
{
    "geometricError": 512,
    "children": [ {
        "geometricError": 256,
        "content": { "uri": "lod1.b3dm" }
    } ]
}
```

## 属性数据

### Batch Table

每个 B3DM 包含 Batch Table 存储属性：

```json
{
    "id": [0, 1, 2],
    "name": ["Building A", "Building B", "Building C"],
    "height": [100, 80, 120]
}
```

### Feature Table

每条记录的几何属性：

```json
{
    "BATCH_ID": {
        "byteOffset": 0
    },
    "POSITION": {
        "byteOffset": 32
    }
}
```

## 样式表达式

### 条件表达式

```json
{
    "color": {
        "conditions": [
            ['${height} > 100', 'color("red")'],
            ['${height} > 50', 'color("orange")'],
            ['true', 'color("blue")']
        ]
    }
}
```

### 函数

```json
{
    "pointSize": "${height} / 10",
    "color": "rgb(${red}, ${green}, ${blue})"
}
```

## 瓦片查找

### Tile 坐标

瓦片坐标编码：

| z | x | y |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0-1 | 0-1 |
| 2 | 0-3 | 0-3 |

### URL 模式

```
tileset.json
tiles/{z}/{x}/{y}.b3dm
```

## 性能指标

### geometricError

| 值 | 含义 |
|----|------|
| 0 | 叶子瓦片 |
| > 0 | 需要进一步细分 |

### Refine

```json
{
    "refine": "REPLACE"  // 或 "ADD"
}
```

## 完整示例

```json
{
    "asset": {
        "version": "1.0",
        "tilesetVersion": "1.0.0"
    },
    "geometricError": 1024,
    "root": {
        "boundingVolume": {
            "region": [-180, -90, 180, 90, -1000, 9000]
        },
        "geometricError": 512,
        "content": {
            "uri": "tileset.json"
        },
        "children": [
            {
                "boundingVolume": {
                    "region": [-180, -90, 0, 0, -1000, 9000]
                },
                "geometricError": 256,
                "content": {
                    "uri": "0/0/0.b3dm"
                }
            }
        ]
    }
}
```