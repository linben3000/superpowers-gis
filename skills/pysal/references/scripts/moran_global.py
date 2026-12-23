#!/usr/bin/env python3
"""全局 Moran's I 统计脚本"""

import sys
import geopandas as gpd
import libpysal
from esda import Moran


def moran_global(shapefile, variable, weight_type='queen', permutations=999):
    """
    计算全局 Moran's I

    Parameters:
    -----------
    shapefile : str
        输入 Shapefile 路径
    variable : str
        分析变量名
    weight_type : str
        权重类型: 'queen', 'rook', 'knn'
    permutations : int
        置换检验次数

    Returns:
    --------
    moran : esda.Moran
        Moran's I 结果对象
    """
    gdf = gpd.read_file(shapefile)
    y = gdf[variable].values

    if weight_type == 'queen':
        w = libpysal.weights.Queen.from_dataframe(gdf)
    elif weight_type == 'rook':
        w = libpysal.weights.Rook.from_dataframe(gdf)
    else:
        w = libpysal.weights.KNN.from_dataframe(gdf, k=4)

    w.transform = 'r'

    moran = Moran(y, w, permutations=permutations)

    return moran


def print_moran_results(moran, variable):
    """打印 Moran's I 结果"""
    print(f"\n=== {variable} 全局 Moran's I ===")
    print(f"Moran's I: {moran.I:.4f}")
    print(f"期望值 E[I]: {moran.EI:.4f}")
    print(f"方差 V[I]: {moran.VI_norm:.4f}")
    print(f"Z-score: {moran.z_norm:.4f}")
    print(f"P-value (正态): {moran.p_norm:.4f}")
    print(f"P-value (置换): {moran.p_sim:.4f}")

    if moran.p_sim < 0.05:
        if moran.I > 0:
            print("结论: 显著空间聚集")
        else:
            print("结论: 显著空间分散")
    else:
        print("结论: 无显著空间自相关")


def main():
    if len(sys.argv) < 3:
        print("用法: python moran_global.py <shapefile> <变量> [权重类型] [置换次数]")
        print("示例: python moran_global.py columbus.shp CRIME queen 999")
        sys.exit(1)

    shapefile = sys.argv[1]
    variable = sys.argv[2]
    weight_type = sys.argv[3] if len(sys.argv) > 3 else 'queen'
    permutations = int(sys.argv[4]) if len(sys.argv) > 4 else 999

    moran = moran_global(shapefile, variable, weight_type, permutations)
    print_moran_results(moran, variable)


if __name__ == '__main__':
    main()