# CLI Tools

Rasterio includes command-line tools under the `rio` command.

## Installation Check

```bash
rio --version
```

## Rio Info

Get information about a raster file:

```bash
# Basic info
rio info raster.tif

# JSON output
rio info raster.tif --json

# Detailed info
rio info raster.tif --indent 2
```

Output includes:
- driver
- size (width, height)
- count (bands)
- dtype
- nodata
- crs
- bounds
- transform

## Rio Clip

Clip raster by bounding box orgeojson:

```bash
# Clip by bounds
rio clip input.tif --bounds 500000 4000000 501000 4001000 -o clipped.tif

# Clip by geojson
rio clip input.tif boundary.geojson -o clipped.tif
```

## Rio Mash

Create a mosaic from multiple files:

```bash
# Create VRT mosaic
rio mash scene1.tif scene2.tif scene3.tif -o mosaic.vrt

# With bounds
rio mash scene*.tif --bounds -122 45 -121 46 -o mosaic.vrt
```

## Rio Stack

Stack bands from multiple files:

```bash
# Stack bands
rio stack band4.tif band5.tif band3.tif -o stacked.tif

# Stack and assign names
rio stack band4.tif band5.tif band3.tif -o stacked.tif --names red green blue
```

## Rio Warp

Reproject raster:

```bash
# To Web Mercator
rio warp input.tif --dst-crs EPSG:3857 -o output.tif

# To specific resolution
rio warp input.tif --dst-crs EPSG:32618 --resolution 30 -o output.tif

# Using resampling method
rio warp input.tif --resampling bilinear -o output.tif
```

Resampling options: `nearest`, `bilinear`, `cubic`, `lanczos`, `average`, `mode`

## Rio Calc

Calculate raster expressions:

```bash
# Band arithmetic
rio calc "(band1 - band2) / (band1 + band2)" input.tif -o ndvi.tif

# Multiple operations
rio calc "a * 2 + 100" input.tif -o output.tif
```

## Rio Transform

Transform coordinates:

```bash
# Pixel to world
echo "100 100" | rio transform input.tif

# World to pixel
echo "500000 4000000" | rio transform input.tif --pixel

# Multiple coords
cat coords.txt | rio transform input.tif
```

## Rio Gen

Generate test rasters:

```bash
# Generate random raster
rio gen 100 100 -o random.tif

# With specific properties
rio gen 100 100 --nodata 0 --dtype uint8 --crs EPSG:32618 -o output.tif
```

## Rio Rasterize

Rasterize vectors:

```bash
# Rasterize polygon
rio rasterize boundary.geojson -o raster.tif

# With resolution
rio rasterize boundary.geojson --resolution 30 -o raster.tif

# Withnodata value
rio rasterize boundary.geojson --nodata -9999 -o raster.tif
```

## Rio Shapes

Vectorize raster to polygons:

```python
# Basic vectorization
rio shapes input.tif --bidx 1 -o output.geojson

# Connected components
rio shapes input.tif --connected -o output.geojson
```

## Quick Reference

| Command | Description |
|---------|-------------|
| `rio info` | Get raster info |
| `rio clip` | Clip raster |
| `rio mash` | Create mosaic |
| `rio stack` | Stack bands |
| `rio warp` | Reproject |
| `rio calc` | Calculate |
| `rio transform` | Coord transform |
| `rio shapes` | Vectorize |