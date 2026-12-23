---
name: openlayers
description: OpenLayers 是高性能 JavaScript 地图库，用于 Web 上展示交互式地图。支持矢量/栅格图层、WMS/WFS 服务、多种格式(GeoJSON, KML, GPX)。当用户提到 OpenLayers、ol、WebGIS、地图、GeoJSON、KML、WMS 时使用此技能。
---

# OpenLayers 技能指南

OpenLayers 是一个功能丰富的 JavaScript 地图库，用于在 Web 上展示交互式地图。

## 1. 安装

### 1.1 NPM 安装

```bash
npm create ol-app
cd my-ol-app
npm install
npm start
```

### 1.2 手动安装

```bash
npm install ol
```

### 1.3 CDN 引入

```html
<script src="https://cdn.openlayers.org/ol/v10.8.0/dist/ol.js"></script>
<link rel="stylesheet" href="https://cdn.openlayers.org/ol/v10.8.0/dist/ol.css">
```

## 2. 基础使用

### 2.1 基础地图

```javascript
import Map from 'ol/Map.js';
import View from 'ol/View.js';
import TileLayer from 'ol/layer/Tile.js';
import OSM from 'ol/source/OSM.js';

const map = new Map({
  target: 'map',
  layers: [
    new TileLayer({
      source: new OSM()
    })
  ],
  view: new View({
    center: [0, 0],
    zoom: 2
  })
});
```

### 2.2 HTML 结构

```html
<div id="map" style="width: 100%; height: 100vh;"></div>
```

## 3. 图层与数据源

### 3.1 栅格图层

```javascript
import TileLayer from 'ol/layer/Tile.js';
import XYZ from 'ol/source/XYZ.js';
import StadiaMaps from 'ol/source/StadiaMaps.js';

// Stadia Maps
new TileLayer({
  source: new StadiaMaps({
    apiKey: 'YOUR-API-KEY',
    layer: 'stamen_watercolor'
  })
});

// Custom XYZ
new TileLayer({
  source: new XYZ({
    url: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
    attributions: '© OpenStreetMap'
  })
});
```

### 3.2 矢量图层

```javascript
import VectorLayer from 'ol/layer/Vector.js';
import VectorSource from 'ol/source/Vector.js';
import GeoJSON from 'ol/format/GeoJSON.js';

const vectorLayer = new VectorLayer({
  source: new VectorSource({
    url: 'data/countries.geojson',
    format: new GeoJSON()
  }),
  style: {
    'fill-color': 'rgba(255, 255, 255, 0.5)',
    'stroke-color': '#333',
    'stroke-width': 1
  }
});
```

### 3.3 WMS 图层

```javascript
import ImageLayer from 'ol/layer/Image.js';
import ImageWMS from 'ol/source/ImageWMS.js';

const wmsLayer = new ImageLayer({
  source: new ImageWMS({
    url: 'http://localhost:8080/geoserver/workspace/wms',
    params: { 'LAYERS': 'workspace:layer' },
    serverType: 'geoserver'
  })
});
```

## 4. 坐标转换

### 4.1 经纬度转换

```javascript
import { fromLonLat, toLonLat } from 'ol/proj.js';

// 经纬度转 Web Mercator
const coords = fromLonLat([116.4074, 39.9042]);

// Web Mercator  转经纬度
const lonLat = toLonLat(coords);
```

### 4.2 投影转换

```javascript
import { transform } from 'ol/proj.js';

const transformed = transform(
  [116.4074, 39.9042],
  'EPSG:4326',
  'EPSG:3857'
);
```

## 5. 交互

### 5.1 拖拽加载

```javascript
import DragAndDrop from 'ol/interaction/DragAndDrop.js';
import GPX from 'ol/format/GPX.js';
import GeoJSON from 'ol/format/GeoJSON.js';
import KML from 'ol/format/KML.js';

const dragAndDrop = new DragAndDrop({
  formatConstructors: [GPX, GeoJSON, KML]
});

dragAndDrop.on('addfeatures', (event) => {
  const vectorSource = new VectorSource({
    features: event.features
  });
  map.addLayer(new VectorLayer({ source: vectorSource }));
  map.getView().fit(vectorSource.getExtent());
});

map.addInteraction(dragAndDrop);
```

