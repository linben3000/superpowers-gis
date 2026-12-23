---
name: rasterio
description: Python library for geospatial raster data processing. Use for reading/writing GeoTIFF, CRS transformation, raster masking, mosaic merging, resampling, NumPy integration, band math, windowed I/O, overviews, and CLI tools. Handles satellite imagery, DEM, and other gridded geospatial data.
metadata:
    skill-author: AGIS Team
---

# Rasterio

Rasterio is a Python library for reading and writing geospatial raster data. It provides a Pythonic interface to GDAL, making raster data processing more intuitive and safer.

## Installation

```bash
pip install rasterio numpy scipy
```

Optional dependencies:
```bash
pip install matplotlib folium geopandas
```

## Quick Start

```python
import rasterio
import numpy as np

# Read a GeoTIFF
with rasterio.open('dem.tif') as src:
    print(f"CRS: {src.crs}")
    print(f"Bounds: {src.bounds}")
    print(f"Size: {src.width} x {src.height}")
    data = src.read(1)

# Write a new raster
with rasterio.open(
    'output.tif', 'w',
    driver='GTiff',
    height=100, width=100,
    count=1, dtype=np.uint8,
    crs='EPSG:4326',
    transform=rasterio.transform.from_origin(-122, 45, 0.01, 0.01)
) as dst:
    dst.write(data, 1)
```

## Core Concepts

### Dataset Objects

Rasterio opens files as dataset objects that mimic Python file objects:

```python
with rasterio.open('raster.tif', 'r') as src:
    # Read-only access
    band_data = src.read(1)

with rasterio.open('raster.tif', 'r+') as src:
    # Read-write access
    src.write(band_data, 1)
```

### Profile

The profile is a dictionary containing raster metadata:

```python
with rasterio.open('raster.tif') as src:
    profile = src.profile
    # {'driver': 'GTiff', 'height': 100, 'width': 100, 'count': 1, ...}

# Modify profile for writing
profile.update(
    driver='GTiff',
    compress='lzw',
    dtype=rasterio.uint8
)
```

### CRS and Transform

```python
# Coordinate Reference System
src.crs  # CRS object (e.g., CRS.from_epsg(32618))

# Affine transform (pixel to world coordinates)
src.transform  # Affine(10, 0, 500000, 0, -10, 4000000)

# Convert between pixel and world coordinates
x, y = src.xy(row, col)      # pixel -> world
row, col = src.index(x, y)    # world -> pixel
```

## Common Workflows

### 1. Reading Raster Data

```python
import rasterio

# Open and read single band
with rasterio.open('dem.tif') as src:
    band1 = src.read(1)
    print(f"Shape: {band1.shape}")
    print(f"Min: {band1.min()}, Max: {band1.max()}")

# Read all bands
with rasterio.open('multiband.tif') as src:
    all_bands = src.read()  # Shape: (bands, height, width)
```

### 2. Writing Raster Data

```python
import numpy as np
import rasterio

data = np.random.randint(0, 255, (100, 100), dtype=np.uint8)

profile = {
    'driver': 'GTiff',
    'height': 100,
    'width': 100,
    'count': 1,
    'dtype': rasterio.uint8,
    'crs': 'EPSG:32618',
    'transform': rasterio.transform.from_origin(500000, 4000000, 10, 10)
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1)
```

### 3. CRS Transformation

```python
import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling

with rasterio.open('input.tif') as src:
    transform, width, height = calculate_default_transform(
        src.crs, 'EPSG:3857', src.width, src.height, *src.bounds
    )

    kwargs = src.profile.copy()
    kwargs.update(crs='EPSG:3857', transform=transform, width=width, height=height)

    with rasterio.open('output_3857.tif', 'w', **kwargs) as dst:
        for i in range(1, src.count + 1):
            reproject(
                source=rasterio.band(src, i),
                destination=rasterio.band(dst, i),
                src_crs=src.crs,
                dst_crs='EPSG:3857',
                resampling=Resampling.bilinear
            )
```

### 4. Masking and Clipping

```python
import rasterio
import rasterio.mask
import geopandas as gpd

with rasterio.open('input.tif') as src:
    gdf = gpd.read_file('boundary.geojson')
    geom = [gdf.geometry[0].__geo_interface__]

    out_image, out_transform = rasterio.mask.mask(src, geom, crop=True)
    out_meta = src.meta.copy()
    out_meta.update(
        height=out_image.shape[1],
        width=out_image.shape[2],
        transform=out_transform
    )

    with rasterio.open('clipped.tif', 'w', **out_meta) as dst:
        dst.write(out_image)
```

### 5. Merging Rasters

