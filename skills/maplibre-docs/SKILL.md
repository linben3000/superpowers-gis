---
name: maplibre-docs
description: 生成 MapLibre GL JS 示例代码。触发：当用户需要示例、例子、demo、创建一个地图、添加图层、添加Source、添加控件、添加Marker、添加Popup、3D地形、Globe投影、自定义图层等MapLibre相关功能时使用此技能。
---

# MapLibre GL JS 示例文档生成

本 skill 用于生成可运行的 MapLibre GL JS 示例代码。基于 `test/examples/` 中的现有示例风格生成标准化的 HTML 示例。

## 输入理解

根据用户需求提取关键信息：
1. **功能类型**: 要实现什么功能？（地图初始化 / Source / Layer / Control / UI 组件 / 3D / 交互）
2. **具体需求**: 使用的具体类或方法（如 GeoJSONSource, circle layer, Marker 等）
3. **参数配置**: 位置、样式、交互方式等具体参数

## 生成流程

### 1. 确定示例类型

参考 `references/` 目录下的文件选择正确的示例类型：

| 功能 | 关键类 |
|------|--------|
| 地图初始化 | `maplibregl.Map` |
| 添加 Source | `map.addSource()` |
| 添加 Layer | `map.addLayer()` |
| 控件 | `map.addControl()` |
| Marker/Popup | `Marker`, `Popup` |
| 3D 地形 | `TerrainControl` |
| Globe | `GlobeControl` |
| 自定义图层 | CustomLayerInterface |

### 2. 生成 HTML 模板

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <title>{示例标题}</title>
    <meta property="og:description" content="{功能描述}" />
    <meta property="og:created" content="{YYYY-MM-DD}" />
    <meta charset='utf-8'>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel='stylesheet' href='../../dist/maplibre-gl.css' />
    <script src='../../dist/maplibre-gl-dev.js'></script>
    <style>
        body { margin: 0; padding: 0; }
        html, body, #map { height: 100%; }
    </style>
</head>
<body>
    <div id="map"></div>
    <script>
        // 示例代码
    </script>
</body>
</html>
```

### 3. 示例代码模式

**基础地图**:
```javascript
const map = new maplibregl.Map({
    container: 'map',
    style: 'https://demotiles.maplibre.org/style.json',
    center: [lng, lat],
    zoom: 9
});
```

**Source + Layer**:
```javascript
map.on('load', () => {
    map.addSource('source-id', { type: 'geojson', data: '...' });
    map.addLayer({ id: 'layer-id', type: 'circle', source: 'source-id', paint: {...} });
});
```

**Control**:
```javascript
map.addControl(new maplibregl.NavigationControl(), 'top-right');
```

## 参考文件

- Sources: `references/sources.json`
- Layers: `references/layers.json`
- Controls: `references/controls.json`
- API: `references/api-quick-ref.md`

## 输出

生成完整的 HTML 示例文件，保存在用户指定目录或 `generated-examples/`。