### 5.2 绘制交互

```javascript
import Draw from 'ol/interaction/Draw.js';

const draw = new Draw({
  source: vectorSource,
  type: 'Polygon'
});

map.addInteraction(draw);
```

### 5.3 选择交互

```javascript
import Select from 'ol/interaction/Select.js';

const select = new Select();

select.on('select', (event) => {
  event.selected.forEach((feature) => {
    console.log(feature.get('name'));
  });
});

map.addInteraction(select);
```

## 6. 控件

### 6.1 默认控件

```javascript
const map = new Map({
  controls: defaultControls().extend([
    new ScaleLine(),
    new FullScreen()
  ])
});
```

### 6.2 自定义控件

```javascript
import { defaults as defaultControls, ScaleLine, FullScreen, ZoomSlider } from 'ol/control.js';

const map = new Map({
  controls: defaultControls().extend([
    new ScaleLine({ units: 'metric' }),
    new FullScreen(),
    new ZoomSlider()
  ])
});
```

## 7. 样式

### 7.1 要素样式

```javascript
import { Style, Fill, Stroke, Circle, Icon } from 'ol/style.js';

const style = new Style({
  fill: new Fill({ color: 'rgba(255, 255, 255, 0.5)' }),
  stroke: new Stroke({ color: '#333', width: 2 }),
  image: new Circle({
    radius: 8,
    fill: new Fill({ color: 'red' })
  })
});
```

### 7.2 条件样式

```javascript
function styleFunction(feature) {
  const population = feature.get('population');

  return new Style({
    fill: new Fill({
      color: population > 10000000 ? 'red' : 'orange'
    })
  });
}
```

## 8. 事件处理

### 8.1 点击事件

```javascript
map.on('click', (event) => {
  map.forEachFeatureAtPixel(event.pixel, (feature) => {
    console.log(feature.get('name'));
  });
});
```

### 8.2 鼠标移动

```javascript
map.on('pointermove', (event) => {
  if (event.dragging) return;

  const pixel = map.getEventPixel(event.originalEvent);
  const feature = map.getFeatureAtPixel(pixel);

  map.getTargetElement().style.cursor = feature ? 'pointer' : '';
});
```

## 9. GeoServer 集成

### 9.1 WMS

```javascript
const wmsSource = new ImageWMS({
  url: 'http://localhost:8080/geoserver/workspace/wms',
  params: { 'LAYERS': 'workspace:layer' }
});
```

### 9.2 WFS

```javascript
const wfsSource = new VectorSource({
  format: new GeoJSON(),
  url: (extent) => `httplocalhost:8080/geoserver/workspace/ows?service=WFS&version=1.1.0&request=GetFeature&typeName=workspace:layer&bbox=${extent.join(',')}`
});
```

## 10. 性能优化

### 10.1 懒加载

```javascript
const vectorLayer = new VectorLayer({
  source: new VectorSource({
    strategy: all
  })
});
```

### 10.2 渲染优化

```javascript
vectorLayer.setRenderOrder(null);
vectorLayer.setDeclutter(true);
```

## 11. 参考资料

- 官网: https://openlayers.org/
- 示例: https://openlayers.org/en/latest/examples/
- 文档: https://openlayers.org/doc/
- API: https://openlayers.org/en/latest/apidoc/

## 12. 技能包含内容

技能包含以下参考文档，位于 `references/` 目录：

- `01_supported_formats.md` - 支持的数据格式
- `02_data_sources.md` - 数据源配置
- `03_layers.md` - 图层配置
- `04_controls.md` - 控件配置
- `05_interactions.md` - 交互配置
- `06_styling.md` - 样式配置
- `07_server_integration.md` - 服务端集成

技能包含以下示例脚本，位于 `scripts/` 目录：

- `basic_map.html` - 基础地图
- `vector_layer.html` - 矢量图层
- `geojson_editor.html` - GeoJSON 编辑器