#!/usr/bin/env python3
"""Ripley's K 函数分析脚本"""

import sys
import numpy as np
import geopandas as gpd
from pointpats import PointPattern
from pointpats.ripley import K, F, G


def point_pattern_analysis(shapefile, radii=None):
    """
    执行 Ripley's K 函数分析

    Parameters:
    -----------
    shapefile : str
        点数据 Shapefile 路径
    radii : array
        距离半径序列

    Returns:
    --------
    k_values : array
        K 函数值
    f_values : array
        F 函数值
    g_values : array
        G 函数值
    """
    gdf = gpd.read_file(shapefile)

    coords = np.array([(p.x, p.y) for p in gdf.geometry])

    if radii is None:
        max_dist = np.sqrt(np.sum((coords.max(axis=0) - coords.min(axis=0))**2)) / 2
        radii = np.linspace(0, max_dist / 3, 20)

    k_values = K(coords, radii)
    f_values = F(coords, radii)
    g_values = G(coords, radii)

    return k_values, f_values, g_values, radii


def print_ripley_summary(k_values, radii):
    """打印 Ripley's K 结果"""
    print("\n=== Ripley's K 函数分析 ===")
    print(f"点数: {len(k_values)}")
    print(f"距离范围: {radii.min():.2f} - {radii.max():.2f}")

    # 检查空间模式
    k_theoretical = radii ** 2 * np.pi * len(k_values) / len(k_values)

    # 在中间距离检查
    mid_idx = len(radii) // 2
    if k_values[mid_idx] > k_theoretical[mid_idx]:
        print("结论: 空间聚集模式")
    elif k_values[mid_idx] < k_theoretical[mid_idx]:
        print("结论: 空间分散模式")
    else:
        print("结论: 接近完全空间随机")


def main():
    if len(sys.argv) < 2:
        print("用法: python ripley_k.py <点数据shp>")
        print("示例: python ripley_k.py points.shp")
        sys.exit(1)

    shapefile = sys.argv[1]

    k_values, f_values, g_values, radii = point_pattern_analysis(shapefile)

    print_ripley_summary(k_values, radii)

    print(f"\n距离半径: {len(radii)} 个点")
    print(f"K值范围: {k_values.min():.2f} - {k_values.max():.2f}")


if __name__ == '__main__':
    main()