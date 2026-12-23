# 数据源配置

本文档介绍 OpenLayers 各种数据源的配置方法。

## 栅格数据源

### OSM

```javascript
import OSM from 'ol/source/OSM.js';

new TileLayer({
  source: new OSM({
    attributions: '© OpenStreetMap contributors'
  })
});
```

### Stadia Maps

```javascript
import StadiaMaps from 'ol/source/StadiaMaps.js';

new TileLayer({
  source: new StadiaMaps({
    apiKey: 'YOUR-API-KEY',
    layer: 'stamen_watercolor'
  })
});
```

常用图层：`stamen_watercolor`, `stadia_outdoors`

### XYZ

```javascript
import XYZ from 'ol/source/XYZ.js';

new TileLayer({
  source: new XYZ({
    url: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
    maxZoom: 19
  })
});
```

### Bing Maps

```javascript
import BingMaps from 'ol/source/BingMaps.js';

new TileLayer({
  source: new BingMaps({
    key: 'YOUR-BING-API-KEY',
    imagerySet: 'Aerial'
  })
});
```

### Mapbox

```javascript
import MapboxStyle from 'ol/source/MapboxStyle.js';

new TileLayer({
  source: new MapboxStyle({
    styleUrl: 'mapbox://styles/mapbox/streets-v12',
    accessToken: 'YOUR-MAPBOX-TOKEN'
  })
});
```

## 矢量数据源

### VectorSource

```javascript
import VectorSource from 'ol/source/Vector.js';

const source = new VectorSource({
  url: 'data.geojson',
  format: new GeoJSON(),
  strategy: all  // all, bbox
});
```

### Cluster

```javascript
import Cluster from 'ol/source/Cluster.js';

const clusterSource = new Cluster({
  source: vectorSource,
  distance: 50  // 聚类距离（像素）
});
```

## WMS 数据源

### ImageWMS

```javascript
import ImageWMS from 'ol/source/ImageWMS.js';

const wmsSource = new ImageWMS({
  url: 'http://localhost:8080/geoserver/workspace/wms',
  params: { 'LAYERS': 'workspace:layer' },
  serverType: 'geoserver',
  crossOrigin: 'anonymous'
});
```

### TileWMS

```javascript
import TileWMS from 'ol/source/TileWMS.js';

const tileWmsSource = new TileWMS({
  url: 'http://localhost:8080/geoserver/workspace/wms',
  params: { 'LAYERS': 'workspace:layer' },
  serverType: 'geoserver',
  tileGrid: new WMTSTileGrid({
    origin: [-180, 90],
    resolutions: [...],
    matrixIds: [...]
  })
});
```

## 数据源对比

| 数据源 | 类型 | 适用场景 |
|--------|------|----------|
| OSM | 栅格 | 免费底图 |
| XYZ | 栅格 | 自定义瓦片 |
| VectorSource | 矢量 | GeoJSON/KML |
| ImageWMS | 栅格 | WMS 服务 |
| TileWMS | 栅格 | WMS 瓦片 |
| Cluster | 矢量 | 要素聚合 |