"""
学术出版样式 - Publication Style Configuration
预设适合学术论文/期刊出版的地图样式
"""

import matplotlib.pyplot as plt


# 学术出版配色方案
PUBLICATION_PALETTES = {
    'grayscale': {
        'land': '#F0F0F0',
        'ocean': '#FFFFFF',
        'coastline': '#333333',
        'borders': '#666666',
        'grid': '#DDDDDD',
    },
    'color': {
        'land': '#F5F5DC',
        'ocean': '#E6F3FF',
        'coastline': '#333333',
        'borders': '#666666',
        'grid': '#CCCCCC',
    },
    'thesis': {
        'land': '#F5F5F5',
        'ocean': '#FFFFFF',
        'coastline': '#000000',
        'borders': '#333333',
        'grid': '#CCCCCC',
    },
}


def setup_publication_style(style='color', dpi=300, font_family='sans-serif'):
    """
    设置学术出版样式

    Parameters
    ----------
    style : str
        样式类型 ('grayscale', 'color', 'thesis')
    dpi : int
        图像 DPI
    font_family : str
        字体族
    """
    if style == 'grayscale':
        plt.rcParams.update({
            'figure.facecolor': 'white',
            'axes.facecolor': 'white',
            'text.color': 'black',
            'axes.labelcolor': 'black',
            'xtick.color': 'black',
            'ytick.color': 'black',
            'font.family': font_family,
            'font.size': 10,
            'axes.titlesize': 12,
            'axes.labelsize': 10,
            'legend.fontsize': 9,
            'figure.dpi': dpi,
            'savefig.dpi': dpi,
        })
    else:
        plt.rcParams.update({
            'figure.facecolor': 'white',
            'axes.facecolor': 'white',
            'text.color': 'black',
            'axes.labelcolor': 'black',
            'xtick.color': 'black',
            'ytick.color': 'black',
            'font.family': font_family,
            'font.size': 10,
            'axes.titlesize': 12,
            'axes.labelsize': 10,
            'legend.fontsize': 9,
            'figure.dpi': dpi,
            'savefig.dpi': dpi,
            'axes.edgecolor': 'black',
            'axes.linewidth': 0.5,
        })


class PublicationMapStyle:
    """学术出版地图样式类"""

    def __init__(self, style='color'):
        self.style = style
        self.palette = PUBLICATION_PALETTES.get(style, PUBLICATION_PALETTES['color'])

    def get_feature_colors(self):
        """获取地理特征颜色"""
        return self.palette

    def configure_axes(self, ax, title=None, xlabel='Longitude', ylabel='Latitude'):
        """配置坐标轴用于出版"""
        # 标题
        if title:
            ax.set_title(title, fontsize=12, fontweight='bold', pad=10)

        # 边框样式
        ax.spines['geo'].set_linewidth(0.8)
        ax.spines['geo'].set_edgecolor(self.palette['coastline'])

        # 网格
        gl = ax.gridlines(
            draw_labels=True,
            linewidth=0.3,
            color=self.palette['grid'],
            alpha=0.7,
            linestyle='--'
        )
        gl.top_labels = False
        gl.right_labels = False
        gl.xlabel_style = {'size': 8}
        gl.ylabel_style = {'size': 8}

        return ax

    def format_colorbar(self, cbar, label):
        """格式化颜色条用于出版"""
        cbar.set_label(label, fontsize=10)
        cbar.ax.tick_params(labelsize=8)
        cbar.outline.set_linewidth(0.5)

    def save_figure(self, fig, filepath, bbox_inches='tight', pad_inches=0.1):
        """
        保存适合出版的图形

        Parameters
        ----------
        fig : matplotlib Figure
            图形对象
        filepath : str
            保存路径
        bbox_inches : str
            边框模式
        pad_inches : float
            边距
        """
        fig.savefig(
            filepath,
            dpi=300,
            bbox_inches=bbox_inches,
            pad_inches=pad_inches,
            facecolor='white',
            edgecolor='none'
        )


def create_publication_figure(
    figsize=(8, 6),
    style='color',
    dpi=300
):
    """
    创建适合出版的图形

    Parameters
    ----------
    figsize : tuple
        图形尺寸
    style : str
        样式
    dpi : int
        DPI

    Returns
    -------
    fig, ax : tuple
        图形和坐标轴
    """
    import cartopy.crs as ccrs
    import cartopy.feature as cfeature

    setup_publication_style(style=style, dpi=dpi)

    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())

    palette = PUBLICATION_PALETTES.get(style, PUBLICATION_PALETTES['color'])

    ax.add_feature(cfeature.LAND, facecolor=palette['land'])
    ax.add_feature(cfeature.OCEAN, facecolor=palette['ocean'])
    ax.coastlines(resolution='110m', color=palette['coastline'], linewidth=0.5)
    ax.add_feature(cfeature.BORDERS, linestyle='--',
                  edgecolor=palette['borders'], linewidth=0.3)

    gl = ax.gridlines(draw_labels=True, linewidth=0.3,
                     color=palette['grid'], alpha=0.7, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    return fig, ax


if __name__ == "__main__":
    # 示例：创建适合出版的地图
    setup_publication_style(style='color')

    fig, ax = create_publication_figure(
        figsize=(8, 6),
        style='color'
    )

    ax.set_title("Publication Quality Map", fontsize=12, fontweight='bold')
    ax.coastlines(resolution='110m')

    import matplotlib.pyplot as plt
    plt.show()