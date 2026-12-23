# NumPy Integration

## Basic Array Operations

```python
import rasterio
import numpy as np

# Read as NumPy array
with rasterio.open('raster.tif') as src:
    data = src.read(1)  # 2D array
    print(f"Shape: {data.shape}")  # (height, width)
    print(f"Dtype: {data.dtype}")

# Read all bands
with rasterio.open('multiband.tif') as src:
    data = src.read()  # 3D array
    print(f"Shape: {data.shape}")  # (bands, height, width)
```

## Array Statistics

```python
import numpy as np

with rasterio.open('raster.tif') as src:
    data = src.read(1)

# Basic statistics
mean = np.mean(data)
std = np.std(data)
min_val = np.min(data)
max_val = np.max(data)

# With nodata handling
nodata = src.nodata
valid_data = data[data != nodata]
mean_valid = np.mean(valid_data)
std_valid = np.std(valid_data)

# Percentiles
p25 = np.percentile(data, 25)
p50 = np.percentile(data, 50)
p75 = np.percentile(data, 75)
```

## Array Indexing

```python
# Slice by row/col
subset = data[10:50, 20:60]

# Boolean indexing
high_values = data[data > 100]
rows, cols = np.where(data > 100)  # Get indices

# Fancy indexing
.selected_rows = data[[10, 20, 30], :]  # Multiple rows
```

## Array Manipulation

```python
import numpy as np

# Reshape
flat = data.flatten()
reshaped = flat.reshape((100, 100))

# Stack
band1 = src.read(1)
band2 = src.read(2)
stacked = np.stack([band1, band2], axis=0)

# Transpose
transposed = np.transpose(data, (1, 0))

# Concatenate
combined = np.concatenate([band1, band2], axis=0)
```

## Array to Raster

```python
import numpy as np
import rasterio
from rasterio.transform import from_origin

# Save NumPy array as raster
data = np.random.randint(0, 255, (100, 100), dtype=np.uint8)

profile = {
    'driver': 'GTiff',
    'height': 100,
    'width': 100,
    'count': 1,
    'dtype': np.uint8,
    'crs': 'EPSG:32618',
    'transform': from_origin(500000, 4000000, 10, 10)
}

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1)
```

## Type Conversion

```python
# Convert data types
uint8_data = data.astype(np.uint8)
uint16_data = data.astype(np.uint16)
float32_data = data.astype(np.float32)
float64_data = data.astype(np.float64)

# Save as different type
profile = src.profile.copy()
profile.update(dtype=rasterio.float32)

with rasterio.open('output_float.tif', 'w', **profile) as dst:
    dst.write(float32_data, 1)
```

## Vectorized Operations

```python
import numpy as np

# Element-wise operations
result = data * 2 + 100
result = np.sqrt(data)
result = np.log(data + 1)

# Multiple arrays
band1 = src.read(1)
band2 = src.read(2)
result = band1 + band2
result = band1 - band2
result = band1 * band2
result = band1 / (band2 + 1)
```