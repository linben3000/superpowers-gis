# Windowed I/O

## Window Basics

```python
from rasterio.windows import Window

# Create window (col_off, row_off, width, height)
window = Window(0, 0, 100, 100)

# Read with window
with rasterio.open('raster.tif') as src:
    data = src.read(1, window=window)
    print(f"Shape: {data.shape}")  # (100, 100)
```

## Iterating Over Windows

```python
from rasterio.windows import Window

with rasterio.open('large_raster.tif') as src:
    # Process in 512x512 blocks
    block_size = 512
    
    for row in range(0, src.height, block_size):
        for col in range(0, src.width, block_size):
            # Calculate window dimensions
            width = min(block_size, src.width - col)
            height = min(block_size, src.height - row)
            
            window = Window(col, row, width, height)
            data = src.read(1, window=window)
            
            # Process data block...
            print(f"Window ({row},{col}): {data.shape}")
```

## Window Properties

```python
from rasterio.windows import Window

window = Window(10, 20, 100, 100)

# Properties
print(f"col_off: {window.col_off}")  # 10
print(f"row_off: {window.row_off}")  # 20
print(f"width: {window.width}")      # 100
print(f"height: {window.height}")    # 100

# Slice to (row, col)
print(f"row_range: {window.row_range}")   # slice(20, 120)
print(f"col_range: {window.col_range}") # slice(10, 110)
```

## Window Intersection

```python
from rasterio.windows import Window

w1 = Window(0, 0, 100, 100)
w2 = Window(50, 50, 100, 100)

# Intersection
intersection = w1.intersection(w2)
print(f"Intersection: {intersection}")  # Window(50, 50, 50, 50)

# Check if windows intersect
if w1.intersects(w2):
    print("Windows intersect")
```

## Writing with Windows

```python
import numpy as np
from rasterio.windows import Window

# Read a window
with rasterio.open('input.tif') as src:
    window = Window(0, 0, 100, 100)
    data = src.read(1, window=window)

# Write to specific window
profile = src.profile.copy()

with rasterio.open('output.tif', 'w', **profile) as dst:
    dst.write(data, 1, window=window)
```

## Window from Bounds

```python
from rasterio.windows import Window, from_bounds

with rasterio.open('raster.tif') as src:
    # Create window from bounds (in world coords)
    window = from_bounds(
        minx=500000, miny=4000000,
        maxx=501000, maxy=4001000,
        transform=src.transform
    )
    
    data = src.read(1, window=window)
```

## Practical: Process Large Raster

```python
import numpy as np
from rasterio.windows import Window

def process_large_raster(input_path, output_path, block_size=512):
    """Process large raster in blocks"""
    
    with rasterio.open(input_path) as src:
        profile = src.profile.copy()
        
        with rasterio.open(output_path, 'w', **profile) as dst:
            for row in range(0, src.height, block_size):
                for col in range(0, src.width, block_size):
                    width = min(block_size, src.width - col)
                    height = min(block_size, src.height - row)
                    
                    window = Window(col, row, width, height)
                    data = src.read(1, window=window)
                    
                    # Process data (e.g., apply filter)
                    processed = data * 2  # Example operation
                    
                    # Write back
                    dst.write(processed, 1, window=window)
```

## Parallel Processing

```python
# Process windows in parallel with multiprocessing
from multiprocessing import Pool

def process_window(args):
    window, data = args
    # Process each window independently
    return data * 2

# Create list of windows and data
windows_data = []
for row in range(0, src.height, block_size):
    for col in range(0, src.width, block_size):
        window = Window(col, row, block_size, block_size)
        data = src.read(1, window=window)
        windows_data.append((window, data))

# Process in parallel
with Pool(4) as pool:
    results = pool.map(process_window, windows_data)
```