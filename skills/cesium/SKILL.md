---
name: cesium
description: Cesium 是用于 3D 地理空间数据可视化的平台，包括 CesiumJS (Web)、Cesium for Unity、Cesium for Unreal。3D Tiles 是其核心的空间数据规范，适用于数字孪生、智慧城市、GIS 可视化等场景。当用户提到 Cesium、CesiumJS、3D Tiles、GLB、GLTF、LAS、OBJ、OSGB、py3dtilers、Cesium ion、Cesium for Unity、Cesium for Unreal 时使用此技能。
---

# Cesium 技能指南

Cesium 是用于 3D 地理空间数据可视化的平台，包含 Web (CesiumJS)、Unity、Unreal 三个版本。

## 1. 生态概览

| 平台 | 说明 | 官网 |
|------|------|------|
| CesiumJS | Web 3D 可视化 | https://cesium.com/ |
| Cesium for Unity | Unity 3D 插件 | https://cesium.com/learn/unity/ |
| Cesium for Unreal | Unreal 3D 插件 | https://cesium.com/learn/unreal/ |
| Cesium ion | 云端数据处理 | https://cesium.com/learn/ |

## 2. 3D Tiles 转换流程

### 2.1 支持的输入格式

| 格式 | 说明 | 适用场景 |
|------|------|----------|
| GLB/GLTF | glTF 二进制格式 | 模型数据 |
| LAS/LAZ | LiDAR 点云 | 地形数据 |
| OBJ | Wavefront 模型 | 通用模型 |
| GeoJSON | 矢量数据 | 建筑轮廓 |
| OSGB | 倾斜摄影 | 实景三维 |
| CityGML | 城市模型 | 建筑模型 |

### 2.2 转换工具

#### py3dtilers (推荐)

Python 工具，支持多种格式转换：

```bash
# 安装
pip install py3dtilers

# GLB/GLTF 转换
py3dtilers /path/to/model.glb --output /path/to/tileset

# LAS 点云转换
py3dtilers /path/to/points.las --output /path/to/tileset

# GeoJSON 建筑转换
py3dtilers /path/to/buildings.geojson --output /path/to/tileset
```

#### gluon

Cesium 命令行工具：

```bash
# 安装
npm install -g @cesium/gluon

# 使用
gluon convert input.glb -o output/
```

#### Cesium ion

云端转换：

1. 上传数据到 https://ion.cesium.com/
2. 使用 3D Tiling Pipelines
3. 获取 tileset URL

#### osgb2tiles3

倾斜摄影转换：

```bash
osgb2tiles3 -i /path/osgb -o /path/tileset
```

### 2.3 MVP 转换流程

```
输入数据 → CRS 转换 → 空间分块 → LOD 生成 → Draco 压缩 → 属性映射 → 3D Tiles 输出
```

**完整命令示例：**

```bash
# 1. 基本转换
py3dtilers input.glb --output tileset/

# 2. 带 LOD
py3dtilers input.glb --output tileset/ --lod 3

# 3. Draco 压缩
gltf-pipeline -i model.glb -o modelDraco.glb --draco.compressionLevel 4

# 4. 验证
3d-tiles-validator -i tileset/
```

### 2.4 输出结构

```
tileset/
├── tileset.json          # tileset 定义
├── tiles/
│   ├── 0/             # LOD 0 (最详细)
│   │   └── 0_0_0.b3dm
│   ├── 1/             # LOD 1
│   │   └── 1_0_0.b3dm
│   └── ...
└── textures/
    └── 0_0_0.ktx2
```

## 3. CesiumJS 使用

### 3.1 安装

```bash
# NPM
npm install cesium

# CDN
<script src="https://cesium.com/downloads/cesiumjs/releases/1.124/Build/Cesium/Cesium.js"></script>
<link href="https://cesium.com/downloads/cesiumjs/releases/1.124/Build/Cesium/Widgets/widgets.css" rel="stylesheet">
```

### 3.2 基础使用

```javascript
// 1. 创建 viewer
const viewer = new Cesium.Viewer('cesiumContainer', {
    terrainProvider: Cesium.createWorldTerrain(),
    baseLayerPicker: true,
    timeline: false,
    animation: false
});

// 2. 加载本地 tileset
const tileset = await Cesium.Cesium3DTileset.fromUrl(
    'http://localhost:8000/tileset/tileset.json'
);
viewer.scene.primitives.add(tileset);

// 3. 加载 Ion 资���
const ionTileset = await Cesium.Cesium3DTileset.fromIonAssetId(12345);
viewer.scene.primitives.add(ionTileset);

// 4. 定位视角
viewer.camera.flyTo(tileset);
```

### 3.3 坐标系转换

```javascript
// WGS84 经纬度转笛卡尔
const cartesian = Cesium.Cartesian3.fromDegrees(lon, lat, height);

// 笛卡尔转经纬度
const cartographic = Cesium.Cartographic.fromCartesian(cartesian);
const lon = Cesium.Math.toDegrees(cartographic.longitude);
const lat = Cesium.Math.toDegrees(cartographic.latitude);
const height = cartographic.height;
```

