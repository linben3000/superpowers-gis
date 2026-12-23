"""
矢量场模板 - Vector Field Template
使用 cartopy 创建风场/流场可视化（quiver, barbs, streamplot）
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_quiver_map(
    lon,
    lat,
    u,
    v,
    projection=None,
    title="Wind Field",
    figsize=(10, 7),
    cmap=None,
    scale=None,
    alpha=0.8,
    arrow_color='black',
    show_coastlines=True,
    extent=None,
    save_path=None
):
    """
    创建箭头矢量图 (quiver)

    Parameters
    ----------
    lon, lat : array
        经纬度坐标
    u, v : array
        风速分量 (东向和北向)
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str, optional
        颜色映射（基于风速）
    scale : float, optional
        箭头缩放因子
    alpha : float
        透明度
    arrow_color : str
        箭头颜色
    show_coastlines : bool
        是否显示海岸线
    extent : list, optional
        地图范围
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

    if show_coastlines:
        ax.coastlines(resolution='110m', linewidth=0.5)

    # 计算风速
    speed = np.sqrt(u**2 + v**2)

    if cmap:
        # 基于风速着色
        quiver = ax.quiver(
            lon, lat, u, v,
            speed,
            cmap=cmap,
            transform=ccrs.PlateCarree(),
            scale=scale,
            alpha=alpha,
            regrid_shape=20
        )
        cbar = plt.colorbar(quiver, ax=ax, orientation='vertical',
                           shrink=0.7, label='Wind Speed (m/s)')
    else:
        # 单一颜色
        quiver = ax.quiver(
            lon, lat, u, v,
            color=arrow_color,
            transform=ccrs.PlateCarree(),
            scale=scale,
            alpha=alpha,
            regrid_shape=20
        )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                      alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, ax


def create_barbs_map(
    lon,
    lat,
    u,
    v,
    projection=None,
    title="Wind Barbs",
    figsize=(10, 7),
    barb_color='black',
    show_coastlines=True,
    extent=None,
    skip_every=2,
    save_path=None
):
    """
    创建风羽图 (barbs)

    Parameters
    ----------
    lon, lat : array
        经纬度坐标
    u, v : array
        风速分量
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    barb_color : str
        风羽颜色
    show_coastlines : bool
        是否显示海岸线
    extent : list, optional
        地图范围
    skip_every : int
        采样间隔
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

    if show_coastlines:
        ax.coastlines(resolution='110m', linewidth=0.5)

    # 采样
    lon_sub = lon[::skip_every, ::skip_every]
    lat_sub = lat[::skip_every, ::skip_every]
    u_sub = u[::skip_every, ::skip_every]
    v_sub = v[::skip_every, ::skip_every]

    ax.barbs(
        lon_sub, lat_sub, u_sub, v_sub,
        transform=ccrs.PlateCarree(),
        color=barb_color,
        length=5.5,
        pivot='middle'
    )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                      alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, ax


def create_streamplot_map(
    lon,
    lat,
    u,
    v,
    projection=None,
    title="Stream Plot",
    figsize=(10, 7),
    density=1,
    color='wind',
    linewidth=1,
    show_coastlines=True,
    extent=None,
    save_path=None
):
    """
    创建流线图 (streamplot)

    Parameters
    ----------
    lon, lat : array
        经纬度坐标 (1D)
    u, v : array
        风速分量 (2D)
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    density : float
        流线密度
    color : str or array
        颜色（'wind' 基于风速，或指定颜色）
    linewidth : float
        线宽
    show_coastlines : bool
        是否显示海岸线
    extent : list, optional
        地图范围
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

    if show_coastlines:
        ax.coastlines(resolution='110m', linewidth=0.5)

    # 计算风速用于着色
    speed = np.sqrt(u**2 + v**2)

    if color == 'wind':
        stream = ax.streamplot(
            lon, lat, u, v,
            transform=ccrs.PlateCarree(),
            density=density,
            linewidth=linewidth,
            color=speed,
            cmap='viridis'
        )
        cbar = plt.colorbar(stream.lines, ax=ax, orientation='vertical',
                           shrink=0.7, label='Wind Speed (m/s)')
    else:
        stream = ax.streamplot(
            lon, lat, u, v,
            transform=ccrs.PlateCarree(),
            density=density,
            linewidth=linewidth,
            color=color
        )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                      alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建模拟风场
    # 创建网格
    lon = np.linspace(-180, 180, 73)
    lat = np.linspace(-90, 90, 37)
    lon_grid, lat_grid = np.meshgrid(lon, lat)

    # 生成模拟风速数据
    u = 10 * np.cos(lat_grid * np.pi / 30) + 5 * np.sin(lon_grid * np.pi / 20)
    v = 5 * np.sin(lat_grid * np.pi / 20) + 3 * np.cos(lon_grid * np.pi / 30)

    # 使用 quiver
    fig, ax = create_quiver_map(
        lon_grid, lat_grid, u, v,
        title="Global Wind Field (Quiver)",
        cmap='viridis',
        save_path="wind_quiver.png"
    )
    plt.show()

    # 使用 barbs
    fig, ax = create_barbs_map(
        lon_grid, lat_grid, u, v,
        title="Global Wind Field (Barbs)",
        skip_every=3,
        save_path="wind_barbs.png"
    )
    plt.show()