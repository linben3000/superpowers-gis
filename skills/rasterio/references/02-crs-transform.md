# CRS and Coordinate Transformation

## Understanding CRS in Rasterio

```python
import rasterio

with rasterio.open('raster.tif') as src:
    # CRS object
    print(src.crs)  # CRS.from_epsg(32618)
    print(src.crs.to_epsg())  # 32618
    
    # As proj4 string
    print(src.crs.to_proj4())  # '+proj=utm +zone=18 +datum=WGS84...'
    
    # As WKT
    print(src.crs.to_wkt())
```

## CRS Transformation

```python
import rasterio
from rasterio.warp import (
    calculate_default_transform,
    reproject,
    Resampling
)

# Reproject raster to new CRS
with rasterio.open('input.tif') as src:
    # Calculate transform for new CRS
    transform, width, height = calculate_default_transform(
        src.crs,           # Source CRS
        'EPSG:3857',       # Destination CRS
        src.width,
        src.height,
        *src.bounds
    )
    
    # Update profile
    kwargs = src.profile.copy()
    kwargs.update(
        crs='EPSG:3857',
        transform=transform,
        width=width,
        height=height
    )
    
    # Reproject each band
    with rasterio.open('output.tif', 'w', **kwargs) as dst:
        for i in range(1, src.count + 1):
            reproject(
                source=rasterio.band(src, i),
                destination=rasterio.band(dst, i),
                src_crs=src.crs,
                dst_crs='EPSG:3857',
                resampling=Resampling.bilinear
            )
```

## Coordinate Transformation

```python
# Pixel to World coordinates
with rasterio.open('raster.tif') as src:
    # Single pixel
    x, y = src.xy(50, 50)  # (x, y) -> (500500.0, 3999500.0)
    
    # Multiple pixels
    rows = [0, 50, 99]
    cols = [0, 50, 99]
    for r, c in zip(rows, cols):
        x, y = src.xy(r, c)
        print(f"Pixel ({r},{c}) -> ({x:.2f}, {y:.2f})")

# World to Pixel coordinates
with rasterio.open('raster.tif') as src:
    # Single world coord
    row, col = src.index(500000, 4000000)  # (row, col)
    
    # Multiple world coords
    coords = [(500000, 4000000), (500500, 4000500)]
    for x, y in coords:
        row, col = src.index(x, y)
        print(f"World ({x},{y}) -> Pixel ({row},{col})")
```

## Common CRS Codes

| EPSG | Description |
|------|-------------|
| 4326 | WGS84 (lat/lon) |
| 326xx | UTM Northern (xx = zone) |
| 327xx | UTM Southern (xx = zone) |
| 3857 | Web Mercator |
| 32648 | UTM zone 48N |

```python
# Set CRS when creating raster
profile = {
    'driver': 'GTiff',
    'height': 100,
    'width': 100,
    'count': 1,
    'dtype': rasterio.uint8,
    'crs': 'EPSG:32648',  # Can use string
    'transform': rasterio.transform.from_origin(500000, 4000000, 10, 10)
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1)
```

## Resampling during Reprojection

Different resampling methods for different data types:

```python
from rasterio.warp import Resampling

# Categorical data (land cover)
Resampling.nearest

# Continuous data (elevation, temperature)
Resampling.bilinear

# Smoothed continuous data
Resampling.cubic

# High quality (slow)
Resampling.lanczos

# DEM data
Resampling.average

# Ordinal data
Resampling.mode
```