# MapLibre GL JS API 快速参考

## Map 初始化
```javascript
const map = new maplibregl.Map({
    container: 'map',
    style: 'https://demotiles.maplibre.org/style.json',
    center: [-74.5, 40],
    zoom: 9,
    bearing: 0,
    pitch: 0
});
```

## 相机方法
```javascript
map.flyTo({ center: [lng, lat], zoom: 10, bearing: 0, pitch: 45 });
map.easeTo({ center: [lng, lat], zoom: 10, duration: 1000 });
map.jumpTo({ center: [lng, lat], zoom: 10 });
map.fitBounds([[sw_lng, sw_lat], [ne_lng, ne_lat]], { padding: 50 });
```

## 事件
```javascript
map.on('load', () => {});
map.on('click', (e) => e.lngLat);
map.on('zoom', () => map.getZoom());
```

## 坐标
```javascript
const lngLat = new maplibregl.LngLat(lng, lat);
const mercator = maplibregl.MercatorCoordinate.fromLngLat(lngLat);
```

## Style
```javascript
map.addSource('id', { type: 'geojson', data: '...' });
map.addLayer({ id: 'layer', type: 'circle', source: 'source-id', paint: {...} });
map.setPaintProperty('layer', 'circle-color', '#ff0000');
```

## UI
```javascript
new maplibregl.Marker({ color: '#ff0000' }).setLngLat([lng, lat]).addTo(map);
new maplibregl.Popup().setLngLat([lng, lat]).setHTML('Content').addTo(map);
```

## 控件
```javascript
map.addControl(new maplibregl.NavigationControl(), 'top-right');
map.addControl(new maplibregl.ScaleControl({ unit: 'metric' }), 'bottom-left');
```

## 常用 URL
- Demo style: `https://demotiles.maplibre.org/style.json`
- Demo data: `https://docs.mapbox.com/mapbox-gl-js/assets/ne_110m_admin_0_countries.geojson`