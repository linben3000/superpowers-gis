# GeoServer Installation Guide

Detailed guide for installing and configuring GeoServer for OpenMapTiles.

## System Requirements

- **Java**: JDK 11 or higher (JDK 17 recommended)
- **Memory**: 4GB minimum, 8GB+ for production
- **Disk**: Depends on data size (10GB+ recommended)

---

## Installation Methods

### Method 1: WAR File (Tomcat)

```bash
# 1. Download WAR file
wget https://build.geoserver.org/geoserver/2.26.x/geoserver.war

# 2. Deploy to Tomcat
cp geoserver.war /path/to/tomcat/webapps/

# 3. Access at http://localhost:8080/geoserver
```

### Method 2: Standalone

```bash
# 1. Download standalone distribution
wget https://build.geoserver.org/geoserver/2.26.x/geoserver-2.26.1-bin.zip

# 2. Extract
unzip geoserver-2.26.1-bin.zip

# 3. Set environment
export GEOSERVER_HOME=/path/to/geoserver
export GEOSERVER_DATA_DIR=/path/to/data_dir

# 4. Start
cd geoserver/bin
./startup.sh
```

---

## Required Extensions

### MBStyles Extension

Enables MapLibre GL style support.

```bash
# Download from GeoServer release page
wget https://build.geoserver.org/geoserver/2.26.x/geoserver-2.26.1-mbstyles-plugin.zip

# Extract to WEB-INF/lib
unzip geoserver-2.26.1-mbstyles-plugin.zip \
  -d /path/to/geoserver/webapps/geoserver/WEB-INF/lib/
```

### MBTiles Store Plugin

Enables reading MBTiles format.

```bash
# Download from nightly builds
wget https://build.geoserver.org/geoserver/2.26.x/community-latest/geoserver-2.26.x-SNAPSHOT-mbtiles-store-plugin.zip

# Extract
unzip geoserver-2.26.x-SNAPSHOT-mbtiles-store-plugin.zip \
  -d /path/to/geoserver/webapps/geoserver/WEB-INF/lib/
```

### Additional Extensions

| Extension | Purpose |
|-----------|---------|
| libjpeg-turbo | JPEG compression |
| marlin renderer | Faster rendering |
| PDF output | Export to PDF |
| GDAL | Raster formats |

---

## Data Directory Setup

### Create Data Directory

```bash
mkdir -p /opt/geoserver-data
```

### Clone OpenMapTiles Configuration

```bash
git clone https://github.com/geosolutions-it/openmaptiles.git /opt/geoserver-data
```

### Directory Structure

```
/opt/geoserver-data/
├── data/
│   ├── maptiler-osm-planet.mbtiles
│   └── NE2_HR_LC_SR_W_COG.tif
├── styles/
│   └── fonts/
├── workspaces/
└── workspaces.xml
```

---

## Security Configuration

### Change Admin Password

Default credentials: `admin:geoserver`

1. Login to GeoServer admin UI
2. Navigate to Security > Users, Groups, Roles
3. Change admin password

### Enable CORS (if needed)

Edit `webapps/geoserver/WEB-INF/web.xml`:

```xml
<filter>
    <filter-name>CORS</filter-name>
    <init-param>
        <param-name>allowedOrigins</param-name>
        <param-value>*</param-value>
    </init-param>
</filter>
```

---

## Performance Tuning

### JVM Settings

```bash
# In startup script or catalina_opts
export CATALINA_OPTS="-Xmx4g -Xms2g -XX:+UseG1GC"
```

### Tile Cache

Enable GeoWebCache:

```xml
<context-param>
    <param-name>GEOWEBCACHE_CACHE_DIR</param-name>
    <param-value>/path/to/cache</param-value>
</context-param>
```

---

## Docker Installation

### Using Docker Compose

```yaml
version: '3'
services:
  geoserver:
    image: docker.osgeo.org/geoserver:2.26.1
    ports:
      - "8080:8080"
    volumes:
      - ./data:/opt/geoserver_data_dir
    environment:
      - GEOWEBCACHE_CACHE_DIR=/opt/geoserver_data_dir/gwc
```

### With Extensions

```yaml
services:
  geoserver:
    image: docker.osgeo.org/geoserver:2.26.1
    volumes:
      - ./extensions:/extensions
    command: >
      sh -c "cp /extensions/*.jar /usr/local/geoserver/webapps/geoserver/WEB-INF/lib/ && 
             /docker-entrypoint.sh"
```

---

## Verification

```bash
# Check if GeoServer is running
curl http://localhost:8080/geoserver/rest/about

# Check extensions
curl http://localhost:8080/geoserver/rest/modules/
```

---

## Common Issues

| Issue | Solution |
|-------|----------|
| OutOfMemoryError | Increase JVM heap: `-Xmx8g` |
| Slow startup | Reduce installed extensions |
| 404 on REST | Check admin password |
| Can't write to data dir | Check permissions |
