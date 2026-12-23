---
name: geonode
description: GeoNode 是开源地理空间内容管理系统，用于地理空间数据的创建、共享和协作使用。提供数据上传、地图可视化、元数据管理、用户权限管理、REST API等功能。当用户提到 GeoNode、geospatial CMS、地理空间平台、开源GIS平台、SDI、Spatial Data Infrastructure 时使用此技能。
---

# GeoNode 技能指南

GeoNode 是一个开源地理空间内容管理系统（Geospatial CMS），用于地理空间数据的创建、共享和协作使用。

## 1. 简介

### 1.1 什么是 GeoNode

GeoNode 是一个地理空间内容管理平台，汇集了成熟稳定的开源软件项目，提供一致且易用的界面，允许非专业用户共享数据并创建交互式地图。

**官方演示**: https://demo.geonode.org

**官网**: https://geonode.org

**GitHub**: https://github.com/GeoNode/geonode

### 1.2 核心功能

| 功能 | 说明 |
|------|------|
| 数据管理 | 上传、存储矢量/栅格数据 |
| 地图可视化 | 创建交互式地图 |
| 元数据 | 标准元数据编辑与搜索 |
| 用户权限 | 用户/组/角色管理 |
| 社交功能 | 评论、评分系统 |
| REST API | 与外部系统集成 |
| OGC 服务 | WMS、WFS、WCS |

## 2. 安装

### 2.1 Docker 快速安装

```bash
# 1. 创建环境文件
python create-envfile.py

# 2. 构建镜像
docker compose build

# 3. 启动服务
docker compose up -d
```

**参数选项：**
- `--https`: 启用SSL（默认禁用）
- `--env_type`: prod/test/dev
- `--hostname`: 服务地址（默认localhost）
- `--email`: 管理员邮箱
- `--geonodepwd`: 管理员密码

### 2.2 Docker Compose

```yaml
version: '3'
services:
  geonode:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_HOST=db
      - GEOSERVER_URL=http://geoserver:8080/geoserver/
    depends_on:
      - db
      - geoserver

  db:
    image: postgres:15
    environment:
      - POSTGRES_PASSWORD=changeit

  geoserver:
    image: geonode/geoserver:latest
    ports:
      - "8080:8080"
```

### 2.3 访问

| 服务 | 地址 |
|------|------|
| GeoNode | http://localhost:8000 |
| GeoServer | http://localhost:8080 |

**默认管理员：**
- 用户名: admin
- 密码: (创建时设置)

## 3. 基础使用

### 3.1 数据上传

支持的文件格式：

| 格式 | 类型 |
|------|------|
| Shapefile (.shp) | 矢量 |
| GeoJSON | 矢量 |
| KML/KMZ | 矢量 |
| GeoTIFF (.tif/.tiff) | 栅格 |
| IMG | 栅格 |
| ASC | 栅格 |

**上传步骤：**
1. 登录管理员账户
2. 点击 "Layers" → "Upload Layers"
3. 选择文件或拖拽上传
4. 填写元数据信息
5. 发布

### 3.2 地图创建

```bash
# 创建地图
1. 点击 "Maps" → "Create New Map"
2. 添加图层
3. 配置样式
4. 保存并发布
```

### 3.3 元数据管理

GeoNode 支持 ISO19115 等标准元数据：
- 标题、描述
- 时间范围
- 空间范围
- 数据来源
- 关键词标签

## 4. 数据发布样式设计

### 4.1 SLD 样式文件

GeoNode 使用 OGC SLD (Styled Layer Descriptor) 定义地图样式：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<sld:StyledLayerDescriptor xmlns:sld="http://www.opengis.net/sld"
                        xmlns:ogc="http://www.opengis.net/ogc"
                        version="1.0.0">
  <sld:NamedLayer>
    <sld:Name>layer_name</sld:Name>
    <sld:UserStyle>
      <sld:Name>style_name</sld:Name>
      <sld:FeatureTypeStyle>
        <sld:Rule>
          <sld:PolygonSymbolizer>
            <sld:Fill>
              <sld:CssParameter name="fill">#ff0000</sld:CssParameter>
            </sld:Fill>
            <sld:Stroke>
              <sld:CssParameter name="stroke">#000000</sld:CssParameter>
              <sld:CssParameter name="stroke-width">1</sld:CssParameter>
            </sld:Stroke>
          </sld:PolygonSymbolizer>
        </sld:Rule>
      </sld:FeatureTypeStyle>
    </sld:UserStyle>
  </sld:NamedLayer>
