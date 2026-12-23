# Resampling

## Basic Resampling

```python
import rasterio
from rasterio.warp import (
    calculate_default_transform,
    reproject,
    Resampling
)

# Resample to new resolution
with rasterio.open('input.tif') as src:
    # Calculate new transform
    transform, width, height = calculate_default_transform(
        src.crs,
        src.crs,
        src.width,
        src.height,
        src.bounds,
        resolution=30  # Target resolution in meters
    )
    
    # Create output profile
    kwargs = src.profile.copy()
    kwargs.update(
        width=width,
        height=height,
        transform=transform
    )
    
    # Resample each band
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

## Resampling Methods

```python
from rasterio.warp import Resampling

# Nearest Neighbor - for categorical data (land cover)
Resampling.nearest

# Bilinear - for continuous data (temperature, elevation)
Resampling.bilinear

# Cubic - smoother results for continuous data
Resampling.cubic

# Lanczos - high quality, smoothest (slower)
Resampling.lanczos

# Average - for DEM/elevation (preserves volume)
Resampling.average

# Mode - for ordinal data
Resampling.mode
```

## Target Size Resampling

```python
# Resample to specific dimensions
with rasterio.open('input.tif') as src:
    target_width = 500
    target_height = 500
    
    transform, _, _ = calculate_default_transform(
        src.crs,
        src.crs,
        src.width,
        src.height,
        src.bounds,
        dst_width=target_width,
        dst_height=target_height
    )
    
    kwargs = src.profile.copy()
    kwargs.update(width=target_width, height=target_height, transform=transform)
    
    with rasterio.open('resampled.tif', 'w', **kwargs) as dst:
        for i in range(1, src.count + 1):
            reproject(...)
```

## Upscaling vs Downscaling

```python
# Downscaling (higher resolution -> lower)
# Use: bilinear, cubic, average
transform, width, height = calculate_default_transform(
    src.crs, src.crs, src.width, src.height, src.bounds, resolution=90
)

# Upscaling (lower resolution -> higher)
# Use: bilinear, cubic, lanczos
transform, width, height = calculate_default_transform(
    src.crs, src.crs, src.width, src.height, src.bounds, resolution=5
)
```

## NoData Handling

```python
# Preserve nodata after resampling
with rasterio.open('input.tif') as src:
    nodata = src.nodata
    
    transform, width, height = calculate_default_transform(...)
    kwargs = src.profile.copy()
    kwargs.update(nodata=nodata, width=width, height=height, transform=transform)
    
    # Nodata will be preserved in reproject
```