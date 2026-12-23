# Masking and Clipping

## Clipping with Vector Geometry

```python
import rasterio
import rasterio.mask
import geopandas as gpd
import numpy as np

# Method 1: Using GeoDataFrame
with rasterio.open('raster.tif') as src:
    gdf = gpd.read_file('boundary.geojson')
    geom = [gdf.geometry[0].__geo_interface__]
    
    # Crop to geometry
    out_image, out_transform = rasterio.mask.mask(src, geom, crop=True)
    
    # Update metadata
    out_meta = src.meta.copy()
    out_meta.update(
        height=out_image.shape[1],
        width=out_image.shape[2],
        transform=out_transform
    )
    
    with rasterio.open('clipped.tif', 'w', **out_meta) as dst:
        dst.write(out_image)

# Method 2: Invert mask (get outside area)
with rasterio.open('raster.tif') as src:
    gdf = gpd.read_file('boundary.geojson')
    geom = [gdf.geometry[0].__geo_interface__]
    
    out_image, out_transform = rasterio.mask.mask(src, geom, invert=True)
```

## Nodata Masking

```python
# Create mask from nodata value
with rasterio.open('raster.tif') as src:
    nodata = src.nodata
    data = src.read(1)
    
    # Create boolean mask (True = valid)
    valid_mask = (data != nodata)
    
    # Apply mask
    valid_data = np.where(valid_mask, data, np.nan)
```

## Extracting Shapes from Raster

```python
import rasterio
import rasterio.features
import rasterio.warp

# Extract valid data shapes
with rasterio.open('raster.tif') as src:
    # Get mask
    mask = src.dataset_mask()
    
    # Extract shapes
    for geom, val in rasterio.features.shapes(mask, transform=src.transform):
        if val > 0:  # Valid data
            print(geom)  # GeoJSON polygon
```

## Polygonize Raster

```python
import rasterio
import rasterio.features
import geopandas as gpd

with rasterio.open('raster.tif') as src:
    data = src.read(1)
    
    # Polygonize
    shapes = list(rasterio.features.shapes(data, transform=src.transform))
    
    # Create GeoDataFrame
    gdf = gpd.GeoDataFrame.from_features([
        {'properties': {'value': v}, 'geometry': g} 
        for g, v in shapes
    ])
    gdf.crs = src.crs
    gdf.to_file('output.geojson', driver='GeoJSON')
```