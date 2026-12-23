"""
暗色主题模板 - Dark Theme Template
使用 cartopy 创建适合演示/大屏的暗色主题地图
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


# 暗色主题配色方案
DARK_THEME = {
    'facecolor': '#1E1E2E',
    'axes_facecolor': '#1E1E2E',
    'text_color': '#E2E8F0',
    'edge_color': '#4A5568',
    'ocean': '#2D3748',
    'land': '#2D3748',
    'coastline': '#A0AEC0',
    'borders': '#718096',
    'grid': '#4A5568',
    'cbar_edgecolor': '#4A5568',
    'cbar_label_color': '#E2E8F0',
    'title_color': '#FFFFFF',
}


def create_dark_map(
    projection=None,
    title="Dark Theme Map",
    figsize=(10, 7),
    theme=None,
    show_coastlines=True,
    show_borders=True,
    show_grid=True,
    save_path=None
):
    """
    创建暗色主题地图

    Parameters
    ----------
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    theme : dict, optional
        主题配色
    show_coastlines : bool
        显示海岸线
    show_borders : bool
        显示国界
    show_grid : bool
        显示网格
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴对象
    """
    if theme is None:
        theme = DARK_THEME

    if projection is None:
        projection = ccrs.PlateCarree()

    # 设置 matplotlib 样式
    plt.rcParams.update({
        'figure.facecolor': theme['facecolor'],
        'axes.facecolor': theme['axes_facecolor'],
        'text.color': theme['text_color'],
        'axes.labelcolor': theme['text_color'],
        'xtick.color': theme['text_color'],
        'ytick.color': theme['text_color'],
    })

    fig = plt.figure(figsize=figsize, facecolor=theme['facecolor'])
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    # 暗色底图
    ax.set_facecolor(theme['ocean'])

    # 陆地和海洋
    ax.add_feature(cfeature.LAND, facecolor=theme['land'])
    ax.add_feature(cfeature.OCEAN, facecolor=theme['ocean'])

    if show_coastlines:
        ax.coastlines(resolution='110m', color=theme['coastline'], linewidth=0.5)

    if show_borders:
        ax.add_feature(cfeature.BORDERS, linestyle='--',
                      edgecolor=theme['borders'], linewidth=0.3)

    if show_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3,
                        color=theme['grid'], alpha=0.5, linestyle='--')
        gl.top_labels = False
        gl.right_labels = False
        gl.xlabel_style = {'color': theme['text_color']}
        gl.ylabel_style = {'color': theme['text_color']}

    ax.set_title(title, fontsize=14, fontweight='bold',
                 color=theme['title_color'])

    # 边框颜色
    ax.spines['geo'].set_edgecolor(theme['edge_color'])

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor=theme['facecolor'], edgecolor='none')

    return fig, ax


def create_dark_scatter_map(
    lons,
    lats,
    values=None,
    projection=None,
    title="Dark Theme Scatter",
    figsize=(10, 7),
    cmap='viridis',
    marker_size=50,
    alpha=0.8,
    theme=None,
    save_path=None
):
    """
    创建暗色主题散点图
    """
    if theme is None:
        theme = DARK_THEME

    if projection is None:
        projection = ccrs.PlateCarree()

    plt.rcParams.update({
        'figure.facecolor': theme['facecolor'],
        'axes.facecolor': theme['axes_facecolor'],
        'text.color': theme['text_color'],
        'axes.labelcolor': theme['text_color'],
    })

    fig = plt.figure(figsize=figsize, facecolor=theme['facecolor'])
    ax = fig.add_subplot(1, 1, 1, projection=projection)

    ax.set_facecolor(theme['ocean'])
    ax.add_feature(cfeature.LAND, facecolor=theme['land'])
    ax.coastlines(resolution='110m', color=theme['coastline'], linewidth=0.5)

    # 散点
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
        cbar = plt.colorbar(scatter, ax=ax, orientation='vertical',
                           shrink=0.7, pad=0.02,
                           facecolor=theme['axes_facecolor'])
        cbar.ax.yaxis.set_tick_params(color=theme['text_color'])
        cbar.outline.set_edgecolor(theme['cbar_edgecolor'])
    else:
        ax.scatter(
            lons, lats,
            c='red',
            s=marker_size,
            alpha=alpha,
            transform=ccrs.Geodetic()
        )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3,
                    color=theme['grid'], alpha=0.3)
    gl.top_labels = False
    gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold',
                 color=theme['title_color'])

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight',
                    facecolor=theme['facecolor'])

    return fig, ax


if __name__ == "__main__":
    # 示例：暗色主题地图
    fig, ax = create_dark_map(
        title="Dark Theme Map",
        save_path="dark_map.png"
    )
    plt.show()

    # 示例：暗色散点图
    np.random.seed(42)
    lons = np.random.uniform(-180, 180, 100)
    lats = np.random.uniform(-90, 90, 100)
    values = np.random.rand(100) * 100

    fig, ax = create_dark_scatter_map(
        lons, lats, values,
        title="Dark Theme - Data Points",
        cmap='plasma',
        save_path="dark_scatter.png"
    )
    plt.show()