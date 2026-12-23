"""
等值线图模板 - Contour Plot Template
使用 cartopy 创建等值线/填色图
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_contour_map(
    lon,
    lat,
    data,
    projection=None,
    title="Contour Plot",
    figsize=(10, 7),
    cmap='RdBu_r',
    levels=20,
    filled=True,
    contour_lines=True,
    contour_line_levels=10,
    colorbar_label="Value",
    show_coastlines=True,
    show_grid=True,
    extent=None,
    save_path=None
):
    """
    创建等值线/填色图

    Parameters
    ----------
    lon : array
        经度坐标 (1D 或 2D)
    lat : array
        纬度坐标 (1D 或 2D)
    data : array-like
        数据数组 (2D)
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    levels : int or array
        填色等值线级别
    filled : bool
        是否显示填色
    contour_lines : bool
        是否显示等值线
    contour_line_levels : int or array
        等值线级别
    colorbar_label : str
        颜色条标签
    show_coastlines : bool
        是否显示海岸线
    show_grid : bool
        是否显示网格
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

    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC', zorder=0)
    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF', zorder=0)

    # 填色等值线
    if filled:
        cf = ax.contourf(
            lon, lat, data,
            levels=levels,
            cmap=cmap,
            transform=ccrs.PlateCarree(),
            extend='both',
            zorder=1
        )
        cbar = plt.colorbar(cf, ax=ax, orientation='vertical',
                            shrink=0.7, pad=0.02)
        cbar.set_label(colorbar_label, fontsize=11)

    # 等值线
    if contour_lines:
        cs = ax.contour(
            lon, lat, data,
            levels=contour_line_levels,
            colors='black',
            linewidths=0.3,
            transform=ccrs.PlateCarree(),
            zorder=2
        )
        ax.clabel(cs, inline=True, fontsize=8, fmt='%.1f')

    if show_coastlines:
        ax.coastlines(resolution='110m', color='#333333', linewidth=0.5, zorder=3)

    if show_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                          alpha=0.5, linestyle='--', zorder=4)
        gl.top_labels = False
        gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white', edgecolor='none')

    return fig, ax


def create_temperature_anomaly_map(
    lon,
    lat,
    temp_anomaly,
    projection=None,
    title="Temperature Anomaly",
    figsize=(10, 7),
    save_path=None
):
    """
    创建温度异常图（使用 diverging colormap）

    Parameters
    ----------
    lon : array
        经度坐标
    lat : array
        纬度坐标
    temp_anomaly : array
        温度异常数据
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    import matplotlib.colors as mcolors

    # 自动确定 levels 以对称分布
    vmax = max(abs(temp_anomaly.min()), abs(temp_anomaly.max()))
    levels = np.linspace(-vmax, vmax, 21)

    fig, ax = create_contour_map(
        lon, lat, temp_anomaly,
        projection=projection,
        title=title,
        figsize=figsize,
        cmap='RdBu_r',
        levels=levels,
        filled=True,
        contour_lines=True,
        contour_line_levels=np.linspace(-vmax, vmax, 11),
        colorbar_label="Temperature Anomaly (°C)",
        save_path=save_path
    )

    return fig, ax


def create_precipitation_map(
    lon,
    lat,
    precipitation,
    projection=None,
    title="Precipitation",
    figsize=(10, 7),
    save_path=None
):
    """
    创建降水图（使用 sequential colormap）

    Parameters
    ----------
    lon : array
        经度坐标
    lat : array
        纬度坐标
    precipitation : array
        降水量数据
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    # 对数级别（降水通常使用对数刻度）
    levels = np.logspace(-1, 2, 21)

    fig, ax = create_contour_map(
        lon, lat, precipitation,
        projection=projection,
        title=title,
        figsize=figsize,
        cmap='Blues',
        levels=levels,
        filled=True,
        contour_lines=True,
        colorbar_label="Precipitation (mm)",
        save_path=save_path
    )

    return fig, ax


if __name__ == "__main__":
    # 示例：创建模拟温度异常图
    # 创建网格
    lon = np.linspace(-180, 180, 360)
    lat = np.linspace(-90, 90, 180)
    lon_grid, lat_grid = np.meshgrid(lon, lat)

    # 生成模拟温度异常数据
    data = (np.sin(lon_grid * np.pi / 60) *
            np.cos(lat_grid * np.pi / 30) +
            0.3 * np.random.randn(180, 360))

    fig, ax = create_contour_map(
        lon, lat, data,
        title="Temperature Anomaly",
        cmap='RdBu_r',
        colorbar_label="Anomaly (°C)",
        save_path="contour_map.png"
    )
    plt.show()