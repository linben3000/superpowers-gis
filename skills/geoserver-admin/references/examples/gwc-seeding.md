# GeoWebCache 切片管理

GeoWebCache (GWC) 是 GeoServer 的切片缓存系统。

## 初始化

```python
from geoserver import GeoWebCache

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)
```

## 种子切片 (Seeding)

### 基本种子切片

```python
# 种子切片：zoom 0-10
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=10,
    format="image/png"
)
print("种子切片任务已启动")
```

### 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `layer` | str | 图层名称 (格式: `workspace:layer`) |
| `zoomStart` | int | 起始缩放级别 (0=全球, 19=最详细) |
| `zoomEnd` | int | 结束缩放级别 |
| `format` | str | 切片格式 (image/png, image/jpeg, application/vnd.mapbox-vector-tile) |
| `type` | str | 操作类型: `seed`(创建), `reseed`(重建), `truncate`(删除) |
| `threadCount` | int | 并发线程数 |
| `recurse` | bool | 是否处理子图层 |

### 使用线程池

```python
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=15,
    format="image/png",
    threadCount=8,  # 使用 8 个线程
    type="seed"
)
```

### 监控进度

```python
import time

# 启动种子任务
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=10,
    format="image/png"
)

# 轮询状态
while True:
    status = gwc.get_status(layer="demo:landuse")
    state = status.get("longName", {}).get("state")
    print(f"状态: {state}")

    if state == "FINISHED":
        break
    elif state == "CANCELED" or state == "TF_DONE":
        print("切片任务异常")
        break

    time.sleep(5)
```

## 重新切片 (Reseed)

```python
# 重新生成所有切片
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=15,
    format="image/png",
    type="reseed",  # 重新生成
    threadCount=4
)
```

## 清理缓存

### 清理单个图层

```python
gwc.truncate(layer="demo:landuse")
```

### 清理所有缓存

```python
gwc.truncate(layer=None, recurse=True)
```

### 清理特定格式

```python
gwc.truncate(
    layer="demo:landuse",
    format="image/png",  # 只清理 PNG
    recurse=True
)
```

### 参数说明

| 参数 | 类型 | 说明 |
|------|------|------|
| `layer` | str | 图层名称，为 None 时清理所有 |
| `format` | str | 只清理特定格式 |
| `truncateTileset` | bool | 删除整个 tileset |
| `recurse` | bool | 是否处理子图层 |

## 查看状态

### 获取切片状态

```python
status = gwc.get_status(layer="demo:landuse")
print(f"状态: {status}")
```

### 获取种子任务状态

```python
seed_status = gwc.get_seed_status(layer="demo:landuse")
print(f"种子任务: {seed_status}")
```

### 获取 GWC 配置

```python
# 获取所有图层
layers = gwc.get_layers()

# 获取特定存储
stores = gwc.get_stores()
```

## 完整示例

### 创建切片并等待完成

```python
from geoserver import GeoWebCache
import time

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 1. 清理旧切片
print("清理旧缓存...")
gwc.truncate(layer="demo:landuse")

# 2. 启动种子切片
print("启动种子切片...")
gwc.seed(
    layer="demo:landuse",
    zoomStart=0,
    zoomEnd=12,
    format="image/png",
    threadCount=4
)

# 3. 监控进度
print("监控进度...")
start_time = time.time()
while True:
    status = gwc.get_status(layer="demo:landuse")

    long_name = status.get("longName", {})
    state = long_name.get("state", "UNKNOWN")
    done = long_name.get("done", 0)
    total = long_name.get("total", 0)

    if total > 0:
        progress = (done / total) * 100
        print(f"进度: {progress:.1f}% ({done}/{total})")

    if state == "FINISHED":
        elapsed = time.time() - start_time
        print(f"完成! 耗时: {elapsed:.1f}秒")
        break
    elif state in ("CANCELED", "ERROR"):
        print(f"错误: {state}")
        break

    time.sleep(10)
```

### 批量切片多个图层

```python
from geoserver import GeoWebCache

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

layers = [
    "demo:layer1",
    "demo:layer2",
    "demo:layer3"
]

for layer in layers:
    print(f"切片: {layer}")
    gwc.seed(
        layer=layer,
        zoomStart=0,
        zoomEnd=15,
        format="image/png",
        threadCount=2
    )
```

### 清理特定图层

```python
from geoserver import GeoWebCache

gwc = GeoWebCache(
    service_url="http://localhost:8080/geoserver",
    username="admin",
    password="geoserver"
)

# 清理 demo 工作区的所有图层
gwc.truncate(layer="demo:*", recurse=True)

# 清理特定格式
gwc.truncate(layer="demo:landuse", format="image/jpeg")
```

## 常见问题

### Q: 切片任务不启动

A: 检查图层是否存在，格式是否支持。

### Q: 切片太慢

A: 增加 `threadCount`，或只切片到较低缩放级别。

### Q: 磁盘空间不足

A: 清理旧切片，或减少缩放级别。

### Q: 图层更新后切片未更新

A: 使用 `type="reseed"` 重新生成，或先 `truncate` 再 `seed`。

### Q: WMS 请求仍返回原始数据

A: 确保 GWC 与 GeoServer 集成正确，检查 WMS 路径。

## 预热缓存

### 定期预热

```python
import schedule
import time

def warm_cache():
    gwc = GeoWebCache(
        service_url="http://localhost:8080/geoserver",
        username="admin",
        password="geoserver"
    )

    for layer in ["demo:landuse", "demo:roads"]:
        gwc.seed(
            layer=layer,
            zoomStart=0,
            zoomEnd=10,
            format="image/png",
            threadCount=4
        )

# 每天凌晨 2 点预热
schedule.every().day.at("02:00").do(warm_cache)

while True:
    schedule.run_pending()
    time.sleep(60)
```

### 请求预热

使用 WMS GetMap 请求自动触发缓存:

```python
import requests

# 触发缓存生成
for z in range(0, 10):
    url = (
        f"{service_url}/demo/landuse/wms?"
        f"service=WMS&version=1.1.1&request=GetMap&"
        f"layers=demo:landuse&"
        f"bbox=-180,-90,180,90&"
        f"width=256&height=256&"
        f"srs=EPSG:4326&"
        f"format=image/png&"
        f"zoom={z}"
    )
    requests.get(url)
```