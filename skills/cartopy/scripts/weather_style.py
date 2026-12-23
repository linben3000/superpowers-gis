"""
气象样式配置 - Weather Style Configuration
预设气象数据可视化的专业样式
"""

import matplotlib.pyplot as plt
import numpy as np


# 气象配色方案
WEATHER_COLORS = {
    'temperature': 'RdBu_r',      # 温度：红蓝
    'anomaly': 'RdBu_r',          # 异常：红蓝
    'precipitation': 'Blues',      # 降水：蓝色
    'snow': 'BuWhite',            # 降雪：蓝白
    'wind': 'viridis',            # 风速：绿紫黄
    'pressure': 'YlOrRd',         # 气压：黄橙红
    'humidity': 'YlGnBu',         # 湿度：黄绿蓝
    'cloud': 'Greys',             # 云量：灰度
    'radiation': 'YlOrBr',        # 辐射：黄橙棕
    'ocean_sst': 'RdYlBu_r',      # 海温：红黄蓝
}


def setup_weather_style():
    """
    设置气象可视化样式
    """
    plt.rcParams.update({
        'figure.facecolor': 'white',
        'axes.facecolor': 'white',
        'font.size': 10,
        'axes.titlesize': 12,
        'axes.labelsize': 10,
        'xtick.labelsize': 8,
        'ytick.labelsize': 8,
        'legend.fontsize': 9,
        'figure.dpi': 100,
    })


def get_weather_colormap(data_type):
    """
    获取气象数据类型对应的配色

    Parameters
    ----------
    data_type : str
        数据类型 ('temperature', 'precipitation', 'wind', etc.)

    Returns
    -------
    str
        颜色映射名称
    """
    return WEATHER_COLORS.get(data_type, 'viridis')


def create_temperature_style_levels(vmin, vmax, n_levels=21):
    """
    创建温度等值线级别（对称分布）

    Parameters
    ----------
    vmin, vmax : float
        最小/最大值
    n_levels : int
        级数

    Returns
    -------
    array
        等值线级别数组
    """
    vmax_sym = max(abs(vmin), abs(vmax))
    return np.linspace(-vmax_sym, vmax_sym, n_levels)


def create_precipitation_levels(max_precip=100, n_levels=21):
    """
    创建降水等值线级别（对数刻度）

    Parameters
    ----------
    max_precip : float
        最大降水量
    n_levels : int
        级数

    Returns
    -------
    array
        等值线级别数组
    """
    return np.logspace(-1, np.log10(max_precip), n_levels)


class WeatherMapStyle:
    """气象地图样式类"""

    def __init__(self, style='default'):
        self.style = style

        if style == 'default':
            self.config = self._default_style()
        elif style == 'nws':
            self.config = self._nws_style()
        elif style == 'ecmwf':
            self.config = self._ecmwf_style()
        else:
            self.config = self._default_style()

    def _default_style(self):
        return {
            'figure.facecolor': 'white',
            'axes.facecolor': 'white',
            'coastline.color': '#333333',
            'coastline.width': 0.5,
            'border.color': '#666666',
            'border.linestyle': '--',
            'border.width': 0.3,
            'grid.color': '#CCCCCC',
            'grid.linestyle': ':',
            'grid.width': 0.3,
            'title.size': 12,
            'title.weight': 'bold',
            'label.size': 10,
            'cbar.shrink': 0.7,
            'cbar.pad': 0.02,
        }

    def _nws_style(self):
        """美国国家气象局风格"""
        return {
            'figure.facecolor': 'white',
            'axes.facecolor': '#F5F5F5',
            'coastline.color': '#333333',
            'coastline.width': 0.8,
            'border.color': '#888888',
            'border.linestyle': '-',
            'border.width': 0.5,
            'grid.color': '#AAAAAA',
            'grid.linestyle': '--',
            'grid.width': 0.3,
            'title.size': 14,
            'title.weight': 'bold',
            'label.size': 11,
            'cbar.shrink': 0.8,
            'cbar.pad': 0.02,
        }

    def _ecmwf_style(self):
        """ECMWF 风格"""
        return {
            'figure.facecolor': 'white',
            'axes.facecolor': 'white',
            'coastline.color': '#000000',
            'coastline.width': 0.6,
            'border.color': '#555555',
            'border.linestyle': '-',
            'border.width': 0.4,
            'grid.color': '#DDDDDD',
            'grid.linestyle': '-',
            'grid.width': 0.2,
            'title.size': 13,
            'title.weight': 'bold',
            'label.size': 10,
            'cbar.shrink': 0.75,
            'cbar.pad': 0.02,
        }

    def apply(self, ax):
        """应用样式到坐标轴"""
        cfg = self.config

        # 海岸线
        ax.coastlines(resolution='110m',
                     color=cfg['coastline.color'],
                     linewidth=cfg['coastline.width'])

        # 边框
        ax.spines['geo'].set_linewidth(cfg.get('border.width', 0.5))

        return ax


if __name__ == "__main__":
    # 示例：使用气象样式
    setup_weather_style()

    # 使用样式类
    style = WeatherMapStyle(style='nws')
    print("Weather style loaded:", style.style)
    print("Config:", style.config)