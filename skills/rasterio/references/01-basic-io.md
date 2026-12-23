# Raster I/O - Reading and Writing Rasters

## Opening a Dataset

```python
import rasterio

# Read mode (default)
with rasterio.open('raster.tif', 'r') as src:
    pass

# Write mode
with rasterio.open('new_raster.tif', 'w') as src:
    pass

# Read-write mode
with rasterio.open('raster.tif', 'r+') as src:
    pass
```

## Dataset Attributes

```python
with rasterio.open('raster.tif') as src:
    # Basic properties
    print(f"Driver: {src.driver}")
    print(f"Size: {src.width} x {src.height}")
    print(f"Bands: {src.count}")
    print(f"Data type: {src.dtypes[0]}")

    # Georeferencing
    print(f"CRS: {src.crs}")
    print(f"Bounds: {src.bounds}")
    print(f"Transform: {src.transform}")

    # Nodata
    print(f"Nodata value: {src.nodata}")
```

## Reading Raster Data

```python
import rasterio

# Read single band
with rasterio.open('raster.tif') as src:
    band1 = src.read(1)  # Returns numpy array

# Read all bands
with rasterio.open('raster.tif') as src:
    all_bands = src.read()  # Shape: (bands, height, width)

# Read specific window
from rasterio.windows import Window
with rasterio.open('raster.tif') as src:
    window = Window(0, 0, 50, 50)
    data = src.read(1, window=window)
```

## Writing Raster Data

```python
import numpy as np
import rasterio
from rasterio.transform import from_origin

# Create new raster
data = np.random.randint(0, 255, (100, 100), dtype=np.uint8)

profile = {
    'driver': 'GTiff',
    'height': 100,
    'width': 100,
    'count': 1,
    'dtype': np.uint8,
    'crs': 'EPSG:32618',
    'transform': from_origin(500000, 4000000, 10, 10),
    'nodata': 0
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1)
```

## Multi-band Rasters

```python
# Read multi-band raster
with rasterio.open('landsat.tif') as src:
    red = src.read(1)
    nir = src.read(2)
    swir = src.read(3)

# Write multi-band raster
import numpy as np
band1 = np.random.randint(0, 255, (100, 100), dtype=np.uint8)
band2 = np.random.randint(0, 255, (100, 100), dtype=np.uint8)
band3 = np.random.randint(0, 255, (100, 100), dtype=np.uint8)

profile = {
    'driver': 'GTiff',
    'height': 100,
    'width': 100,
    'count': 3,
    'dtype': np.uint8,
    'crs': 'EPSG:32618',
    'transform': from_origin(500000, 4000000, 10, 10)
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(band1, 1)
    dst.write(band2, 2)
    dst.write(band3, 3)
```

## Profile Management

```python
# Copy and modify profile
with rasterio.open('raster.tif') as src:
    profile = src.profile.copy()
    profile.update(
        compress='lzw',
        dtype=rasterio.uint16,
        nodata=-9999
    )

    with rasterio.open('compressed.tif', 'w', **profile) as dst:
        dst.write(src.read(1).astype(np.uint16), 1)
```

## Supported Formats

Rasterio supports 200+ formats via GDAL:
- GeoTIFF (GTiff)
- JPEG
- PNG
- ERDAS Imagine (HFA)
- PCI Geomatics
- ESRI ArcInfo

```python
# Check if format is supported
rasterio.drivers.driver_count()  # Number of drivers

# List supported drivers
import rasterio
print(rasterio.drivers.driver_count())
```
