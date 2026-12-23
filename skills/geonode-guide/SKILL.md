---
name: geonode-guide
description: |
  GeoNode 地理空间内容管理系统的使用指南。当用户提到 GeoNode、地理空间数据管理、GIS平台、数据共享、地图发布、空间数据基础设施(SDI)等关键词时触发此技能。
  帮助你了解GeoNode的功能、数据管理、地图创建、用户协作等操作指南。
---

# GeoNode 使用指南

GeoNode 是一个开源的地理空间内容管理系统 (Geospatial Content Management System)，用于地理空间数据的创建、共享和协作管理。

## 什么是 GeoNode

GeoNode 将成熟的开源 GIS 软件项目整合在一个统一的界面上，让非专业用户也能轻松共享数据和创建交互式地图。

**官方网站**: https://geonode.org
**在线演示**: https://development.demo.geonode.org

## 核心功能

- **数据管理**: 上传、管理、发布各种地理空间数据
- **地图创建**: 创建交互式地图，整合多图层数据
- **元数据管理**: 为数据集添加标准化的元数据信息
- **用户协作**: 用户profile、群组、评论和评分系统
- **权限控制**: 灵活的权限管理，支持公开或受限访问
- **样式编辑**: 自定义地图图层样式
- **API接口**: 提供 REST API 供其他应用集成

## 支持的数据格式

GeoNode 支持以下常见地理空间数据格式：

| 类型 | 格式 |
|------|------|
| 矢量数据 | Shapefile (.shp), GeoJSON, KML, GML |
| 栅格数据 | GeoTIFF, JPEG, PNG |
| 数据库 | PostGIS 连接 |

## 快速开始

### 在线体验

访问 https://development.demo.geonode.org 注册账号即可试用所有功能。

### Docker 快速部署

```bash
# 1. 生成环境配置文件
python create-envfile.py

# 2. 构建 Docker 镜像
docker compose build

# 3. 启动服务
docker compose up -d
```

### 环境配置参数

`create-envfile.py` 支持以下参数：

- `--https`: 启用 SSL（默认禁用）
- `--env_type`: 环境类型
  - `prod`: 生产环境，启用 SSL
  - `test`: 测试环境
  - `dev`: 开发环境
- `--hostname`: 服务地址（默认 localhost）
- `--email`: 管理员邮箱
- `--geonodepwd`: GeoNode 管理员密码
- `--geoserverpwd`: GeoServer 管理员密码
- `--pgpwd`: PostgreSQL 密码

## 日常操作指南

### 1. 数据上传

1. 登录 GeoNode
2. 点击"上传数据"或拖拽文件到上传区域
3. 选择要上传的文件（支持批量上传）
4. 填写数据集基本信息（标题、摘要等）
5. 完成后数据将存储到 GeoServer

### 2. 创建地图

1. 点击"创建地图"
2. 从图库中选择底图
3. 从已有数据中添加图层
4. 使用地图工具配置缩放级别、标注等
5. 保存地图并设置分享权限

### 3. 管理元数据

1. 打开数据集详情页面
2. 点击"编辑元数据"
3. 填写：标题、摘要、关键词、空间范围、时间范围等
4. 保存更新

### 4. 设置权限

GeoNode 提供多级权限控制：

- **公开**: 所有用户可查看和下载
- **注册用户**: 仅登录用户可访问
- **特定群组**: 仅指定群组成员可访问
- **私有**: 仅创建者和管理员可访问

### 5. 使用样式编辑器

1. 打开数据集详情
2. 点击"样式"选项卡
3. 选择现有样式或创建新样式
4. 使用地图编辑器调整颜色、透明度等属性

## 技术架构

GeoNode 基于以下开源组件构建：

```
┌─────────────┐
│   GeoNode   │  ← Web界面 (Django)
├─────────────┤
│  GeoServer  │  ← 地图服务器 (WMS, WFS, WCS)
├─────────────┤
│   PostGIS   │  ← 空间数据库
├─��───────────┤
│   Django    │  ← Web框架
└─────────────┘
```

- **Django**: Python Web 框架
- **GeoServer**: OGC 标准地图服务
- **PostGIS**: PostgreSQL 空间扩展

## 常用资源链接

| 资源 | 链接 |
|------|------|
| 官方文档 | https://docs.geonode.org |
| 用户指南 | https://docs.geonode.org/en/master/usage/ |
| 管理员指南 | https://docs.geonode.org/en/master/admin/ |
| 开发者文档 | https://docs.geonode.org/en/master/devel/ |
| GitHub 仓库 | https://github.com/GeoNode/geonode |
| 问题反馈 | https://github.com/GeoNode/geonode-project/issues |

## 社区支持

- **用户邮件列表**: https://lists.osgeo.org/cgi-bin/mailman/listinfo/geonode-users
- **开发者邮件列表**: https://lists.osgeo.org/cgi-bin/mailman/listinfo/geonode-devel
- **Gitter 聊天**: https://gitter.im/GeoNode/general