</sld:StyledLayerDescriptor>
```

### 4.2 QGIS 样式导出

在 QGIS 中创建样式并导出为 SLD：
1. 右键图层 → Properties → Style
2. 保存样式为 SLD 文件
3. 在 GeoNode 中上传

### 4.3 在线样式编辑器

GeoNode 提供在线样式编辑：
1. 进入图层详情
2. 点击 "Edit Style"
3. 编辑颜色、透明度、边框等
4. 保存并发布

### 4.4 条件符号

```xml
<!-- 根据属性值设置不同颜色 -->
<sld:Rule>
  <ogc:PropertyIsEqualTo>
    <ogc:PropertyName>population</ogc:PropertyName>
    <ogc:Literal>10000</ogc:Literal>
  </ogc:PropertyIsEqualTo>
  <sld:PointSymbolizer>
    <sld:Graphic>
      <sld:Mark>
        <sld:WellKnownName>circle</sld:WellKnownName>
      </sld:Mark>
      <sld:Size>10</sld:Size>
    </sld:Graphic>
  </sld:PointSymbolizer>
</sld:Rule>
```

## 5. 数据下载

### 5.1 支持的下载格式

| 格式 | 说明 |
|------|------|
| Shapefile | ESRI 矢量格式 |
| GeoJSON | JSON 矢量格式 |
| KML | Google Earth 格式 |
| GeoTIFF | 带地理坐标的TIFF |
| PNG/JPEG | 图像格式 |

### 5.2 下载方式

**通过 GUI：**
1. 进入图层详情页
2. 点击 "Download" 按钮
3. 选择格式
4. 下载

**通过 API：**

```bash
# 下载 Shapefile
curl -u username:password -o layer.zip \
  "http://localhost:8000/layers/{layer_name}/download"

# 下载 GeoJSON
curl -u username:password \
  "http://localhost:8000/layers/{layer_name}/download?format=geojson"
```

### 5.3 批量下载

使用 GeoNode REST API：
```python
import requests

base_url = "http://localhost:8000"
auth = ("username", "password")

# 获取所有图层
response = requests.get(
    f"{base_url}/api/layers/",
    auth=auth
)

# 批量下载
for layer in response.json()["objects"]:
    layer_name = layer["name"]
    download_url = f"{base_url}/layers/{layer_name}/download"
    # 下载逻辑
```

## 6. 配置

### 6.1 环境变量

```bash
# 数据库
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=geonode
DATABASE_USERNAME=geonode
DATABASE_PASSWORD=changeit

# GeoServer
GEOSERVER_URL=http://localhost:8080/geoserver/
GEOSERVER_USER=admin
GEOSERVER_PASSWORD=changeit

# OAuth
OAUTH_CLIENT_ID=client_id
OAUTH_CLIENT_SECRET=client_secret
```

### 6.2 存储配置

本地存储：
```python
# settings.py
MEDIA_ROOT = '/var/geonode/uploaded'
TIFF_MOSAIC_ADDRESS = 'localhost'
```

### 6.3 邮件配置

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.example.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'user@example.com'
EMAIL_HOST_PASSWORD = 'password'
```

## 7. REST API

### 7.1 认证

```python
import requests

# 获取 Token
response = requests.post(
    "http://localhost:8000/api/oauth2/token/",
    data={"username": "admin", "password": "password"}
)
token = response.json()["access_token"]
```

### 7.2 主要接口

| 端点 | 方法 | 说明 |
|------|------|------|
| /api/layers/ | GET | 图层列表 |
| /api/maps/ | GET | 地图列表 |
| /api/documents/ | GET | 文档列表 |
| /api/people/ | GET | 用户列表 |
| /api/groups/ | GET | 用户组 |

### 7.3 示例

```python
# 获取图层信息
import requests

response = requests.get(
    "http://localhost:8000/api/layers/",
    headers={"Authorization": f"Bearer {token}"}
)
print(response.json())
```

## 8. 部署

### 8.1 生产环境

```bash
# 使用 Nginx 反向代理
# 安装 Nginx
sudo apt install nginx

# 配置
sudo nano /etc/nginx/sites-available/geonode
```

```nginx
server {
    server_name geonode.example.com;
    client_max_body_size 100M;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /geoserver/ {
        proxy_pass http://localhost:8080/geoserver/;
    }
}
```

### 8.2 HTTPS 配置

```bash
# 使用 Let's Encrypt
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d geonode.example.com
```

## 9. 参考资料

- 官网: https://geonode.org
- 文档: https://docs.geonode.org
- GitHub: https://github.com/GeoNode/geonode
- Demo: https://demo.geonode.org
- OSGeo: https://www.osgeo.org

## 10. 技能包含

技能包含以下配置示例：

- `docker-compose.yml` - Docker 编排文件
- `.env.example` - 环境变量示例