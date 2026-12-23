#!/usr/bin/env python3
"""分隔度指数计算脚本"""

import sys
import geopandas as gpd
from segregation import Dissim, SpatialDissim, Gini, Entropy
from segregation.batch import batch_compute_singlegroup


def compute_segregation(gdf, group_var, total_var, index_type='dissim', permutations=999):
    """
    计算分隔度指数

    Parameters:
    -----------
    gdf : GeoDataFrame
        输入数据
    group_var : str
        分组变量
    total_var : str
        总人口变量
    index_type : str
        指数类型: 'dissim', 'spatial_dissim', 'gini', 'entropy'
    permutations : int
        置换检验次数

    Returns:
    --------
    index : segregation index object
    """
    if index_type == 'dissim':
        idx = Dissim(gdf, group_var, total_var, permutations=permutations)
    elif index_type == 'spatial_dissim':
        idx = SpatialDissim(gdf, group_var, total_var, permutations=permutations)
    elif index_type == 'gini':
        idx = Gini(gdf, group_var, total_var, permutations=permutations)
    elif index_type == 'entropy':
        idx = Entropy(gdf, group_var, total_var, permutations=permutations)
    else:
        raise ValueError(f"不支持的指数类型: {index_type}")

    return idx


def print_segregation_summary(idx, group_var, index_type):
    """打印分隔度结果"""
    print(f"\n=== {index_type} 分隔度 (组: {group_var}) ===")
    print(f"指数值: {idx.statistic:.4f}")

    if hasattr(idx, 'p_sim'):
        print(f"P-value (置换): {idx.p_sim:.4f}")

    if hasattr(idx, 'confidence'):
        print(f"置信区间: {idx.confidence}")


def main():
    if len(sys.argv) < 4:
        print("用法: python segregation_index.py <shapefile> <分组变量> <总数变量> [类型]")
        print("示例: python segregation_index.py data.shp BLACK TOT_POP")
        sys.exit(1)

    shapefile = sys.argv[1]
    group_var = sys.argv[2]
    total_var = sys.argv[3]
    index_type = sys.argv[4] if len(sys.argv) > 4 else 'dissim'

    gdf = gpd.read_file(shapefile)

    idx = compute_segregation(gdf, group_var, total_var, index_type)
    print_segregation_summary(idx, group_var, index_type)


if __name__ == '__main__':
    main()