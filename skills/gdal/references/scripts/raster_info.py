#!/usr/bin/env python3
"""栅格元信息获取脚本"""

import sys
from osgeo import gdal
import osr


def get_raster_info(raster_path):
    """获取栅格文件的详细信息"""
    ds = gdal.Open(raster_path)
    if ds is None:
        raise FileNotFoundError(f"无法打开文件: {raster_path}")

    band = ds.GetRasterBand(1)

    geotransform = ds.GetGeoTransform()
    xmin = geotransform[0]
    xres = geotransform[1]
    ymax = geotransform[3]
    yres = geotransform[5]

    xsize = ds.RasterXSize
    ysize = ds.RasterYSize
    xmax = xmin + xsize * xres
    ymin = ymax + ysize * yres

    srs = osr.SpatialReference()
    srs.ImportFromWkt(ds.GetProjection())

    info = {
        'path': raster_path,
        'driver': ds.GetDriver().ShortName,
        'width': xsize,
        'height': ysize,
        'bands': ds.RasterCount,
        'resolution': (abs(xres), abs(yres)),
        'projection': srs.ExportToWkt(),
        'epsg': srs.GetAttrValue('AUTHORITY', 1) if srs.GetAttrValue('AUTHORITY', 0) else None,
        'nodata': band.GetNoDataValue(),
        'datatype': band.DataType,
        'extent': [xmin, ymin, xmax, ymax]
    }

    band.ComputeStatistics(False)
    info['min'] = band.GetMetadata().get('STATISTICS_MINIMUM')
    info['max'] = band.GetMetadata().get('STATISTICS_MAXIMUM')
    info['mean'] = band.GetMetadata().get('STATISTICS_MEAN')

    ds = None
    return info


def print_raster_info(raster_path):
    """打印栅格信息"""
    info = get_raster_info(raster_path)

    print(f"文件: {info['path']}")
    print(f"格式: {info['driver']}")
    print(f"尺寸: {info['width']} x {info['height']}")
    print(f"波段数: {info['bands']}")
    print(f"分辨率: {info['resolution']}")
    print(f"EPSG: {info['epsg']}")
    print(f"NoData: {info['nodata']}")
    print(f"范围: {info['extent']}")

    if info['min']:
        print(f"最小值: {info['min']}")
        print(f"最大值: {info['max']}")
        print(f"平均值: {info['mean']}")

    return info


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python raster_info.py <栅格文件>")
        sys.exit(1)

    print_raster_info(sys.argv[1])