### 3.4 样式与交互

```javascript
// 设置样式
tileset.style = new Cesium.Cesium3DTileStyle({
    color: {
        conditions: [
            ['${height} > 100', 'color("red")'],
            ['${height} > 50', 'color("orange")'],
            ['true', 'color("blue")']
        ]
    }
});

// 点击事件
const handler = new Cesium.ScreenSpaceEventHandler(viewer.scene.canvas);
handler.setInputAction(function(movement) {
    const picked = viewer.scene.pick(movement.position);
    if (Cesium.defined(picked) && picked instanceof Cesium.Cesium3DTileFeature) {
        console.log(picked.getProperty('name'));
    }
}, Cesium.ScreenSpaceEventType.LEFT_CLICK);
```

## 4. Cesium for Unity

### 4.1 安装

1. 从 Unity Asset Store 下载 Cesium for Unity
2. 或从 https://cesium.com/downloads/ 下载
3. 导入 Package: Window → Package Manager → Add package from tarball

### 4.2 配置

1. 添加 Cesium World Terrain + Ion Assets
2. 在 Project Settings → Cesium 中配置 API Token
3. 创建 CesiumGeoreference 对象

### 4.3 使用

```csharp
// C# 脚本
using CesiumForUnity;

// 加载 tileset
var tileset = gameObject.AddComponent<Cesium3DTileset>();
tileset.tilesetSource = CesiumTilesetSource.FromUrl;
tileset.url = "http://localhost:8000/tileset/tileset.json";

// 获取特征属性
var feature = GetComponent<Cesium3DTileFeature>();
string name = feature.GetPropertyString("name");
```

## 5. Cesium for Unreal

### 5.1 安装

1. 从 Epic Marketplace 下载 Cesium for Unreal
2. 或从 https://cesium.com/downloads/ 获取
3. 安装插件到 Unreal 工程

### 5.2 配置

1. 在 Plugins 中启用 Cesium for Unreal
2. 在 Project Settings → Cesium 配置 API Token
3. 添加 CesiumWorldTerrain 蓝图

### 5.3 使用

```cpp
// C++ 示例
#include "Cesium/Public/Cesium3DTileset.h"

ACesium3DTileset* Tileset = NewObject<ACesium3DTileset>();
Tileset->SetTilesetURL("http://localhost:8000/tileset/tileset.json");
Tileset->RegisterComponent();
```

## 6. 服务端集成

### 6.1 GeoServer WFS

```javascript
// 加载 GeoServer WFS
const dataSource = await Cesium.GeoJsonDataSource.load(
    'http://localhost:8080/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=workspace:layer'
);
viewer.dataSources.add(dataSource);
```

### 6.2 GeoServer WMS

```javascript
// 加载 WMS 影像
const provider = new Cesium.WebMapServiceImageryProvider({
    url: 'http://localhost:8080/geoserver/wms',
    layers: 'workspace:layer',
    credit: 'GeoServer'
});
viewer.imageryLayers.addImageryProvider(provider);
```

### 6.3 3D Tiles 服务

通过 Nginx 或任何 Web 服务器托管：

```nginx
server {
    listen 8000;
    root /path/to/tileset;

    location / {
        autoindex on;
        add_header Access-Control-Allow-Origin *;
    }
}
```

## 7. 性能优化

### 7.1 加载优化

```javascript
// 设置加载范围
tileset.dynamicScreenSpaceError = true;
tileset.maximumScreenSpaceError = 16;

// 预加载
tileset.preloadFrontFaces = true;
tileset.preloadLevel = 1;
```

### 7.2 渲染优化

```javascript
// 关闭不需要的功能
viewer.scene.globe.depthTestAgainstTerrain = false;
viewer.scene.logarithmicDepthBuffer = true;

// 纹理压缩
tileset.quantizePositions = true;
```

### 7.3 内存管理

```javascript
// 卸载不可见瓦片
tileset.memoryCachedTileCount = 100;

// 监控内存
console.log(viewer.scene.getPerformanceDisplay());
```

## 8. 参考资料

- Cesium API: https://cesium.com/learn/apis/
- CesiumJS API: https://cesium.com/docs/cesiumjs-ref-doc/
- 3D Tiles 规范: https://cesium.com/specs/1.0/
- Cesium ion: https://cesium.com/learn/
- Cesium for Unity: https://cesium.com/learn/unity/
- Cesium for Unreal: https://cesium.com/learn/unreal/

## 9. 技能包含内容

技能包含以下参考文档，位于 `references/` 目录：

- `3dtiles_spec.md` - 3D Tiles 规范详解
- `coordinate_systems.md` - 坐标系转换参考
- `tools.md` - 转换工具对比
- `validation.md` - tileset 校验指南