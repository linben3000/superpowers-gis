#!/usr/bin/env python3
"""局部 Moran's I (LISA) 统计脚本"""

import sys
import geopandas as gpd
import libpysal
import numpy as np
from esda import Moran_Local


def moran_local(shapefile, variable, weight_type='queen', permutations=999, p_threshold=0.05):
    """
    计算局部 Moran's I (LISA)

    Parameters:
    -----------
    shapefile : str
        输入 Shapefile 路径
    variable : str
        分析变量名
    weight_type : str
        权重类型
    permutations : int
        置换检验次数
    p_threshold : float
        显著性阈值

    Returns:
    --------
    lisa : esda.Moran_Local
        LISA 结果对象
    """
    gdf = gpd.read_file(shapefile)
    y = gdf[variable].values

    if weight_type == 'queen':
        w = libpysal.weights.Queen.from_dataframe(gdf)
    else:
        w = libpysal.weights.KNN.from_dataframe(gdf, k=4)

    w.transform = 'r'

    lisa = Moran_Local(y, w, permutations=permutations)

    return lisa


def classify_lisa(lisa, p_threshold=0.05):
    """分类 LISA 结果"""
    clusters = []
    for q, p in zip(lisa.q, lisa.p_sim):
        if p >= p_threshold:
            clusters.append('not_significant')
        elif q == 1:
            clusters.append('high-high')
        elif q == 2:
            clusters.append('low-high')
        elif q == 3:
            clusters.append('low-low')
        elif q == 4:
            clusters.append('high-low')
        else:
            clusters.append('unknown')
    return clusters


def print_lisa_summary(lisa, clusters):
    """打印 LISA 摘要"""
    from collections import Counter

    counts = Counter(clusters)

    print("\n=== LISA 聚类摘要 ===")
    print(f"High-High (热点): {counts['high-high']}")
    print(f"Low-Low (冷点): {counts['low-low']}")
    print(f"High-Low (高值离群): {counts['high-low']}")
    print(f"Low-High (低值离群): {counts['low-high']}")
    print(f"不显著: {counts['not_significant']}")


def main():
    if len(sys.argv) < 3:
        print("用法: python moran_local.py <shapefile> <变量>")
        print("示例: python moran_local.py columbus.shp CRIME")
        sys.exit(1)

    shapefile = sys.argv[1]
    variable = sys.argv[2]

    lisa = moran_local(shapefile, variable)
    clusters = classify_lisa(lisa)

    print(f"变量: {variable}")
    print(f"Moran's I: {lisa.Is.mean():.4f}")
    print(f"置换检验 p-value: {lisa.p_sim.mean():.4f}")

    print_lisa_summary(lisa, clusters)


if __name__ == '__main__':
    main()