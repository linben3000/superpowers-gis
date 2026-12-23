#!/usr/bin/env python3
"""空间回归模型脚本"""

import sys
import geopandas as gpd
import libpysal
from spreg import OLS, ML_Lag, ML_Error


def spatial_regression(shapefile, y_var, x_vars, model_type='lag', weight_type='queen'):
    """
    执行空间回归

    Parameters:
    -----------
    shapefile : str
        输入数据
    y_var : str
        因变量
    x_vars : list
        自变量列表
    model_type : str
        模型类型: 'ols', 'lag', 'error'
    weight_type : str
        权重类型

    Returns:
    --------
    model : spreg model
    """
    gdf = gpd.read_file(shapefile)

    y = gdf[y_var].values
    X = gdf[x_vars].values

    w = libpysal.weights.Queen.from_dataframe(gdf)
    w.transform = 'r'

    if model_type == 'ols':
        model = OLS(y, X, name_y=y_var, name_x=x_vars)
    elif model_type == 'lag':
        model = ML_Lag(y, X, w=w, name_y=y_var, name_x=x_vars)
    elif model_type == 'error':
        model = ML_Error(y, X, w=w, name_y=y_var, name_x=x_vars)
    else:
        raise ValueError(f"不支持的模型类型: {model_type}")

    return model


def print_regression_summary(model, model_type):
    """打印回归结果"""
    print(f"\n=== {model_type.upper()} 回归结果 ===")
    print(f"R²: {model.r2:.4f}")
    print(f"Adj R²: {model.adj_r2:.4f}")

    if hasattr(model, 'logll'):
        print(f"Log Likelihood: {model.logll:.4f}")
        print(f"AIC: {model.aic:.4f}")

    print("\n系数:")
    for name, coef in zip(model.name_x, model.betas):
        print(f"  {name}: {coef:.4f}")

    if hasattr(model, 'rho'):
        print(f"\n空间滞后系数 (rho): {model.rho:.4f}")
    if hasattr(model, 'lambda'):
        print(f"空间误差系数 (lambda): {model.lambda:.4f}")


def main():
    if len(sys.argv) < 4:
        print("用法: python spatial_regression.py <shapefile> <因变量> <自变量1> [自变量2 ...]")
        print("示例: python spatial_regression.py columbus.shp CRIME HOVAL INC")
        sys.exit(1)

    shapefile = sys.argv[1]
    y_var = sys.argv[2]
    x_vars = sys.argv[3:]

    model = spatial_regression(shapefile, y_var, x_vars, model_type='lag')
    print_regression_summary(model, 'lag')


if __name__ == '__main__':
    main()