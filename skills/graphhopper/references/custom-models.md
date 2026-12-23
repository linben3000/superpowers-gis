# Custom Models Guide

Custom models allow you to modify routing behavior without Java knowledge. You can adjust speed, priority, and other factors based on road attributes.

## Overview

A custom model is a JSON object that modifies the default routing behavior:

```json
{
  "speed": { ... },
  "priority": { ... },
  "distance_influence": { ... },
  "weighting": "custom"
}
```

---

## Speed Modifications

### Syntax

```json
{
  "speed": {
    "road_attribute:value": "multiplier"
  }
}
```

The multiplier is applied to the default speed for matching roads.

### Examples

```json
{
  "speed": {
    "max_speed:20": "0.5",
    "surface:gravel": "0.6",
    "tracktype:grade5": "0.3"
  }
}
```

### Common Speed Rules

| Rule | Description | Example Multiplier |
|------|-------------|-------------------|
| `max_speed:*` | Match roads with max speed | `0.5` = half speed |
| `surface:*` | Match road surface | `0.8` = 20% slower |
| `tracktype:*` | Match track type | `0.3` = very slow |
| `smoothness:*` | Match road smoothness | `0.7` = slower |

### Surface Values

| Value | Description |
|-------|-------------|
| `excellent` | Smooth asphalt |
| `good` | Some minor cracks |
| `intermediate` | Normal roads |
| `bad` | Potholes, gravel |
| `very_bad` | Difficult surface |
| `horrible` | Very rough |
| `very_horrible` | Nearly impassable |

### Tracktype Values

| Value | Description |
|-------|-------------|
| `grade1` | Best, paved |
| `grade2` | Good, compacted |
| `grade3` | Unpaved, ok for cars |
| `grade4` | Rough, 4x4 only |
| `grade5` |艰难的土路 |

---

## Priority Modifications

### Syntax

```json
{
  "priority": {
    "road_attribute:value": "priority"
  }
}
```

Priority values:
- `> 1`: Prefer these roads
- `= 1`: Default preference
- `> 0, < 1`: Avoid these roads
- `= 0`: Completely avoid/block

### Examples

#### Prefer Motorways

```json
{
  "priority": {
    "road_class:motorway": "10",
    "road_class:trunk": "5"
  }
}
```

#### Avoid Bad Surfaces

```json
{
  "priority": {
    "surface:bad": "0.3",
    "surface:gravel": "0.5",
    "surface:asphalt": "1.2"
  }
}
```

#### Avoid Ferries (unless necessary)

```json
{
  "priority": {
    "ferry": "0.5"
  }
}
```

#### Avoid Turn Restrictions

```json
{
  "priority": {
    "turn:restriction:no": "0"
  }
}
```

### Road Classes

| Value | Description |
|-------|-------------|
| `motorway` | Highway |
| `trunk` | Major roads |
| `primary` | Primary roads |
| `secondary` | Secondary roads |
| `tertiary` | Tertiary roads |
| `residential` | Residential streets |
| `unclassified` | Minor roads |
| `service` | Service roads |
| `track` | Tracks |
| `cycleway` | Cycle paths |
| `path` | Pedestrian paths |

---

## Combining Speed and Priority

```json
{
  "speed": {
    "max_speed:120": "1.2",
    "max_speed:50": "0.8",
    "surface:bad": "0.5"
  },
  "priority": {
    "road_class:motorway": "10",
    "road_class:residential": "0.5",
    "toll:yes": "0"
  }
}
```

---

## Advanced: Distance Influence

The `distance_influence` parameter adds a penalty for longer routes:

```json
{
  "distance_influence": 75
}
```

Higher values make routes prefer shorter paths over faster ones.

---

## Advanced: Waiting Rules

You can add waiting time at certain locations:

```json
{
  "waiting_rules": {
    "ferry": 300
  }
}
```

This adds 5 minutes (300 seconds) waiting time for ferry connections.

---

## Complete Example: Cycling Route

```python
import requests

# Custom model for a comfortable cycling route
custom_model = {
    "speed": {
        "max_speed:50": "0.5",
        "max_speed:30": "0.8",
        "surface:bad": "0.4",
        "surface:gravel": "0.6",
        "tracktype:grade4": "0.3",
        "tracktype:grade5": "0.2"
    },
    "priority": {
        "road_class:cycleway": "10",
        "road_class:path": "8",
        "road_class:residential": "5",
        "road_class:motorway": "0",
        "road_class:trunk": "0",
        "surface:unpaved": "0.3",
        "bicycle:designated": "8",
        "bicycle:yes": "5"
    }
}

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "bike",
    "custom_model": custom_model
}
response = requests.get(url, params=params)
```

---

## Complete Example: Truck Route with Restrictions

```python
import requests

# Custom model for a truck avoiding certain roads
custom_model = {
    "speed": {
        "max_speed:80": "0.8",
        "max_speed:100": "0.9",
        "toll:yes": "0.8"
    },
    "priority": {
        "road_class:motorway": "10",
        "road_class:trunk": "8",
        "road_class:primary": "5",
        "hazmat:designated": "0",
        "maxweight:limited": "0",
        "toll:yes": "0.2",
        "surface:bad": "0.1"
    }
}

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "truck",
    "custom_model": custom_model
}
response = requests.get(url, params=params)
```

---

## Debugging Custom Models

### Check Available Attributes

Use the `/info` endpoint to see available attributes:

```python
import requests
response = requests.get("http://localhost:8989/info")
print(response.json()["features"]["routing"]["attributes"])
```

### Common Issues

| Issue | Solution |
|-------|----------|
| Route too long | Increase priority for main roads |
| Avoiding all roads | Check priority values aren't all 0 |
| Too slow | Increase speed multipliers |
| Ferry not used | Set ferry priority higher or add waiting time |

---

## Use Cases

| Use Case | Key Settings |
|----------|--------------|
| Scenic cycling | Prefer paths, avoid motorways |
| Fast driving | Prefer motorways, avoid residential |
| Truck routing | Avoid weight-restricted roads |
| Pedestrian | Prefer sidewalks, avoid highways |
| Winter routing | Avoid unlit/unpaved roads |
