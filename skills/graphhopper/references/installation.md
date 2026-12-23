# GraphHopper Installation Guide

Complete guide to installing and configuring GraphHopper.

## System Requirements

- **Java**: JDK 17 or higher
- **Memory**: 2GB minimum, 8GB recommended for large maps
- **Disk**: Depends on map size (Germany: ~2GB, Europe: ~15GB, World: ~70GB)

---

## Quick Installation

### Step 1: Download GraphHopper

```bash
# Download the web service JAR
wget https://repo1.maven.org/maven2/com/graphhopper/graphhopper-web/11.0/graphhopper-web-11.0.jar
```

### Step 2: Download Map Data

```bash
# Download OpenStreetMap data for your region
# Germany
wget http://download.geofabrik.de/europe/germany/berlin-latest.osm.pbf

# Or use a smaller region
wget http://download.geofabrik.de/europe/germany/berlin-latest.osm.pbf
```

**Data Sources:**
- [Geofabrik Downloads](https://download.geofabrik.de/) - Regional extracts
- [Planet OSM](https://planet.openstreetmap.org/) - Full world dump

### Step 3: Start Server

```bash
java -D"dw.graphhopper.datareader.file=berlin-latest.osm.pbf" -jar graphhopper-web-11.0.jar server config-example.yml
```

Wait for the message: `Started H2 server ...` and `Started GraphHopperServer`

### Step 4: Access Maps UI

Open browser: [http://localhost:8989/](http://localhost:8989/)

---

## Configuration

### Default Configuration File

Download the example config:

```bash
wget https://raw.githubusercontent.com/graphhopper/graphhopper/11.x/config-example.yml
```

### Key Configuration Options

```yaml
# graphhopper.yml
graphhopper:
  # Location for the graph storage
  datareader.file: ./berlin-latest.osm.pbf
  graph.location: ./graph-cache
  import.osm.ignored_and_verify_notes: false
  
  # Disable elevation if not needed (saves memory)
  elevation: false
  
  # Ch router settings
  prepare.ch.routing Profiles:
    - name: car
      vehicle: car
      weighting: fastest
    - name: foot
      vehicle: foot
      weighting: fastest
      
  # Routing profiles
  routing:
    defaultinstructions: true
```

### Enable Elevation

```yaml
graphhopper:
  elevation: true
  srtm: true  # Requires SRTM data download
```

Download SRTM data:
```bash
mkdir -p ./srtm
wget https://cgiar-csi.s3.amazonaws.com/SRTM_V41/Tiff/srtm_39_03.zip
unzip srtm_39_03.zip -d ./srtm
```

---

## Docker Installation

### Basic Docker Run

```bash
docker run -p 8989:8989 \
  -v $(pwd)/data:/data \
  israelhikingmap/graphhopper
```

### Custom Map Data

```bash
docker run -p 8989:8989 \
  -v $(pwd)/my-map.osm.pbf:/graphhopper/berlin.osm.pbf \
  -e "GH_IMPORT=berlin.osm.pbf" \
  israelhikingmap/graphhopper
```

### Docker Compose

```yaml
version: '3'
services:
  graphhopper:
    image: israelhikingmap/graphhopper
    ports:
      - "8989:8989"
    volumes:
      - ./data:/data
      - ./config.yml:/graphhopper/config.yml
    environment:
      - GH_IMPORT=map.osm.pbf
```

---

## Performance Tuning

### Memory Settings

```bash
# Increase heap size for large maps
java -Xmx8g -Xms4g \
  -D"dw.graphhopper.datareader.file=map.osm.pbf" \
  -jar graphhopper-web-11.0.jar server config.yml
```

### Disable Speed Mode (CH)

For custom models, disable Contraction Hierarchies:

```yaml
graphhopper:
  prepare.ch.routing_profiles: []
```

Note: This makes routing slower but allows per-request custom models.

### Enable Hybrid Mode

```yaml
graphhopper:
  prepare.lm.routing_profiles:
    - name: car
      vehicle: car
```

---

## Custom Profiles

### Add a New Profile

```yaml
graphhopper:
  profiles:
    - name: car
      vehicle: car
      weighting: fastest
    - name: mybike
      vehicle: bike
      weighting: fastest
      custom_model:
        speed:
          max_speed:50: "0.5"
```

### Vehicle Types

| Vehicle | Description |
|---------|-------------|
| `car` | Standard car |
| `bike` | Bicycle |
| `racingbike` | Road bike |
| `mtb` | Mountain bike |
| `foot` | Walking |
| `hike` | Hiking |
| `truck` | Truck |
| `bus` | Bus |
| `scooter` | Scooter |
| `horse` | Horseback riding |

### Weighting Options

| Weighting | Description |
|-----------|-------------|
| `fastest` | Minimize time |
| `shortest` | Minimize distance |
| `both` | Balance time and distance |
| `curvature` | Prefer curved roads (for cycling) |
| `custom` | Use custom model |

---

## Troubleshooting

### "Connection refused"

Check if server is running:
```bash
curl http://localhost:8989/info
```

### "Out of memory"

Increase JVM heap:
```bash
java -Xmx4g -Xms2g -jar graphhopper-web-11.0.jar
```

### Slow import

Check disk I/O and memory. For world maps, expect 30-60 minutes.

### "Profile not found"

Ensure profile is defined in config.yml:
```yaml
graphhopper:
  profiles:
    - name: car
      vehicle: car
```

---

## Production Deployment

### Systemd Service

```ini
[Unit]
Description=GraphHopper
After=network.target

[Service]
Type=simple
User=graphhopper
WorkingDirectory=/opt/graphhopper
ExecStart=/usr/bin/java -Xmx4g -Xms2g -jar graphhopper-web-11.0.jar server /opt/graphhopper/config.yml
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Reverse Proxy (Nginx)

```nginx
server {
    listen 80;
    server_name graphhopper.example.com;

    location / {
        proxy_pass http://127.0.0.1:8989;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## Updating GraphHopper

1. Stop the server
2. Download new JAR version
3. Restart server (graph cache can be reused)

```bash
systemctl stop graphhopper
wget https://repo1.maven.org/maven2/com/graphhopper/graphhopper-web/11.1/graphhopper-web-11.1.jar
systemctl start graphhopper
```
