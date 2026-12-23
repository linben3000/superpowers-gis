# Merge and Mosaic

## Basic Merge

```python
import rasterio
import rasterio.merge

# Merge multiple rasters
files = ['scene1.tif', 'scene2.tif', 'scene3.tif']
output, transform = rasterio.merge.merge(files)

# Create output metadata
with rasterio.open(files[0]) as src:
    meta = src.meta.copy()
    meta.update(
        height=output.shape[1],
        width=output.shape[2],
        transform=transform
    )

    with rasterio.open('mosaic.tif', 'w', **meta) as dst:
        dst.write(output)
```

## Advanced Merge Options

```python
import rasterio.merge
import numpy as np

# Merge with nodata handling
output, transform = rasterio.merge.merge(
    files,
    nodata=0  # Use 0 as nodata value
)

# Merge with bounds限定
output, transform = rasterio.merge.merge(
    files,
    bounds=(-122, 45, -121, 46)  # (minx, miny, maxx, maxy)
)

# Merge with precision
output, transform = rasterio.merge.merge(
    files,
    precision=8  # Decimal places for coordinates
)
```

## Virtual Mosaic

```python
# Create VRT (Virtual Raster) for on-the-fly mosaic
import subprocess

subprocess.run([
    'rio', 'buildvrt',
    'input1.tif', 'input2.tif', 'input3.tif',
    '-o', 'mosaic.vrt'
])

# Open VRT like regular raster
with rasterio.open('mosaic.vrt') as src:
    data = src.read(1)
```

## Source Priority Merge

```python
# For overlapping areas, specify priority
# (higher index = higher priority)
files = ['base.tif', 'overlay.tif']

# Merge with custom function
def custom_merge(old_data, new_data, old_nodata, new_nodata):
    """Custom merge: prefer newer data"""
    import numpy as np
    valid = new_data != new_nodata
    old_data = np.where(valid, new_data, old_data)
    return old_data

output, transform = rasterio.merge.merge(files, merge_func=custom_merge)
```

## Bounds and Resolution

```python
# Get merged bounds without creating output
bounds = rasterio.merge.merge_bounds(files)
print(f"Bounds: {bounds}")

# Calculate output resolution
resolutions = [10, 30, 50]  # Different resolutions
for res in resolutions:
    output, transform = rasterio.merge.merge(files, resolution=res)
    print(f"Resolution {res}: {output.shape}")
```