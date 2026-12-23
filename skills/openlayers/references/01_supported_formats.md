# 支持的数据格式

本文档介绍 OpenLayers 支持的数据格式。

## 矢量格式

### GeoJSON

```javascript
import GeoJSON from 'ol/format/GeoJSON.js';

const format = new GeoJSON();
const features = format.readFeatures(geojsonString);
const geojson = format.writeFeatures(features);
```

### KML

```javascript
import KML from 'ol/format/KML.js';

const kmlFormat = new KML({
  extractStyles: true,
  showPointNames: true
});
```

### GPX

```javascript
import GPX from 'ol/format/GPX.js';

const gpxFormat = new GPX();
```

### IGC (飞行轨迹)

```javascript
import IGC from 'ol/format/IGC.js';
```

### TopoJSON

```javascript
import TopoJSON from 'ol/format/TopoJSON.js';
```

### Esri JSON

```javascript
import EsriJSON from 'ol/format/EsriJSON.js';
```

## 栅格格式

### TIFF

```javascript
import GeoTIFF from 'ol/source/GeoTIFF.js';

new TileLayer({
  source: new GeoTIFF({
    sources: [
      { url: 'https://example.com/raster.tif' }
    ]
  })
});
```

### BMP/PNG/JPEG

```javascript
import ImageLayer from 'ol/layer/Image.js';
import Static from 'ol/source/ImageStatic.js';
```

## OGC 服务

### WMS

```javascript
import ImageWMS from 'ol/source/ImageWMS.js';
import TileWMS from 'ol/source/TileWMS.js';
```

### WFS

```javascript
import VectorSource from 'ol/source/Vector.js';
import WFS from 'ol/format/WFS.js';
```

### WMTS

```javascript
import WMTS from 'ol/source/WMTS.js';
import WMTSTileGrid from 'ol/tilegrid/WMTS.js';
```

### TMS

```javascript
import TileImage from 'ol/source/TileImage.js';
```

## 格式选择

| 数据类型 | 推荐格式 |
|----------|----------|
| 矢量点线面 | GeoJSON |
| 轨迹数据 | GPX |
| 航空轨迹 | IGC |
| 栅格影像 | TIFF |
| 地图服务 | WMS |