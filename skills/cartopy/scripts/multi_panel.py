"""
多面板模板 - Multi-Panel Template
使用 cartopy 创建多面板布局的地图
"""

import numpy as np
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_multi_panel_maps(
    panel_configs,  # list of dict: {'projection':, 'title':, 'data':, ...}
    nrows=None,
    ncols=None,
    title="Multi-Panel Maps",
    figsize=None,
    common_cbar=False,
    cbar_label="",
    save_path=None
):
    """
    创建多面板地图布局

    Parameters
    ----------
    panel_configs : list of dict
        每个面板的配置列表
    nrows, ncols : int
        行数和列数
    title : str
        总标题
    figsize : tuple, optional
        图形尺寸
    common_cbar : bool
        是否使用共享颜色条
    cbar_label : str
        颜色条标签
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, axes : tuple
        图形和坐标轴对象列表
    """
    n_panels = len(panel_configs)

    if nrows is None and ncols is None:
        ncols = min(3, n_panels)
        nrows = (n_panels + ncols - 1) // ncols
    elif nrows is None:
        nrows = (n_panels + ncols - 1) // ncols
    elif ncols is None:
        ncols = (n_panels + nrows - 1) // nrows

    if figsize is None:
        figsize = (4 * ncols, 3 * nrows)

    fig = plt.figure(figsize=figsize)
    fig.suptitle(title, fontsize=16, fontweight='bold', y=0.98)

    axes = []
    for idx, config in enumerate(panel_configs):
        ax = fig.add_subplot(nrows, ncols, idx + 1,
                          projection=config.get('projection', ccrs.PlateCarree()))

        extent = config.get('extent')
        if extent:
            ax.set_extent(extent, crs=ccrs.PlateCarree())
        else:
            ax.set_global()

        # 底图
        if config.get('show_ocean', True):
            ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
        if config.get('show_land', True):
            ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')

        ax.coastlines(resolution='110m', linewidth=0.3)

        # 数据
        data = config.get('data')
        if data is not None:
            lon, lat, z = data
            cmap = config.get('cmap', 'viridis')
            mesh = ax.contourf(
                lon, lat, z,
                levels=config.get('levels', 20),
                cmap=cmap,
                transform=ccrs.PlateCarree()
            )
            axes.append((ax, mesh))

        ax.set_title(config.get('title', f'Panel {idx+1}'), fontsize=10)

        # 网格
        if config.get('show_grid', True):
            gl = ax.gridlines(draw_labels=False, linewidth=0.2,
                         color='gray', alpha=0.5, linestyle='--')
            gl.top_labels = False
            gl.right_labels = False

        axes.append(ax)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    # 共享颜色条
    if common_cbar and axes and len(axes[0]) > 1:
        fig.subplots_adjust(right=0.85)
        cbar_ax = fig.add_axes([0.88, 0.15, 0.02, 0.7])
        _, mesh = axes[0]
        cbar = fig.colorbar(mesh, cax=cbar_ax)
        cbar.set_label(cbar_label)

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, axes


def create_projection_grid(
    projections,  # dict: {name: projection, ...}
    data=None,
    title="Projection Grid",
    ncols=3,
    figsize=None,
    show_data=True,
    save_path=None
):
    """
    创建投影网格图

    Parameters
    ----------
    projections : dict
        投影名称和���象的字典
    data : tuple, optional
        (lon, lat, z) 数据
    title : str
        标题
    ncols : int
        列数
    figsize : tuple, optional
        图形尺寸
    show_data : bool
        是否显示数据
    save_path : str, optional
        保存路径

    Returns
    -------
    fig, axes : tuple
        图形和坐标轴列表
    """
    n_panels = len(projections)

    if figsize is None:
        figsize = (4 * ncols, 3 * ((n_panels + ncols - 1) // ncols))

    fig = plt.figure(figsize=figsize)
    fig.suptitle(title, fontsize=16, fontweight='bold', y=0.98)

    for idx, (name, proj) in enumerate(projections.items()):
        ax = fig.add_subplot(
            (n_panels + ncols - 1) // ncols,
            ncols,
            idx + 1,
            projection=proj
        )
        ax.set_global()

        ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
        ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')
        ax.coastlines(resolution='110m', linewidth=0.3)

        if show_data and data is not None:
            lon, lat, z = data
            mesh = ax.contourf(
                lon, lat, z,
                levels=15,
                cmap='RdBu_r',
                transform=ccrs.PlateCarree(),
                alpha=0.7
            )

        ax.set_title(name, fontsize=10)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：创建 2x2 多面板地图
    panel_configs = [
        {
            'projection': ccrs.PlateCarree(),
            'title': 'PlateCarree',
            'extent': [-180, 180, -90, 90]
        },
        {
            'projection': ccrs.Mollweide(),
            'title': 'Mollweide'
        },
        {
            'projection': ccrs.Orthographic(),
            'title': 'Orthographic'
        },
        {
            'projection': ccrs.Robinson(),
            'title': 'Robinson'
        }
    ]

    # 创建示例数据
    lon = np.linspace(-180, 180, 72)
    lat = np.linspace(-90, 90, 36)
    lon_grid, lat_grid = np.meshgrid(lon, lat)
    data = np.sin(lon_grid * np.pi / 30) * np.cos(lat_grid * np.pi / 30)

    fig, axes = create_multi_panel_maps(
        panel_configs,
        nrows=2, ncols=2,
        title="Map Projections Comparison",
        save_path="multi_panel.png"
    )
    plt.show()