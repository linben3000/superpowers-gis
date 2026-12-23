"""
填色网格图模板 - Pcolormesh Template
使用 cartopy 创建基于网格的填色图
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_pcolormesh_map(
    lon,
    lat,
    data,
    projection=None,
    title="Pcolormesh Map",
    figsize=(10, 7),
    cmap='viridis',
    vmin=None,
    vmax=None,
    colorbar_label="Value",
    show_coastlines=True,
    show_grid=True,
    extent=None,
    shading='auto',
    save_path=None
):
    """
    创建填色网格图 (pcolormesh)

    Parameters
    ----------
    lon : array
        经度坐标 (1D)
    lat : array
        纬度坐标 (1D)
    data : array-like (2D)
        数据数组 (lat x lon)
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    vmin, vmax : float
        颜色范围
    colorbar_label : str
        颜色条标签
    show_coastlines : bool
        是否显示海岸线
    show_grid : bool
        是否显示网格
    extent : list, optional
        地图范围
    shading : str
        着色方式 ('auto', 'nearest', 'flat')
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

    if extent:
        ax.set_extent(extent, crs=ccrs.PlateCarree())
    else:
        ax.set_global()

    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

    # pcolormesh 绘图
    mesh = ax.pcolormesh(
        lon, lat, data,
        cmap=cmap,
        vmin=vmin,
        vmax=vmax,
        transform=ccrs.PlateCarree(),
        shading=shading,
        zorder=1
    )

    # 颜色条
    cbar = plt.colorbar(mesh, ax=ax, orientation='vertical',
                      shrink=0.7, pad=0.02)
    cbar.set_label(colorbar_label, fontsize=11)

    if show_coastlines:
        ax.coastlines(resolution='110m', color='#333333', linewidth=0.5)

    if show_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                        alpha=0.5, linestyle='--')
        gl.top_labels = False
        gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white', edgecolor='none')

    return fig, ax


def create_discrete_pcolormesh(
    lon,
    lat,
    data,
    levels,
    projection=None,
    title="Discrete Pcolormesh",
    figsize=(10, 7),
    cmap='viridis',
    colorbar_label="Category",
    show_border=True,
    extent=None,
    save_path=None
):
    """
    创建离散分类填色图（如土地利用类型）

    Parameters
    ----------
    lon, lat : array
        经纬度坐标
    data : array
        分类数据（整数类别）
    levels : array
        类别边界
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    colorbar_label : str
        颜色条标签
    show_border : bool
        是否显示边界
    extent : list, optional
        地图范围
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    from matplotlib.colors import BoundaryNorm

    if projection is None:
        projection = ccrs.PlateCarree()

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    if extent:
        ax.set_extent(extent, crs=ccrs.PlateCarree())
    else:
        ax.set_global()

    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

    # 离散颜色规范
    norm = BoundaryNorm(levels, ncolors=cmap.N, extend='both')

    mesh = ax.pcolormesh(
        lon, lat, data,
        cmap=cmap,
        norm=norm,
        transform=ccrs.PlateCarree()
    )

    cbar = plt.colorbar(mesh, ax=ax, orientation='vertical',
                      shrink=0.7, label=colorbar_label)

    if show_border:
        ax.coastlines(resolution='110m', linewidth=0.5)

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建海温图
    # 创建网格
    lon = np.linspace(-180, 180, 360)
    lat = np.linspace(-90, 90, 180)
    lon_grid, lat_grid = np.meshgrid(lon, lat)

    # 模拟海温数据
    sst = 25 - 30 * ((lat_grid / 90) ** 2) + 5 * np.random.randn(180, 360)

    fig, ax = create_pcolormesh_map(
        lon, lat, sst,
        title="Sea Surface Temperature",
        cmap='RdYlBu_r',
        vmin=0,
        vmax=30,
        colorbar_label="SST (°C)",
        save_path="sst_pcolormesh.png"
    )
    plt.show()