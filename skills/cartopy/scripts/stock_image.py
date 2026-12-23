"""
底图图像模板 - Stock Image Template
使用 cartopy 的 stock_img() 和图片底图
"""

import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.pyplot as plt


def create_stock_image_map(
    projection=None,
    title="Map with Stock Image",
    figsize=(10, 7),
    add_coastlines=True,
    add_borders=False,
    add_grid=False,
    save_path=None
):
    """
    使用 stock_img() 创建带底图的地图

    Parameters
    ----------
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    add_coastlines : bool
        是否叠加海岸线
    add_borders : bool
        是否叠加国界
    add_grid : bool
        是否添加网格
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

    # 添加底图图像
    ax.stock_img()

    # 叠加海岸线
    if add_coastlines:
        ax.coastlines(resolution='110m', color='black', linewidth=0.8)

    # 叠加国界
    if add_borders:
        ax.add_feature(cfeature.BORDERS, linestyle='--', color='gray')

    # 网格
    if add_grid:
        gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='gray',
                        alpha=0.5, linestyle='--')
        gl.top_labels = False
        gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


def create_stacked_layers(
    layers,  # list of (data, transform, cmap, alpha) tuples
    projection=None,
    title="Stacked Layers",
    figsize=(10, 7),
    base_image=True,
    save_path=None
):
    """
    创建多层叠加地图

    Parameters
    ----------
    layers : list
        图层列表，每项 (x, y, z, transform, cmap, alpha)
    projection : ccrs.Projection
        地图投影
    title : str
        标题
    figsize : tuple
        图形尺寸
    base_image : bool
        是否使用底图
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

    # 底图
    if base_image:
        ax.stock_img()
    else:
        ax.add_feature(cfeature.LAND, facecolor='#F5F5DC')
        ax.add_feature(cfeature.OCEAN, facecolor='#E6F3FF')

    ax.coastlines(resolution='110m', linewidth=0.5)

    # 叠加数据层
    for layer_data, transform, cmap, alpha in layers:
        x, y, z = layer_data
        mesh = ax.pcolormesh(
            x, y, z,
            cmap=cmap,
            transform=transform,
            alpha=alpha,
            zorder=2
        )

    gl = ax.gridlines(draw_labels=True, linewidth=0.3, color='white',
                    alpha=0.5)
    gl.top_labels = False
    gl.right_labels = False

    ax.set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')

    return fig, ax


if __name__ == "__main__":
    # 示例：带底图的世界地图
    fig, ax = create_stock_image_map(
        title="World Map - Stock Image",
        add_coastlines=True,
        add_borders=True,
        save_path="stock_image_map.png"
    )
    plt.show()