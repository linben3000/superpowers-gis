"""
区域地图模板 - Regional Map Template
使用 cartopy 创建特定区域的详细地图
"""

import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


# 常用区域定义
REGIONS = {
    'china': {
        'extent': [73, 135, 18, 54],
        'projection': lambda: ccrs.LambertConformal(
            central_longitude=105,
            central_latitude=35,
            standard_parallels=(25, 47)
        ),
        'name': 'China'
    },
    'us': {
        'extent': [-130, -65, 20, 55],
        'projection': lambda: ccrs.AlbersEqualArea(
            central_longitude=-96,
            central_latitude=23,
            standard_parallels=(29.5, 45.5)
        ),
        'name': 'United States'
    },
    'europe': {
        'extent': [-25, 45, 30, 72],
        'projection': lambda: ccrs.LambertConformal(
            central_longitude=10,
            central_latitude=50,
            standard_parallels=(35, 65)
        ),
        'name': 'Europe'
    },
    'asia': {
        'extent': [60, 150, -10, 60],
        'projection': lambda: ccrs.LambertConformal(
            central_longitude=105,
            central_latitude=25,
            standard_parallels=(15, 40)
        ),
        'name': 'Asia'
    },
    'pacific': {
        'extent': [100, 180, -60, 60],
        'projection': lambda: ccrs.Mercator(),
        'name': 'Pacific'
    },
    'atlantic': {
        'extent': [-100, 20, -60, 60],
        'projection': lambda: ccrs.Mercator(),
        'name': 'Atlantic'
    }
}


def create_regional_map(
    region_key=None,
    extent=None,
    projection=None,
    title="Regional Map",
    figsize=(10, 8),
    resolution='110m',
    show_coastlines=True,
    show_borders=True,
    show_rivers=False,
    show_lakes=True,
    land_color='#F5F5DC',
    ocean_color='#E6F3FF',
    coastline_color='#333333',
    border_color='#666666',
    show_grid=True,
    grid_interval=None,
    save_path=None
):
    """
    创建区域地图

    Parameters
    ----------
    region_key : str, optional
        预定义区域键 ('china', 'us', 'europe', 等)
    extent : list, optional
        自定义范围 [lon_min, lon_max, lat_min, lat_max]
    projection : ccrs.Projection, optional
        自定义投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    resolution : str
        地理特征精度 ('110m', '50m', '10m')
    show_coastlines : bool
        显示海岸线
    show_borders : bool
        显示国界
    show_rivers : bool
        显示河流
    show_lakes : bool
        显示湖泊
    land_color : str
        陆地颜色
    ocean_color : str
        海洋颜色
    coastline_color : str
        海岸线颜色
    border_color : str
        国界颜色
    show_grid : bool
        显示网格
    grid_interval : tuple, optional
        网格间隔 (lon_interval, lat_interval)
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    # 确定范围和投影
    if region_key and region_key in REGIONS:
        region = REGIONS[region_key]
        extent = region['extent']
        if projection is None:
            projection = region['projection']()
        if title == "Regional Map":
            title = region['name']
    elif extent is None:
        extent = [-180, 180, -90, 90]

    if projection is None:
        center_lon = (extent[0] + extent[1]) / 2
        center_lat = (extent[2] + extent[3]) / 2
        projection = ccrs.LambertConformal(
            central_longitude=center_lon,
            central_latitude=center_lat
        )

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    # 设置范围
    ax.set_extent(extent, crs=ccrs.PlateCarree())

    # 添加地理特征
    if ocean_color:
        ax.add_feature(cfeature.OCEAN, facecolor=ocean_color)
    if land_color:
        ax.add_feature(cfeature.LAND, facecolor=land_color)

    if show_coastlines:
        ax.coastlines(resolution=resolution, color=coastline_color, linewidth=0.5)

    if show_borders:
        ax.add_feature(cfeature.BORDERS, linestyle='-',
                      edgecolor=border_color, linewidth=0.5)

    if show_rivers:
        ax.add_feature(cfeature.RIVERS, edgecolor='#4A90D9', linewidth=0.3)

    if show_lakes:
        ax.add_feature(cfeature.LAKES, facecolor=ocean_color, edgecolor='#4A90D9',
                       linewidth=0.3)

    # 网格
    if show_grid:
        if grid_interval:
            gl = ax.gridlines(draw_labels=True,
                            xlocs=range(-180, 181, grid_interval[0]),
                            ylocs=range(-90, 91, grid_interval[1]),
                            linewidth=0.3, color='gray', alpha=0.5)
        else:
            gl = ax.gridlines(draw_labels=True, linewidth=0.3,
                            color='gray', alpha=0.5)
        gl.top_labels = False
        gl.right_labels = False
        gl.xlabel_style = {'size': 8}
        gl.ylabel_style = {'size': 8}

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, ax


def create_china_map(
    title="China Map",
    figsize=(10, 8),
    show_rivers=True,
    show_borders=True,
    resolution='50m',
    save_path=None
):
    """
    创建中国区域地图（便捷函数）
    """
    return create_regional_map(
        region_key='china',
        title=title,
        figsize=figsize,
        resolution=resolution,
        show_rivers=show_rivers,
        show_borders=show_borders,
        save_path=save_path
    )


def create_us_map(
    title="United States Map",
    figsize=(12, 8),
    show_states=True,
    resolution='50m',
    save_path=None
):
    """
    创建美国区域地图（便捷函数）
    """
    fig, ax = create_regional_map(
        region_key='us',
        title=title,
        figsize=figsize,
        resolution=resolution,
        show_borders=show_states,
        save_path=save_path
    )
    return fig, ax


if __name__ == "__main__":
    # 示例：创建中国地图
    fig, ax = create_china_map(
        title="China Regional Map",
        show_rivers=True,
        save_path="china_map.png"
    )
    plt.show()

    # 示例：创建美国地图
    fig, ax = create_us_map(
        title="United States",
        save_path="us_map.png"
    )
    plt.show()

    # 示例：创建欧洲地图
    fig, ax = create_regional_map(
        region_key='europe',
        title="Europe",
        save_path="europe_map.png"
    )
    plt.show()