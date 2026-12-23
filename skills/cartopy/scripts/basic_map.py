"""
基础地图模板 - Basic Map Template
使用 cartopy 创建包含地理特征的基础地图
"""

import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_basic_map(
    projection=None,
    title="Basic Map",
    figsize=(10, 6),
    show_grid=True,
    show_coastline=True,
    show_borders=False,
    coastline_res='110m',
    land_color='#F5F5DC',
    ocean_color='#E6F3FF',
    save_path=None
):
    """
    创建基础地图

    Parameters
    ----------
    projection : ccrs.Projection, optional
        地图投影，默认使用 PlateCarree
    title : str
        地图标题
    figsize : tuple
        图形尺寸 (width, height)
    show_grid : bool
        是否显示网格线
    show_coastline : bool
        是否显示海岸线
    show_borders : bool
        是否显示国界
    coastline_res : str
        海岸线精度 ('110m', '50m', '10m')
    land_color : str
        陆地颜色
    ocean_color : str
        海洋颜色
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

    # 添加海洋和陆地
    if ocean_color:
        ax.add_feature(cfeature.OCEAN, facecolor=ocean_color)
    if land_color:
        ax.add_feature(cfeature.LAND, facecolor=land_color)

    # 添加海岸线
    if show_coastline:
        ax.coastlines(resolution=coastline_res, color='#333333', linewidth=0.5)

    # 添加国界
    if show_borders:
        ax.add_feature(cfeature.BORDERS, linestyle='--', linewidth=0.5)

    # 添加网格
    if show_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                          alpha=0.5, linestyle='--')
        gl.top_labels = False
        gl.right_labels = False

    # 设置标题
    if title:
        ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    # 保存
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white', edgecolor='none')

    return fig, ax


def create_regional_map(
    extent,  # [lon_min, lon_max, lat_min, lat_max]
    projection=None,
    title="Regional Map",
    figsize=(8, 8),
    **kwargs
):
    """
    创建区域地图

    Parameters
    ----------
    extent : list
        地图范围 [lon_min, lon_max, lat_min, lat_max]
    projection : ccrs.Projection, optional
        地图投影
    title : str
        地图标题
    figsize : tuple
        图形尺寸
    **kwargs
        其他参数传递给 create_basic_map

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    if projection is None:
        # 根据中心点选择合适的投影
        center_lon = (extent[0] + extent[1]) / 2
        center_lat = (extent[2] + extent[3]) / 2
        projection = ccrs.LambertConformal(
            central_longitude=center_lon,
            central_latitude=center_lat
        )

    fig, ax = create_basic_map(
        projection=projection,
        title=title,
        figsize=figsize,
        **kwargs
    )

    ax.set_extent(extent, crs=ccrs.PlateCarree())

    return fig, ax


if __name__ == "__main__":
    # 示例：创建全球地图
    fig, ax = create_basic_map(
        title="World Map",
        show_borders=True,
        save_path="world_map.png"
    )
    plt.show()

    # 示例：创建中国区域地图
    fig, ax = create_regional_map(
        extent=[73, 135, 18, 54],
        title="China Region",
        save_path="china_map.png"
    )
    plt.show()