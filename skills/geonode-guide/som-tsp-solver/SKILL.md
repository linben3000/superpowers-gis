---
name: som-tsp-solver
description: 使用自组织映射(SOM)算法解决旅行商问题(TSP)及其他组合优化问题。当用户提到解决TSP、路径优化、旅行商问题、路线规划，或者需要使用SOM/自组织映射算法处理优化问题时触发此skill。同时也适用于需要运行som-tsp项目、理解其代码实现、或将SOM应用于其他优化场景的请求。
---

# SOM-TSP Solver Skill

使用自组织映射(Self-Organizing Map, SOM)算法解决旅行商问题(Traveling Salesman Problem, TSP)及其他类似优化问题的完整解决方案。

## 项目结构

```
som-tsp-solver/
├── SKILL.md
└── references/
    ├── src/
    │   ├── main.py        # 主程序入口
    │   ├── neuron.py      # 神经元网络
    │   ├── distance.py    # 距离计算
    │   ├── io_helper.py   # TSP文件读取
    │   └── plot.py        # 可视化
    └── test_cases/        # 测试用例
```

## 核心算法原理

### SOM解决TSP的工作流程

1. **初始化**: 生成一个环形神经元网络，神经元数量通常设为城市数量的8倍
2. **迭代学习**:
   - 随机选择一个城市
   - 找到最近的神经元(获胜神经元)
   - 根据高斯邻域函数更新获胜神经元及其邻近神经元的权重
   - 衰减学习率和邻域半径
3. **路径提取**: 按神经元在城市附近的出现顺序排列城市，得到最终路径

### 关键函数说明

**src/neuron.py:**
- `generate_network(size)`: 生成指定大小的2D神经元网络
- `get_neighborhood(center, radix, domain)`: 计算围绕获胜神经元的高斯邻域
- `get_route(cities, network)`: 从训练好的网络提取访问顺序

**src/distance.py:**
- `select_closest(candidates, origin)`: 找到最近的候选点
- `euclidean_distance(a, b)`: 计算欧几里得距离
- `route_distance(cities)`: 计算路径总长度

**src/io_helper.py:**
- `read_tsp(filename)`: 读取TSPLIB格式的TSP文件
- `normalize(points)`: 将坐标归一化到[0,1]区间

## 使用方法

### 运行求解器

```bash
cd references/src
python main.py ../test_cases/<instance>.tsp
```

### 测试用例快速参考

| 文件 | 城市数量 | 建议迭代次数 | 预计运行时间 |
|------|----------|--------------|--------------|-------------|
| `qa194.tsp` | 194 | 50,000 | ~1分钟 |
| `uy734.tsp` | 734 | 100,000 | ~5分钟 |
| `fi10639.tsp` | 10,639 | 500,000 | ~30分钟 |
| `it16862.tsp` | 16,862 | 1,000,000 | ~1小时+ |

注: fi10639.tsp 和 it16862.tsp 未包含在skill中，可从 https://github.com/DiegoVicen/som-tsp/tree/master/assets 获取。

### 自定义参数

修改 `src/main.py` 中的 `som()` 函数调用:

```python
route = som(problem, iterations=100000, learning_rate=0.8)
```

参数说明:
- `iterations`: 迭代次数
- `learning_rate`: 初始学习率(会随迭代衰减)
- 神经元数量自动设为 `城市数 * 8`

### 使用自定义TSP文件

将您的 `.tsp` 文件放到 `references/test_cases/` 目录，然后运行:

```bash
python main.py ../test_cases/your_file.tsp
```

TSP文件格式(TSPLIB):
```
NAME : your_problem
TYPE : TSP
DIMENSION : <n>
EDGE_WEIGHT_TYPE : EUC_2D
NODE_COORD_SECTION
1 x1 y1
2 x2 y2
...
n xn yn
EOF
```

### 输出说明

程序运行后会生成:
- `diagrams/XXXXX.png` - 迭代过程中的网络可视化
- `diagrams/final.png` - 最终网络状态
- `diagrams/route.png` - 求解得到的最佳路径

## 代码修改指南

### 调整神经元网络结构

```python
# 环形网络(默认)
network = generate_network(n)
```

### 修改邻域函数

```python
# 当前: 高斯邻域
gaussian = get_neighborhood(winner_idx, n//10, network.shape[0])
```

### 调整衰减策略(在main.py的som函数中)

```python
# 更激进的衰减(更快收敛但可能陷入局部最优)
learning_rate = learning_rate * 0.9999
n = n * 0.9999

# 更温和的衰减(更慢但可能找到更好解)
learning_rate = learning_rate * 0.99999
n = n * 0.9999
```

## 依赖安装

```bash
pip install numpy pandas matplotlib
```

## 扩展应用

### 解决VRP(车辆路径问题)

1. 调整神经元数量: `n = cities.shape[0] * num_vehicles * 8`
2. 添加容量约束检查
3. 分割环路为多条路径

### 应用于连续函数优化

1. 将神经元网络维度对应目标函数维度
2. 调整邻域衰减策略
3. 修改获胜选择标准