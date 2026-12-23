---
name: satellite-instance-detection
description: Satellite/aerial image instance segmentation and object detection datasets catalog and download guidance. Use when the user needs satellite imagery datasets, instance segmentation, object detection benchmarks, remote sensing data sources, or ????/?????/????/??????.
---

# Skill: Satellite Instance Detection Dataset

提供卫星/航空图像实例分割和目标检测数据集的描述及下载链接。

## 数据集分类

- [实例分割数据集](#1-实例分割数据集)
- [目标检测数据集](#2-目标检测数据集)

---

## 1. 实例分割数据集

### 1.1 PASTIS: Panoptic Agricultural Satellite TIme Series

124,422 农业地块，2,433 Sentinel-2 影像时间序列，法国。

- **下载**: https://github.com/VSainteuf/pastis-benchmark
- **论文**: https://arxiv.org/abs/2107.07933

### 1.2 SpaceNet 7: Multi-Temporal Urban Development Challenge

月度建筑足迹和Planet imagery (4m分辨率)，2年全球100个地点。

- **下载**: https://spacenet.ai/sn7-challenge/
- **论文**: https://arxiv.org/abs/2104.14008

### 1.3 RarePlanes: Synthetic Data Takes Flight

合成(630k飞机, 50k图像)和真实(14.7k飞机, 253 WorldView-3图像)飞机标注。

- **下载**: https://aireverie.com/rareplanes
- **工具**: https://github.com/aireveries/RarePlanes
- **论文**: https://arxiv.org/abs/2006.02963

### 1.4 SpaceNet: Multi-Sensor All-Weather Mapping

48k建筑足迹，Capella Space SAR数据 + WorldView-3影像，荷兰鹿特丹。

- **下载**: https://spacenet.ai/sn6-challenge/
- **论文**: https://arxiv.org/abs/2001.05700

### 1.5 Agriculture-Vision Database & CVPR 2020 Challenge

21k航空农田图像(RGB-NIR)，6种田间异常模式标注。

- **下载**: https://www.agriculture-vision.com/agriculture-vision-2020/dataset
- **论文**: https://arxiv.org/abs/2001.01306

### 1.6 iSAID: Large-scale Dataset for Object Detection in Aerial Images

15类别，188k实例，分割掩码，COCO格式。

- **下载**: https://captain-whu.github.io/iSAID/dataset.html
- **开发工具**: https://github.com/CAPTAIN-WHU/iSAID_Devkit
- **论文**: https://arxiv.org/abs/1905.12886

### 1.7 xView2 Building Damage Assessment Challenge

550k建筑足迹，4个损伤等级，全球20个地点7种灾害类型。

- **下载**: https://xview2.org
- **论文**: http://openaccess.thecvf.com/content_CVPRW_2019/html/cv4gc/Gupta_Creating_xBD_A_Dataset_for_Assessing_Building_Damage_from_Satellite_CVPRW_2019_paper.html

### 1.8 Microsoft BuildingFootprints

| 区域 | 实例数 | 下载 |
|------|--------|------|
| Canada | 12.6M | https://github.com/Microsoft/CanadianBuildingFootprints |
| USA | 125.2M | https://github.com/microsoft/USBuildingFootprints |
| Uganda/Tanzania | 17.9M | https://github.com/microsoft/Uganda-Tanzania-Building-Footprints |
| Australia | 11.3M | https://github.com/microsoft/AustraliaBuildingFootprints |

### 1.9 SpaceNet 4: Off-Nadir Buildings

126k建筑足迹，27 WorldView-2图像，7-54度离天底角。

- **下载**: https://spacenet.ai/off-nadir-building-detection/
- **论文**: https://arxiv.org/abs/1903.12239

### 1.10 Airbus Ship Detection Challenge

131k船舶，104k训练/88k测试图像芯片，run-length编码掩码。

- **下载**: https://www.kaggle.com/c/airbus-ship-detection
- **讨论**: Kaggleernels

### 1.11 Open AI Challenge: Tanzania

建筑足迹 + 3种建筑状况，UAV影像。

- **下载**: https://competitions.codalab.org/competitions/20100
- **数据**: https://docs.google.com/spreadsheets/d/1kHZo2KA0-VtCCcC5tL4N0SpyoxnvH7mLbybZIHZGTfE

### 1.12 LPIS: Agricultural Field Boundaries

| 国家 | 实例数 | 类别 |
|------|--------|------|
| Denmark | 600k | 293 |
| Netherlands | 780k | 294 |
| France | - | - |

- **Denmark**: https://kortdata.fvm.dk/download/Markblokke_Marker
- **Netherlands**: https://www.pdok.nl/introductie/-/article/basisregistratie-gewaspercelen-brp-
- **France**: https://www.data.gouv.fr/en/datasets/registre-parcellaire-graphique-rpg-contours-des-parcelles-et-ilots-culturaux-et-leur-groupe-de-cultures-majoritaire/

### 1.13 CrowdAI Mapping Challenge

建筑足迹，RGB卫星影像，COCO格式。

- **下载**: https://www.crowdai.org/challenges/mapping-challenge

### 1.14 SpaceNet 2: Building Detection v2

685k建筑足迹，WorldView-3 imagery，5个城市。

- **下载**: https://spacenet.ai/spacenet-buildings-dataset-v2/

### 1.15 SpaceNet 1: Building Detection v1

建筑足迹，里约热内卢，WorldView-3 imagery。

- **下载**: https://spacenet.ai/spacenet-buildings-dataset-v1/

---

## 2. 目标检测数据集

### 2.1 Airbus Aircraft Detection

飞机边界框，103张全球机场图像，Pleiades (0.5m)。

- **下载**: https://www.kaggle.com/airbusgeo/airbus-aircrafts-sample-dataset

### 2.2 Airbus Oil Storage Detection

储油罐标注，98张全球图像，SPOT (1.2m)。

- **下载**: https://www.kaggle.com/airbusgeo/airbus-oil-storage-detection-dataset

### 2.3 xView3 Dark Vessel Detection 2021

船舶边界框，1k Sentinel-1场景(VH/VV极化)。

- **下载**: https://iuu.xview.us/
- **论文**: https://arxiv.org/abs/2108.13117

### 2.4 AFO: Aerial Dataset of Floating Objects

3,647无人机图像，39,991实例，6类别(人/帆板/船等)。

- **下载**: https://www.kaggle.com/jangsienicajzkowy/afo-aerial-dataset-of-floating-objects
- **论文**: https://www.researchgate.net/publication/348800810

### 2.5 NEON Tree Crowns Dataset

单木树冠目标，1亿实例，37个美国地理站点。

- **下载**: https://zenodo.org/record/3765872
- **工具**: https://github.com/weecology/DeepForest
- **论文**: https://elifesciences.org/articles/62922

### 2.6 xView 2018 Detection Challenge

60类别，100万实例，WorldView-3影像(0.3m)。

- **下载**: http://xviewdataset.org
- **论文**: https://arxiv.org/abs/1802.07856

### 2.7 Open AI Challenge: Aerial Imagery of South Pacific Islands

树木位置 + 4种树木，UAV影像(0.4m/0.8m)，汤加。

- **下载**: https://docs.google.com/document/d/16kKik2clGutKejU8uqZevNY6JALf4aVk2ELxLeR-msQ

### 2.8 NIST DSE Plant Identification with NEON Remote Sensing Data

树木位置、物种和树冠参数，高光谱 + RGB + LiDAR点云。

- **下载**: https://www.ecodse.org

### 2.9 NOAA Fisheries Steller Sea Lion Population Count

5种海狮类别，约80k实例，约1k航空图像。

- **下载**: https://www.kaggle.com/c/noaa-fisheries-steller-sea-lion-population-count

### 2.10 Stanford Drone Data

60个无人机视频，树顿校园，6类别。

- **下载**: http://cvgl.stanford.edu/projects/uav_data/
- **论文**: https://infoscience.epfl.ch/record/230262

### 2.11 Cars Overhead With Context (COWC)

32k车辆边界框，航空影像(0.15m)，6个城市。

- **下载**: https://gdo152.llnl.gov/cowc/
- **论文**: https://arxiv.org/abs/1609.04453

---

## 快速查询表

### 按数据类型

| 类型 | 数据集 |
|------|--------|
| 建筑 | SpaceNet 1-7, iSAID, xView2, Microsoft Buildings, CrowdAI, PASTIS |
| 船舶 | xView3, Airbus Ship |
| 飞机 | RarePlanes, xView, Airbus Aircraft |
| 车辆 | COWC |
| 树木 | NEON, NIST DSE |
| 农业 | Agriculture-Vision, PASTIS, LPIS |

### 按下载来源

| 来源 | 数据集 |
|------|--------|
| GitHub | PASTIS, iSAID Devkit, RarePlanes, Microsoft Buildings, NEON DeepForest |
| Kaggle | Airbus Ship, Airbus Aircraft, Oil Storage, COWC, AFO, Sea Lion |
| SpaceNet AI | SpaceNet 1-7 |
| xView | xView2, xView3, xView 2018 |
| Zenodo | NEON Tree Crowns |
| 其他 | 详见各数据集链接 |

---

## 使用说明

当用户询问卫星/航空图像数据集时，使用本skill提供相应的下载链接和信息。

支持的任务类型：
- 实例分割 (Instance Segmentation)
- 目标检测 (Object Detection)
- 语义分割 (需扩展)
- 场景分类 (需扩展)

Base directory for this skill: file:///C:/Users/linbe/.config/opencode/skills/satellite-instance-detection
Relative paths in this skill are relative to this base directory.