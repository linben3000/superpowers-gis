---
name: osm-download
description: |
  Download OpenStreetMap (OSM) data from Geofabrik download server. Use this skill whenever the user needs:
  - Download OSM/PBF map data files
  - Get map data for specific countries, regions, or cities
  - Download China provinces or Asia regions
  - Find OSM data download links
  - Download shape files (.shp.zip) for GIS software
  - Get historical OSM data snapshots
  - Download data for GraphHopper or other routing engines
  
  Keywords: OSM, PBF, Geofabrik, 地图下载, OpenStreetMap, 下载地图数据, 中国地图, 省区数据
---

# OSM Data Download Skill

Download OpenStreetMap data from [Geofabrik Download Server](http://download.geofabrik.de/).

## Quick Download

### Download Full Map (Example)

```bash
# Download complete map
wget http://download.geofabrik.de/asia/china-latest.osm.pbf
```

### Download Script

```python
import requests
import os

def download_osm(region, output_dir=".", format="osm.pbf"):
    """
    Download OSM data from Geofabrik
    region: e.g., 'asia/china', 'europe/germany', 'asia/china/beijing'
    format: 'osm.pbf' or 'shp.zip'
    """
    base_url = "http://download.geofabrik.de"
    filename = f"{region}-latest.{format}"
    url = f"{base_url}/{filename}"
    
    output_path = os.path.join(output_dir, filename)
    
    print(f"Downloading: {url}")
    print(f"Saving to: {output_path}")
    
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    print(f"File size: {total_size / 1024 / 1024:.1f} MB")
    
    downloaded = 0
    with open(output_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    pct = downloaded / total_size * 100
                    print(f"\rProgress: {pct:.1f}%", end='', flush=True)
    
    print(f"\nDownload complete: {output_path}")
    return output_path
```

## Available Regions

### Continent Level

| Continent | URL Suffix | File Size |
|-----------|-----------|-----------|
| Africa | africa | ~7 GB |
| Antarctica | antarctica | ~30 MB |
| Asia | asia | ~15 GB |
| Australia/Oceania | australia-oceania | ~1.4 GB |
| Central America | central-america | ~730 MB |
| Europe | europe | ~32 GB |
| North America | north-america | ~18 GB |
| South America | south-america | ~3.6 GB |

### China Regions

| Province | URL | Size |
|----------|-----|------|
| 全国 | asia/china | 1.4 GB |
| 北京 | asia/china/beijing | 34 MB |
| 上海 | asia/china/shanghai | 24 MB |
| 广东(含港澳) | asia/china/guangdong | 154 MB |
| 江苏 | asia/china/jiangsu | 71 MB |
| 四川 | asia/china/sichuan | 97 MB |
| 山东 | asia/china/shandong | 65 MB |
| 浙江 | asia/china/zhejiang | 83 MB |
| 湖北 | asia/china/hubei | 49 MB |
| 陕西 | asia/china/shaanxi | 67 MB |
| 河南 | asia/china/henan | 43 MB |
| 河北(含京津) | asia/china/hebei | 98 MB |
| 福建 | asia/china/fujian | 39 MB |
| 安徽 | asia/china/anhui | 39 MB |
| 湖南 | asia/china/hunan | 45 MB |
| 江西 | asia/china/jiangxi | 45 MB |

### Asia Countries

| Country | URL | Size |
|---------|-----|------|
| Japan | asia/japan | 2.2 GB |
| India | asia/india | 1.6 GB |
| Indonesia | asia/indonesia | 1.6 GB |
| Thailand | asia/thailand | 304 MB |
| Vietnam | asia/vietnam | 306 MB |
| Philippines | asia/philippines | 566 MB |
| Malaysia/Singapore | asia/malaysia-singapore-brunei | 232 MB |
| South Korea | asia/south-korea | 260 MB |
| Taiwan | asia/taiwan | 307 MB |
| Mongolia | asia/mongolia | 57 MB |

### Europe

| Country | URL | Size |
|---------|-----|------|
| Germany | europe/germany | 2.1 GB |
| France | europe/france | 2.1 GB |
| UK | europe/great-britain | 1.0 GB |
| Italy | europe/italy | 770 MB |
| Spain | europe/spain | 760 MB |
| Poland | europe/poland | 480 MB |
| Netherlands | europe/netherlands | 140 MB |

## Common Use Cases

### Download for GraphHopper

```bash
# Download region data for routing
wget http://download.geofabrik.de/asia/china-latest.osm.pbf

# Start GraphHopper with downloaded data
java -D"dw.graphhopper.datareader.file=china-latest.osm.pbf" \
  -jar graphhopper-web-11.0.jar server config.yml
```

### Download for QGIS

```bash
# Download shape files for direct QGIS import
wget http://download.geofabrik.de/europe/germany-latest-free.shp.zip
# Then open in QGIS via Layer > Add Layer > Add Vector Layer
```

### Download Specific Province

```python
import requests

def download_china_province(province, output_dir="."):
    """Download specific China province OSM data"""
    province_map = {
        "beijing": "beijing",
        "shanghai": "shanghai", 
        "guangdong": "guangdong",
        "jiangsu": "jiangsu",
        "sichuan": "sichuan",
        "zhejiang": "zhejiang",
        "shandong": "shandong",
        "hubei": "hubei",
        "henan": "henan",
        "shaanxi": "shaanxi",
        "fujian": "fujian",
        "anhui": "anhui",
        "hunan": "hunan",
        "hebei": "hebei",
        "chongqing": "chongqing",
        "yunnan": "yunnan",
        "guangxi": "guangxi",
        "shanxi": "shanxi",
        "jilin": "jilin",
        "liaoning": "liaoning",
        "jiangxi": "jiangxi",
        "hainan": "hainan",
        "tianjin": "tianjin",
        "xinjiang": "xinjiang",
        "gansu": "gansu",
        "qinghai": "qinghai",
        "neimenggu": "inner-mongolia",
        "ningxia": "ningxia",
        "guizhou": "guizhou",
        "tibet": "tibet",
        "heilongjiang": "heilongjiang",
    }
    
    if province.lower() not in province_map:
        print(f"Unknown province: {province}")
        print(f"Available: {list(province_map.keys())}")
        return None
    
    region = f"asia/china/{province_map[province.lower()]}"
    url = f"http://download.geofabrik.de/{region}-latest.osm.pbf"
    
    print(f"Downloading {province} from {url}")
    # ... download logic
    return url
```

## File Formats

| Format | Extension | Use Case |
|--------|-----------|----------|
| Protocol Buffer Binary | .osm.pbf | GraphHopper, OSM tools, osm2pgsql |
| Shape files | .shp.zip | QGIS, ArcGIS, GDAL |
| Poly file | .poly | Clipping boundaries |
| Update files | .osc.gz | Incremental updates |

## Verify Download

```bash
# Check file size
ls -lh *.osm.pbf

# Verify with osmium (if installed)
osmium fileinfo your-file.osm.pbf

# Check with GDAL
ogrinfo your-file.shp.zip
```

## Historical Data

Geofabrik also provides historical snapshots:
```bash
# Download specific date
wget http://download.geofabrik.de/asia/china-2024-01-01.osm.pbf
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Slow download | Use a region-specific file instead of continent |
| File corrupted | Download again or check MD5 checksum |
| Need different region | Check full list at download.geofabrik.de |
| Updates needed | Use .osc.gz files with Osmosis |