```python
import rasterio
import rasterio.merge

files = ['scene1.tif', 'scene2.tif']
output, transform = rasterio.merge.merge(files)

with rasterio.open(files[0]) as src:
    meta = src.meta.copy()
    meta.update(height=output.shape[1], width=output.shape[2], transform=transform)

    with rasterio.open('mosaic.tif', 'w', **meta) as dst:
        dst.write(output)
```

### 6. NumPy Integration

```python
import rasterio
import numpy as np

with rasterio.open('multiband.tif') as src:
    nir = src.read(2).astype(float)
    red = src.read(1).astype(float)

    # Calculate NDVI
    ndvi = (nir - red) / (nir + red)

    # Handle nodata
    ndvi = np.where(np.isnan(ndvi), -9999, ndvi)

# Save NDVI
profile = src.profile.copy()
profile.update(dtype=rasterio.float32, nodata=-9999)

with rasterio.open('ndvi.tif', 'w', **profile) as dst:
    dst.write(ndvi.astype(np.float32), 1)
```

### 7. Resampling

```python
from rasterio.warp import calculate_default_transform, reproject, Resampling

with rasterio.open('input.tif') as src:
    # Resample to 30m resolution
    transform, width, height = calculate_default_transform(
        src.crs, src.crs, src.width, src.height,
        src.bounds, resolution=30
    )

    kwargs = src.profile.copy()
    kwargs.update(width=width, height=height, transform=transform)

    data = np.zeros((src.count, height, width), dtype=src.dtypes[0])

    with rasterio.open('resampled.tif', 'w', **kwargs) as dst:
        for i in range(1, src.count + 1):
            reproject(
                source=rasterio.band(src, i),
                destination=data[i-1],
                src_transform=src.transform,
                dst_transform=transform,
                resampling=Resampling.bilinear
            )
```

Resampling methods:
- `Resampling.nearest` - Nearest neighbor (categorical data)
- `Resampling.bilinear` - Bilinear (continuous data)
- `Resampling.cubic` - Cubic convolution
- `Resampling.lanczos` - Lanczos (smooth results)
- `Resampling.average` - Average (DEM)
- `Resampling.mode` - Mode

### 8. Windowed Reading

```python
from rasterio.windows import Window

with rasterio.open('large.tif') as src:
    # Read in 512x512 blocks
    for row in range(0, src.height, 512):
        for col in range(0, src.width, 512):
            window = Window(col, row, min(512, src.width - col), min(512, src.height - row))
            data = src.read(1, window=window)
            # Process data block...
```

### 9. Overviews

```python
with rasterio.open('raster.tif', 'r+') as src:
    # Build overviews (pyramid levels)
    src.build_overviews([2, 4, 8, 16], Resampling.average)

    # Update internal metadata
    src.update_tags(OVERVIEW_COUNT=src.overviews(1))
```

### 10. CLI Tools

Rasterio includes command-line tools:

```bash
# Get raster info
rio info raster.tif

# Convert projection
rio warp input.tif output.tif --dst-crs EPSG:3857

# Stack bands
rio stack band4.tif band5.tif band3.tif -o stacked.tif

# Create virtual raster
rio buildvrt input_files.tif -o mosaic.vrt
```

## Detailed Documentation

- **[Raster I/O](references/01-basic-io.md)** - Reading and writing rasters
- **[CRS & Transform](references/02-crs-transform.md)** - Coordinate systems and transformations
- **[Masking & Clip](references/03-masking-clip.md)** - Clipping and masking rasters
- **[Merge & Mosaic](references/04-merge-mosaic.md)** - Merging multiple rasters
- **[Resampling](references/05-resampling.md)** - Resolution and resampling
- **[NumPy Integration](references/06-numpy-integration.md)** - NumPy array operations
- **[Band Math](references/07-band-math.md)** - Multi-band calculations
- **[Windowed I/O](references/08-windowed-io.md)** - Large raster processing
- **[Overviews](references/09-overviews.md)** - Building pyramids
- **[CLI Tools](references/10-cli-tools.md)** - Command line usage

## Best Practices

1. **Always use context managers** (`with` statement) to ensure files are properly closed
2. **Check CRS before operations** - reproject if needed for accurate analysis
3. **Use appropriate data types** - uint8 for 0-255, uint16 for larger values, float32 for calculations
4. **Handle nodata values** - check `src.nodata` and handle in calculations
5. **Profile before writing** - copy and modify profile to ensure metadata is correct
6. **Use compression** - LZW or DEFLATE for large outputs

## Performance Tips

1. **Windowed reading** for large rasters - process in chunks
2. **Overview/pyramids** for faster display at reduced resolutions
3. **NumPy vectorized operations** instead of loops
4. **Compression** reduces file size but increases write time
