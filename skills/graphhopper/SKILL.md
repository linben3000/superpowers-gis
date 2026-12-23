---
name: graphhopper
description: |
  GraphHopper routing engine assistant. Use this skill whenever the user needs help with:
  - Route/path planning and calculation (driving, cycling, walking)
  - Distance and time calculations between locations
  - Setting up a local GraphHopper server
  - Turn-by-turn navigation instructions
  - GPX track snapping (map matching)
  - Isochrone/reachability analysis
  - Custom routing profiles and models
  - OpenStreetMap data integration
  - Using GraphHopper APIs (routing, matrix, isochrone, map-matching)
  - Installing and configuring GraphHopper
  
  Keywords that trigger this skill: 路由、路线、导航、routing、path、GraphHopper、距离计算、路径规划、GPS轨迹、map matching、骑行、驾车、步行、isochrone、等时圈
---

# GraphHopper Routing Engine Skill

GraphHopper is a fast, memory-efficient routing engine for OpenStreetMap data. Use it as a Java library or standalone web server.

## Table of Contents

1. [Quick Start - Basic Routing](#quick-start)
2. [Installation](#installation)
3. [Web API Reference](#web-api)
4. [Custom Models](#custom-models)
5. [Routing Profiles](#profiles)
6. [Java Integration](#java-integration)
7. [Common Tasks](#common-tasks)

---

## Quick Start <a name="quick-start"></a>

### Calculate a Route (via Web API)

```python
import requests

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],  # Start and end points
    "profile": "car",
    "locale": "zh",
    "instructions": "true",
    "points_encoded": "false"
}
response = requests.get(url, params=params)
route = response.json()
print(f"Distance: {route['paths'][0]['distance']} meters")
print(f"Time: {route['paths'][0]['time'] / 1000} seconds")
```

### Calculate Distance Only

```python
import requests

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "foot",
    "calc_points": "false"  # Skip geometry calculation
}
response = requests.get(url, params=params)
route = response.json()
print(f"Distance: {route['paths'][0]['distance']} meters")
```

### Batch Routing with Matrix API

```python
import requests
import itertools

# Calculate time/distance matrix between multiple points
url = "http://localhost:8989/matrix"
params = {
    "from_point": ["52.509,13.4", "52.51,13.41"],
    "to_point": ["52.504,13.4", "52.505,13.41"],
    "profile": "car"
}
response = requests.get(url, params=params)
matrix = response.json()
print(f"Times: {matrix['times']}")
print(f"Distances: {matrix['distances']}")
```

---

## Installation <a name="installation"></a>

For detailed installation instructions, read [references/installation.md](references/installation.md).

### Quick Local Install (with JVM)

```bash
# 1. Download GraphHopper
wget https://repo1.maven.org/maven2/com/graphhopper/graphhopper-web/11.0/graphhopper-web-11.0.jar

# 2. Download OpenStreetMap data
wget http://download.geofabrik.de/europe/germany/berlin-latest.osm.pbf

# 3. Start server
java -D"dw.graphhopper.datareader.file=berlin-latest.osm.pbf" -jar graphhopper*.jar server config-example.yml
```

### Docker Installation

```bash
docker run -p 8989:8989 israelhikingmap/graphhopper
```

---

## Web API Reference <a name="web-api"></a>

For complete API documentation, read [references/api-reference.md](references/api-reference.md).

### Available Endpoints

| Endpoint | Purpose |
|----------|---------|
| `/route` | Calculate a route between points |
| `/matrix` | Calculate time/distance matrix |
| `/isochrone` | Calculate reachable area |
| `/match` | Snap GPX to roads (map matching) |
| `/nearest` | Find nearest road point |

### Routing Request Example

```python
import requests

url = "http://localhost:8989/route"
params = {
    "point": ["start_lat,start_lon", "end_lat,end_lon"],
    "profile": "bike",  # car, bike, foot, truck, etc.
    "locale": "zh_CN",
    "instructions": "true",
    "points_encoded": "false",
    "elevation": "true"  # Include elevation data
}
response = requests.get(url, params=params)
data = response.json()

# Extract route info
path = data['paths'][0]
print(f"Distance: {path['distance']} m ({path['distance']/1000:.2f} km)")
print(f"Duration: {path['time']/1000:.0f} seconds ({path['time']/60000:.1f} minutes)")

# Get turn-by-turn instructions
for step in path['instructions']:
    print(f"{step['text']} - {step['distance']} m")
```

---

## Custom Models <a name="custom-models"></a>

For detailed custom model configuration, read [references/custom-models.md](references/custom-models.md).

### Customize Speed

```python
import requests

url = "http://localhost:8989/route"
custom_model = {
    "speed": {
        "road_environment:bridge": "1.5",  # 50% faster on bridges
        "max_speed:20": "0.5"  # Half speed on 20 km/h roads
    }
}
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "car",
    "custom_model": custom_model
}
response = requests.get(url, params=params)
```

### Customize Priority

```python
custom_model = {
    "priority": {
        "road_class:motorway": "10",
        "surface:bad": "0.1"  # Avoid bad surfaces
    }
}
```

---

## Routing Profiles <a name="profiles"></a>

For complete profile documentation, read [references/profiles.md](references/profiles.md).

### Built-in Profiles

| Profile | Vehicle Type | Use Case |
|---------|-------------|----------|
| `car` | Car | Driving routes |
| `bike` | Bicycle | General cycling |
| `racingbike` | Racing bike | Fast road cycling |
| `mtb` | Mountain bike | Off-road cycling |
| `foot` | Pedestrian | Walking routes |
| `hike` | Hiker | Hiking trails |
| `truck` | Truck | Heavy vehicles |
| `bus` | Bus | Public transport |
| `scooter` | Scooter | Electric scooters |

### Profile Configuration

Edit `config.yml` to configure profiles:

```yaml
profiles:
  - name: car
    vehicle: car
    weighting: fastest
  - name: my_ebike
    vehicle: e-bike
    weighting: custom
    custom_model:
      speed:
        "max_speed:15": 0.6
```

---

## Java Integration <a name="java-integration"></a>

### Maven Dependency

```xml
<dependency>
    <groupId>com.graphhopper</groupId>
    <artifactId>graphhopper-core</artifactId>
    <version>11.0</version>
</dependency>
```

### Basic Java Routing

```java
import com.graphhopper.*;
import com.graphhopper.routing.*;
import com.graphhopper.util.*;

GraphHopper gh = new GraphHopper();
gh.setOSMFile("/path/to/map.osm.pbf");
gh.setGraphHopperLocation("/tmp/graphhopper");
gh.setEncodingManager(EncodingManager.create("car"));
gh.importOrLoad();

GHRequest req = new GHRequest(
    new GHLocation(52.509, 13.4),
    new GHLocation(52.504, 13.4)
).setProfile("car");

GHResponse res = gh.route(req);
PathWrapper path = res.getBest();
System.out.println("Distance: " + path.getDistance() + "m");
System.out.println("Time: " + path.getTime() + "ms");
```

---

## Common Tasks <a name="common-tasks"></a>

### Calculate Isochrone (Reachable Area)

```python
import requests

url = "http://localhost:8989/isochrone"
params = {
    "point": "52.509,13.4",
    "profile": "foot",
    "time_limit": 900,  # 15 minutes
    "distance_limit": 5000  # 5 km (optional)
}
response = requests.get(url, params=params)
geojson = response.json()  # Returns GeoJSON polygon
```

### Map Matching (Snap GPX to Roads)

```python
import requests

url = "http://localhost:8989/match"
with open('track.gpx', 'r') as f:
    files = {'file': f}
    data = {'profile': 'bike'}
    response = requests.post(url, files=files, data=data)

matched = response.json()
print(f"Snapped {len(matched['trace_location'])} points")
```

### Find Nearest Road Point

```python
import requests

url = "http://localhost:8989/nearest"
params = {
    "point": "52.509,13.4",
    "profile": "car"
}
response = requests.get(url, params=params)
nearest = response.json()
print(f"Nearest point: {nearest['lat']}, {nearest['lon']}")
```

### Alternative Routes

```python
import requests

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "car",
    "alternative_route": {
        "max_points": 2000,
        "max_weight": 1.4,
        "max_alternatives": 2
    }
}
response = requests.get(url, params=params)
data = response.json()
for i, path in enumerate(data['paths']):
    print(f"Route {i+1}: {path['distance']/1000:.2f} km")
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Connection refused" | Ensure GraphHopper server is running on port 8989 |
| "Profile not found" | Check `config.yml` has the profile configured |
| "Out of memory" | Increase JVM heap: `-Xmx4g -Xms2g` |
| "Slow routing" | Use CH (Contraction Hierarchies) for faster responses |
| "Wrong language" | Set `locale` parameter (e.g., `zh_CN`, `en`) |

---

## Resources

- [Official Documentation](https://github.com/graphhopper/graphhopper/blob/master/docs/index.md)
- [API Documentation](https://docs.graphhopper.com)
- [Community Forum](https://discuss.graphhopper.com/)
