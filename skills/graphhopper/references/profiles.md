# Routing Profiles Guide

Routing profiles define how different vehicles navigate the road network.

## Built-in Profiles

| Profile | Vehicle | Weighting | Use Case |
|---------|---------|----------|----------|
| `car` | car | fastest | Standard driving |
| `bike` | bike | fastest | General cycling |
| `racingbike` | racingbike | fastest | Road cycling |
| `mtb` | mountainbike | fastest | Mountain biking |
| `foot` | foot | fastest | Walking |
| `hike` | foot | weighting=curvature | Hiking trails |
| `truck` | truck | fastest | Large trucks |
| `bus` | bus | fastest | Buses |
| `scooter` | scooter | fastest | Electric scooters |

---

## Profile Properties

### Speed Limits by Profile

| Profile | Urban (km/h) | Rural (km/h) | Highway (km/h) |
|---------|--------------|--------------|----------------|
| car | 50 | 90 | 130 |
| bike | 20 | 30 | - |
| racingbike | 25 | 45 | - |
| mtb | 15 | 25 | - |
| foot | 5 | 5 | - |
| truck | 50 | 80 | 90 |
| scooter | 25 | 45 | 80 |

### Access Restrictions

Each profile respects different access tags:

| Profile | Respects |
|---------|----------|
| car | motorcar, access, toll, maxweight |
| bike | bicycle, vehicle, access |
| foot | foot, pedestrian, access |
| truck | motor_vehicle, hgv, access, hazmat |

---

## Configuration

### YAML Configuration

```yaml
graphhopper:
  profiles:
    - name: car
      vehicle: car
      weighting: fastest
      turn_costs: true
      
    - name: bike
      vehicle: bike
      weighting: fastest
      turn_costs: false
      
    - name: my_electric_bike
      vehicle: bike
      weighting: custom
      custom_model:
        speed:
          max_speed:25: "1.0"
          max_speed:20: "0.9"
```

### CH Preparation

Contraction Hierarchies (CH) make routing fast but disable custom models:

```yaml
graphhopper:
  prepare.ch.routing_profiles:
    - name: car
      vehicle: car
      weighting: fastest
```

Without CH (for custom models):
```yaml
graphhopper:
  prepare.ch.routing_profiles: []
```

---

## Vehicle Properties

### Car

```yaml
- name: car
  vehicle: car
  weighting: fastest
  turn_costs: true
  u_turn_costs: 60
```

### Bicycle Variants

```yaml
# Standard bicycle
- name: bike
  vehicle: bike
  weighting: fastest
  turn_costs: false

# Mountain bike - handles rough terrain
- name: mtb
  vehicle: mountainbike
  weighting: fastest
  turn_costs: false

# Racing bike - prefers smooth, fast roads
- name: racingbike
  vehicle: racingbike
  weighting: fastest
  turn_costs: false
```

### Pedestrian

```yaml
# Walking
- name: foot
  vehicle: foot
  weighting: fastest
  turn_costs: false

# Hiking - prefers paths and trails
- name: hike
  vehicle: foot
  weighting: curvature
  turn_costs: false
```

### Commercial Vehicles

```yaml
# Truck
- name: truck
  vehicle: truck
  weighting: fastest
  turn_costs: true
  u_turn_costs: 60

# Bus
- name: bus
  vehicle: bus
  weighting: fastest
  turn_costs: true
```

### Electric Vehicles

```yaml
# Electric scooter
- name: scooter
  vehicle: scooter
  weighting: fastest
  turn_costs: false

# Electric cargo bike
- name: e_cargobike
  vehicle: e_bike
  weighting: custom
  custom_model:
    speed:
      max_speed:25: "1.0"
    priority:
      cycleway: "1.5"
      bicycle: "1.3"
```

---

## Custom Profile Examples

### Scenic Cycling Route

```yaml
- name: scenic_bike
  vehicle: bike
  weighting: custom
  custom_model:
    priority:
      cycleway: "10"
      path: "8"
      residential: "5"
      primary: "0.5"
      motorway: "0"
    speed:
      tracktype:grade4: "0.3"
      tracktype:grade5: "0.2"
```

### Truck with Weight Restrictions

```yaml
- name: heavy_truck
  vehicle: truck
  weighting: custom
  custom_model:
    priority:
      maxweight:limited: "0"
      maxweight:hgv: "0.5"
      toll:yes: "0.3"
    speed:
      surface:bad: "0.5"
```

### Pedestrian with Accessibility

```yaml
- name: accessible_foot
  vehicle: foot
  weighting: custom
  custom_model:
    priority:
      wheelchair:designated: "10"
      ramp:yes: "5"
      surface:bad: "0"
      steps:yes: "0"
```

---

## Using Profiles in API

### Specify Profile

```python
import requests

url = "http://localhost:8989/route"
params = {
    "point": ["52.509,13.4", "52.504,13.4"],
    "profile": "bike"  # Specify the profile
}
response = requests.get(url, params=params)
```

### List Available Profiles

```python
import requests

response = requests.get("http://localhost:8989/info")
profiles = response.json()["supported_profile_names"]
print(profiles)  # ['car', 'bike', 'foot', ...]
```

---

## Tips

1. **Speed vs Flexibility**: CH-enabled profiles are faster but don't support custom models
2. **Turn Costs**: Enable for car/truck profiles, disable for cycling/walking
3. **Memory Usage**: More profiles = more memory. Disable unused profiles
4. **Import Time**: Each profile adds to import time. Plan accordingly
