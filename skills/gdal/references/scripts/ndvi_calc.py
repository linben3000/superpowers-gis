#!/usr/bin/env python3
"""NDVI 计算脚本"""

import sys
import numpy as np
from osgeo import gdal


def calc_ndvi(raster_path, output_path, nir_band=4, red_band=3):
    """计算 NDVI"""
    ds = gdal.Open(raster_path)
    if ds is None:
        raise FileNotFoundError(f"无法打开文件: {raster_path}")

    nir = ds.GetRasterBand(nir_band).ReadAsArray()
    red = ds.GetRasterBand(red_band).ReadAsArray()

    if nir is None or red is None:
        raise ValueError(f"无法读取波段: nir={nir_band}, red={red_band}")

    with np.errstate(divide='ignore', invalid='ignore'):
        ndvi = (nir - red) / (nir + red)
        ndvi = np.where(np.isnan(ndvi), -9999, ndvi)
        ndvi = np.where(ndvi < -1, -9999, ndvi)

    driver = gdal.GetDriverByName('GTiff')
    out_ds = driver.Create(
        output_path,
        ds.RasterXSize,
        ds.RasterYSize,
        1,
        gdal.GDT_Float32,
        ['COMPRESS=LZW', 'TILED=YES']
    )

    out_ds.SetGeoTransform(ds.GetGeoTransform())
    out_ds.SetProjection(ds.GetProjection())

    out_band = out_ds.GetRasterBand(1)
    out_band.WriteArray(ndvi)
    out_band.SetNoDataValue(-9999)

    out_band.ComputeStatistics(False)

    ds = None
    out_ds = None

    print(f"NDVI 已保存至: {output_path}")
    print(f"有效范围: {ndvi.min():.4f} ~ {ndvi.max():.4f}")

    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法: python ndvi_calc.py <输入栅格> <输出NDVI> [nir波段] [red波段]")
        print("示例: python ndvi_calc.py landsat.tif ndvi.tif 4 3")
        sys.exit(1)

    nir = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    red = int(sys.argv[4]) if len(sys.argv) > 4 else 3

    calc_ndvi(sys.argv[1], sys.argv[2], nir, red)