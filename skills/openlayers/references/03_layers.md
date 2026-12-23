# 图层配置

本文档介绍 OpenLayers 各种图层的配置方法。

## 图层类型

### TileLayer

用于瓦片数据：

```javascript
import TileLayer from 'ol/layer/Tile.js';

new TileLayer({
  source: new OSM(),
  opacity: 1
});
```

### ImageLayer

用于单幅图像：

```javascript
import ImageLayer from 'ol/layer/Image.js';

new ImageLayer({
  source: new ImageWMS({...}),
  opacity: 0.8
});
```

### VectorLayer

用于矢量数据：

```javascript
import VectorLayer from 'ol/layer/Vector.js';

new VectorLayer({
  source: vectorSource,
  style: styleFunction,
  opacity: 0.8
});
```

### VectorTileLayer

用于矢量瓦片：

```javascript
import VectorTileLayer from 'ol/layer/VectorTile.js';

new VectorTileLayer({
  source: new VectorTile({...}),
  style: styleFunction
});
```

### Group

图层组：

```javascript
import LayerGroup from 'ol/layer/Group.js';

new LayerGroup({
  layers: [layer1, layer2, layer3]
});
```

## 图层属性

| 属性 | 说明 | 默认值 |
|------|------|--------|
| opacity | 透明度 | 1 |
| visible | 可见性 | true |
| source | 数据源 | - |
| style | 样式 | - |
| minZoom | 最小缩放 | 0 |
| maxZoom | 最大缩放 | 32 |
| zIndex | 叠加顺序 | - |

## 图层操作

```javascript
// 添加图层
map.addLayer(layer);

// 移除图层
map.removeLayer(layer);

// 获取图层
const layers = map.getLayers();
layer.setVisible(true);
layer.setOpacity(0.5);
```

## 图层切换

```javascript
// 图层可见性切换
layer.setVisible(!layer.getVisible());

// 底图切换
const baseLayers = {
  osm: new TileLayer({ source: new OSM() }),
  satellite: new TileLayer({ source: new StadiaMaps({...}) })
};

function switchBaseLayer(key) {
  map.getLayers().setAt(0, baseLayers[key]);
}
```