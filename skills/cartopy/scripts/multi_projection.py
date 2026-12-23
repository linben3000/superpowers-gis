"""
多投影对比模板 - Multi-Projection Template
使用 cartopy 展示同一数据在不同投影下的效果
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


# 常用投影字典
COMMON_PROJECTIONS = {
    'PlateCarree': ccrs.PlateCarree(),
    'Mercator': ccrs.Mercator(),
    'Miller': ccrs.Miller(),
    'Mollweide': ccrs.Mollweide(central_longitude=0),
    'Robinson': ccrs.Robinson(central_longitude=0),
    'Orthographic': ccrs.Orthographic(central_longitude=0, central_latitude=0),
    'EqualEarth': ccrs.EqualEarth(central_longitude=0),
    'LambertConformal': ccrs.LambertConformal(central_longitude=-96, central_latitude=39),
}


def create_multi_projection_comparison(
    data_func,
    projection_names=None,
    nrows=2,
    ncols=4,
    title="Multi-Projection Comparison",
    figsize=(16, 8),
    show_colorbar=True,
    extent=None,
    save_path=None
):
    """
    创建多投影对比图

    Parameters
    ----------
    data_func : callable
        函数，接收 (lon, lat, projection) 参数，返回绘图对象
    projection_names : list, optional
        要展示的投影名称列表
    nrows, ncols : int
        子图行列数
    title : str
        总标题
    figsize : tuple
        图形尺寸
    show_colorbar : bool
        是否显示颜色条
    extent : list, optional
        地图范围
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, axes : tuple
        图形和坐标轴对象列表
    """
    if projection_names is None:
        projection_names = list(COMMON_PROJECTIONS.keys())[:nrows * ncols]

    fig = plt.figure(figsize=figsize)
    fig.suptitle(title, fontsize=16, fontweight='bold', y=0.98)

    axes = []
    for idx, proj_name in enumerate(projection_names):
        if proj_name not in COMMON_PROJECTIONS:
            continue

        projection = COMMON_PROJECTIONS[proj_name]
        ax = fig.add_subplot(nrows, ncols, idx + 1, projection=projection)

        if extent:
            ax.set_extent(extent, crs=ccrs.PlateCarree())
        else:
            ax.set_global()

        ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
        ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
        ax.coastlines(resolution='110m', linewidth=0.3)

        ax.set_title(proj_name, fontsize=10)

        axes.append(ax)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, axes


def create_contour_multi_projection(
    lon,
    lat,
    data,
    projection_names=None,
    nrows=2,
    ncols=4,
    title="Contour Multi-Projection",
    figsize=(16, 8),
    cmap='RdBu_r',
    levels=15,
    colorbar_label="Value",
    save_path=None
):
    """
    创建等值线的多投影对比

    Parameters
    ----------
    lon, lat : array
        经纬度坐标
    data : array
        数据数组
    projection_names : list, optional
        投影名称列表
    nrows, ncols : int
        子图行列数
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    levels : int
        等值线级别数
    colorbar_label : str
        颜色条标签
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, axes : tuple
        图形和坐标轴对象
    """
    if projection_names is None:
        projection_names = ['PlateCarree', 'Mollweide', 'Robinson',
                           'Orthographic', 'Mercator', 'Miller',
                           'EqualEarth', 'LambertConformal'][:nrows * ncols]

    fig = plt.figure(figsize=figsize)
    fig.suptitle(title, fontsize=16, fontweight='bold', y=0.98)

    vmin = data.min()
    vmax = data.max()

    for idx, proj_name in enumerate(projection_names):
        if proj_name not in COMMON_PROJECTIONS:
            continue

        projection = COMMON_PROJECTIONS[proj_name]
        ax = fig.add_subplot(nrows, ncols, idx + 1, projection=projection)
        ax.set_global()

        ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
        ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

        cf = ax.contourf(
            lon, lat, data,
            levels=levels,
            cmap=cmap,
            transform=ccrs.PlateCarree(),
            extend='both'
        )

        ax.coastlines(resolution='110m', linewidth=0.3)
        ax.set_title(proj_name, fontsize=10)

    # 添加共享颜色条
    fig.subplots_adjust(right=0.85)
    cbar_ax = fig.add_axes([0.88, 0.15, 0.02, 0.7])
    cbar = fig.colorbar(cf, cax=cbar_ax)
    cbar.set_label(colorbar_label, fontsize=10)

    plt.tight_layout(rect=[0, 0, 0.83, 0.95])

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建散点的多投影对比
    np.random.seed(42)
    n_points = 300
    lons = np.random.uniform(-180, 180, n_points)
    lats = np.random.uniform(-90, 90, n_points)
    values = np.random.rand(n_points) * 100

    # 使用 contour 的多投影
    lon = np.linspace(-180, 180, 72)
    lat = np.linspace(-90, 90, 36)
    lon_grid, lat_grid = np.meshgrid(lon, lat)
    data = np.sin(lon_grid * np.pi / 30) * np.cos(lat_grid * np.pi / 30)

    fig, ax = create_contour_multi_projection(
        lon, lat, data,
        title="Temperature Distribution - Multiple Projections",
        cmap='RdBu_r',
        colorbar_label="Temperature",
        save_path="multi_projection.png"
    )
    plt.show()