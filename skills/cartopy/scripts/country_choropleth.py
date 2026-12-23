"""
国家填色图模板 - Country Choropleth Template
使用 cartopy 为国家/地区填色
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import cartopy.io.shapereader as shpreader
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib import cm


def create_country_choropleth(
    country_values,  # dict: {'Country Name': value, ...}
    projection=None,
    title="Country Choropleth",
    figsize=(14, 8),
    cmap='viridis',
    edgecolor='white',
    linewidth=0.3,
    colorbar_label="Value",
    legend_title="",
    show_ocean=True,
    extent=None,
    save_path=None
):
    """
    创建国家填色图

    Parameters
    ----------
    country_values : dict
        国家名称和数值的字典
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    edgecolor : str
        边界颜色
    linewidth : float
        边界线宽
    colorbar_label : str
        颜色条标签
    legend_title : str
        图例标题
    show_ocean : bool
        是否显示海洋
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

    if show_ocean:
        ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

    # 获取自然地球国家数据
    countries = shpreader.natural_earth(
        resolution='110m',
        category='cultural',
        name='admin_0_countries'
    )

    # 如果返回的是路径，读取其中的几何体
    import os
    if isinstance(countries, os.PathLike):
        import geopandas as gpd
        gdf = gpd.read_file(countries)
        records = gdf.to_dict('records')
    else:
        records = list(countries)

    # 准备颜色映射
    values = list(country_values.values())
    vmin = min(values)
    vmax = max(values)
    norm = Normalize(vmin=vmin, vmax=vmax)
    cmap = cm.get_cmap(cmap)

    # 为每个国家填色
    for record in records:
        # Handle both geopandas and shapereader formats
        if hasattr(record, 'attributes'):
            name = record.attributes.get('NAME', '')
            geometry = record.geometry
        else:
            name = record.get('NAME', '')
            geometry = record.get('geometry')

        if name in country_values:
            value = country_values[name]
            color = cmap(norm(value))
            ax.add_geometries(
                [geometry],
                crs=ccrs.PlateCarree(),
                facecolor=color,
                edgecolor=edgecolor,
                linewidth=linewidth
            )
        else:
            # 未提供数值的国家使用默认颜色
            ax.add_geometries(
                [geometry],
                crs=ccrs.PlateCarree(),
                facecolor='#CCCCCC',
                edgecolor=edgecolor,
                linewidth=linewidth
            )

    # 颜色条
    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, orientation='vertical',
                       shrink=0.6, pad=0.02)
    cbar.set_label(colorbar_label, fontsize=11)
    if legend_title:
        cbar.set_title(legend_title)

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor='white')

    return fig, ax


def create_us_state_choropleth(
    state_values,  # dict: {'State Name': value, ...}
    projection=None,
    title="US State Choropleth",
    figsize=(12, 8),
    cmap='YlOrRd',
    edgecolor='white',
    linewidth=0.3,
    colorbar_label="Value",
    extent=None,
    save_path=None
):
    """
    创建美国州填色图

    Parameters
    ----------
    state_values : dict
        州名和数值的字典
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    cmap : str
        颜色映射
    edgecolor : str
        边界颜色
    linewidth : float
        边界线宽
    colorbar_label : str
        颜色条标签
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
        projection = ccrs.AlbersEqualArea(
            central_longitude=-96,
            central_latitude=23,
            standard_parallels=(29.5, 45.5)
        )

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    if extent:
        ax.set_extent(extent, crs=ccrs.PlateCarree())
    else:
        ax.set_extent([-130, -65, 20, 55], crs=ccrs.PlateCarree())

    ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
    ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')

    # 获取美国州数据
    states = shpreader.natural_earth(
        resolution='110m',
        category='cultural',
        name='admin_1_states_provinces'
    )

    # 过滤美国州
    us_states = [s for s in states if s.attributes['ADM0_A3'] == 'USA']

    values = list(state_values.values())
    vmin = min(values)
    vmax = max(values)
    norm = Normalize(vmin=vmin, vmax=vmax)
    cmap = cm.get_cmap(cmap)

    for state in us_states:
        name = state.attributes['name']
        if name in state_values:
            value = state_values[name]
            color = cmap(norm(value))
            ax.add_geometries(
                [state.geometry],
                crs=ccrs.PlateCarree(),
                facecolor=color,
                edgecolor=edgecolor,
                linewidth=linewidth
            )

    ax.coastlines(resolution='110m', linewidth=0.5)
    ax.add_feature(cfeature.BORDERS, linestyle='-', linewidth=0.5)

    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, orientation='vertical', shrink=0.6)
    cbar.set_label(colorbar_label, fontsize=11)

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建国家GDP填色图
    gdp_data = {
        'United States': 23000,
        'China': 18000,
        'Japan': 5000,
        'Germany': 4200,
        'India': 3400,
        'United Kingdom': 3100,
        'France': 2900,
        'Italy': 2100,
        'Brazil': 1900,
        'Canada': 1900,
    }

    fig, ax = create_country_choropleth(
        gdp_data,
        title="GDP by Country (Billion USD)",
        cmap='YlOrRd',
        colorbar_label="GDP (Billion USD)",
        save_path="country_choropleth.png"
    )
    plt.show()