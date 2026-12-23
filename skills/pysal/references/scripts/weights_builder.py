#!/usr/bin/env python3
"""空间权重构建脚本"""

import sys
import geopandas as gpd
import libpysal


def build_weights(shapefile, weight_type='queen', k=4, transform='r'):
    """
    构建空间权重矩阵

    Parameters:
    -----------
    shapefile : str
        输入 Shapefile 路径
    weight_type : str
        权重类型: 'queen', 'rook', 'knn'
    k : int
        K近邻数量 (仅 knn 有效)
    transform : str
        权重变换: 'r'=行标准, 'b'=二值, 'o'=原始

    Returns:
    --------
    w : libpysal.weights.W
        空间权重对象
    """
    gdf = gpd.read_file(shapefile)

    if weight_type.lower() == 'queen':
        w = libpysal.weights.Queen.from_dataframe(gdf)
    elif weight_type.lower() == 'rook':
        w = libpysal.weights.Rook.from_dataframe(gdf)
    elif weight_type.lower() == 'knn':
        w = libpysal.weights.KNN.from_dataframe(gdf, k=k)
    else:
        raise ValueError(f"不支持的权重类型: {weight_type}")

    if transform:
        w.transform = transform

    return w


def print_weights_summary(w):
    """打印权重摘要"""
    print(f"观测数: {w.n}")
    print(f"非零权重: {w.nonzero}")
    print(f"最小邻居: {w.min_neighbors}")
    print(f"最大邻居: {w.max_neighbors}")
    print(f"平均邻居: {w.mean_neighbors:.2f}")
    print(f"邻居数标准差: {w.sd:.2f}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python weights_builder.py <shapefile> [类型] [k] [变换]")
        print("示例: python weights_builder.py data.shp queen r")
        sys.exit(1)

    shapefile = sys.argv[1]
    weight_type = sys.argv[2] if len(sys.argv) > 2 else 'queen'
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    transform = sys.argv[4] if len(sys.argv) > 4 else 'r'

    w = build_weights(shapefile, weight_type, k, transform)
    print_weights_summary(w)
