# Overviews (Pyramids)

## Understanding Overviews

Overviews (also called pyramids) are reduced-resolution versions of a raster that allow faster display at zoomed-out levels. They're automatically used by GIS software for display performance.

```python
# Check existing overviews
with rasterio.open('raster.tif') as src:
    overviews = src.overviews(1)  # Overview factors for band 1
    print(f"Overview factors: {list(overviews)}")  # [2, 4, 8, 16]
```

## Building Overviews

```python
import rasterio.warp

with rasterio.open('raster.tif', 'r+') as src:
    # Build overviews at factors [2, 4, 8, 16]
    src.build_overviews([2, 4, 8, 16], Resampling.average)
    
    # Update tags
    src.update_tags(OVERVIEW_COUNT=len(src.overviews(1)))
```

## Reading Overviews

```python
# Read at different overview levels
with rasterio.open('raster.tif') as src:
    # Read base resolution
    base = src.read(1)
    
    # Read 2x reduced (overview level 2)
    overview_2 = src.read(1, overview_level=1)
    
    # Read 4x reduced (overview level 4)
    overview_4 = src.read(1, overview_level=2)
```

## Overview Resampling Methods

```python
from rasterio.warp import Resampling

# Average - recommended for continuous data (DEM)
src.build_overviews([2, 4, 8, 16], Resampling.average)

# Nearest - for categorical data (land cover)
src.build_overviews([2, 4, 8, 16], Resampling.nearest)

# Mode - for ordinal data
src.build_overviews([2, 4, 8, 16], Resampling.mode)
```

## Checking and Managing Overviews

```python
# List all overview levels
with rasterio.open('raster.tif') as src:
    for i in range(src.count):
        band = i + 1
        overviews = src.overviews(band)
        print(f"Band {band}: {list(overviews)}")
```

## Compression and Overviews

```python
# Create with compression and overviews
profile = {
    'driver': 'GTiff',
    'height': 1000,
    'width': 1000,
    'count': 1,
    'dtype': rasterio.uint8,
    'compress': 'lzw',  # LZW compression
    'tiled': True,
    'blockxsize': 256,
    'blockysize': 256
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1)
    dst.build_overviews([2, 4, 8, 16], Resampling.average)
```

## Removing Overviews

```python
# Remove overviews by rewriting without them
with rasterio.open('raster_with_overviews.tif') as src:
    data = src.read(1)
    profile = src.profile.copy()

# Write new file without overviews
with rasterio.open('raster_no_overviews.tif', 'w', **profile) as dst:
    dst.write(data, 1)
```