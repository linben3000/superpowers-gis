# Band Math

## NDVI Calculation

```python
import rasterio
import numpy as np

# NDVI = (NIR - Red) / (NIR + Red)
with rasterio.open('landsat.tif') as src:
    nir = src.read(2).astype(float)  # Band 2 - NIR
    red = src.read(1).astype(float)  # Band 1 - Red
    
    # Calculate NDVI
    ndvi = (nir - red) / (nir + red)
    
    # Handle division by zero
    ndvi = np.where(nir + red == 0, -2.0, ndvi)
    
    # Save
    profile = src.profile.copy()
    profile.update(
        count=1,
        dtype=rasterio.float32,
        nodata=-2.0
    )
    
    with rasterio.open('ndvi.tif', 'w', **profile) as dst:
        dst.write(ndvi.astype(np.float32), 1)
```

## Other Vegetation Indices

```python
# NDWI (Normalized Difference Water Index) = (Green - NIR) / (Green + NIR)
green = src.read(1).astype(float)
nir = src.read(2).astype(float)
ndwi = (green - nir) / (green + nir)

# NDBI (Normalized Difference Built-up Index) = (SWIR - NIR) / (SWIR + NIR)
swir = src.read(3).astype(float)
ndbi = (swir - nir) / (swir + nir)

# EVI (Enhanced Vegetation Index) = 2.5 * (NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1)
blue = src.read(4).astype(float)
evi = 2.5 * (nir - red) / (nir + 6*red - 7.5*blue + 1)
```

## Conditional Operations

```python
import numpy as np

# Reclassify values
# Example: Classify elevation into categories
data = src.read(1).astype(float)

# Method 1: np.where
classified = np.where(data < 500, 1,          # Low
                np.where(data < 1000, 2,     # Medium
                np.where(data < 1500, 3, 4))) # High / Very High

# Method 2: np.select (faster for many conditions)
conditions = [data < 500, data < 1000, data < 1500]
choices = [1, 2, 3]
classified = np.select(conditions, choices, default=4)

# Method 3: np.digitize (for continuous bins)
bins = [500, 1000, 1500, 2000]
classified = np.digitize(data, bins)
```

## Mathematical Operations

```python
import numpy as np

# Basic math
result = np.sin(data)
result = np.cos(data)
result = np.exp(data)
result = np.log(data + 1)

# Clip values
result = np.clip(data, 0, 255)

# Round values
result = np.round(data, 2)

# Power and roots
result = np.power(data, 2)
result = np.sqrt(data)
```

## Masking based on Conditions

```python
# Create mask from condition
mask = (data > 100) & (data < 1000)

# Apply mask
masked_data = np.where(mask, data, nodata)

# Multiple conditions
mask = (band1 > threshold1) & (band2 < threshold2)
```

## Multi-band Operations

```python
# Stack bands and calculate
with rasterio.open('multiband.tif') as src:
    bands = src.read()  # Shape: (3, height, width)
    
    # Calculate per-pixel
    result = np.mean(bands, axis=0)  # Mean of all bands
    result = np.max(bands, axis=0)    # Max
    result = np.min(bands, axis=0)    # Min
    
    # Standard deviation across bands
    result = np.std(bands, axis=0)
```