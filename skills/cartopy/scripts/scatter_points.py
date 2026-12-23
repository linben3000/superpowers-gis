"""
散点图模板 - Scatter Points Template
使用 cartopy 在地图上绘制散点数据
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib import cm


def create_scatter_map(
    lons,
    lats,
    values=None,
    projection=None,
    title="Scatter Map",
    figsize=(10, 6),
    cmap='viridis',
    marker_size=50,
    alpha=0.7,
    colorbar_label="Value",
    show_coastlines=True,
    show_grid=True,
    extent=None,  # [lon_min, lon_max, lat_min, lat_max]
    save_path=None
):
    """
    在地图上创建散点图

    Parameters
    ----------
    lons : array-like
        经度数组
    lats : array-like
        纬度数组
    values : array-like, optional
        对应的数值，用于着色
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    marker_size : float
        标记大小
    alpha : float
        透明度
    colorbar_label : str
        颜色条标签
    show_coastlines : bool
        是否显示海岸线
    show_grid : bool
        是否显示网格
    extent : list, optional
        地图范围 [lon_min, lon_max, lat_min, lat_max]
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    if projection is None:
        projection = ccrs.PlateCarree()

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    # 设置地图范围
    if extent:
        ax.set_extent(extent, crs=ccrs.PlateCarree())
    else:
        ax.set_global()

    # 添加底图特征
    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

    if show_coastlines:
        ax.coastlines(resolution='110m', color='#333333', linewidth=0.5)

    # 绘制散点
    if values is not None:
        scatter = ax.scatter(
            lons, lats,
            c=values,
            cmap=cmap,
            s=marker_size,
            alpha=alpha,
            transform=ccrs.Geodetic(),
            edgecolors='white',
            linewidths=0.3
        )
        # 添加颜色条
        cbar = plt.colorbar(scatter, ax=ax, orientation='vertical',
                            shrink=0.7, pad=0.02)
        cbar.set_label(colorbar_label, fontsize=11)
    else:
        ax.scatter(
            lons, lats,
            c='red',
            s=marker_size,
            alpha=alpha,
            transform=ccrs.Geodetic(),
            edgecolors='white',
            linewidths=0.3
        )

    # 网格
    if show_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                          alpha=0.5, linestyle='--')
        gl.top_labels = False
        gl.right_labels = False

    # 标题
    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white', edgecolor='none')

    return fig, ax


def create_multi_group_scatter(
    groups,  # list of dicts: [{'lons':, 'lats':, 'values':, 'name':, 'color':}, ...]
    projection=None,
    title="Multi-Group Scatter",
    figsize=(12, 8),
    show_legend=True,
    save_path=None
):
    """
    创建多组散点的地图

    Parameters
    ----------
    groups : list of dict
        每组散点的数据字典列表
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    show_legend : bool
        是否显示图例
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    if projection is None:
        projection = ccrs.PlateCarree()

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=projection)
    ax.set_global()

    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
    ax.coastlines(resolution='110m', linewidth=0.5)

    handles = []
    for group in groups:
        lons = group['lons']
        lats = group['lats']
        values = group.get('values')
        name = group.get('name', 'Group')
        color = group.get('color')
        size = group.get('size', 50)

        if values is not None:
            scatter = ax.scatter(
                lons, lats,
                c=values,
                cmap=group.get('cmap', 'viridis'),
                s=size,
                alpha=group.get('alpha', 0.7),
                transform=ccrs.Geodetic(),
                label=name,
                edgecolors='white',
                linewidths=0.3
            )
        else:
            scatter = ax.scatter(
                lons, lats,
                c=color if color else 'red',
                s=size,
                alpha=group.get('alpha', 0.7),
                transform=ccrs.Geodetic(),
                label=name,
                edgecolors='white',
                linewidths=0.3
            )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                      alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    if show_legend and not groups[0].get('values'):
        ax.legend(loc='lower left', fontsize=10)

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建随机散点
    np.random.seed(42)
    n_points = 200
    lons = np.random.uniform(-180, 180, n_points)
    lats = np.random.uniform(-90, 90, n_points)
    values = np.random.rand(n_points) * 100

    fig, ax = create_scatter_map(
        lons, lats, values,
        title="Global Scatter Points",
        cmap='viridis',
        colorbar_label="Value",
        save_path="scatter_map.png"
    )
    plt.show()