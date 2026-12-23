#!/usr/bin/env python3
"""等高线生成脚本"""

import sys
from osgeo import gdal
from osgeo import ogr
from osgeo import osr


def generate_contour(dem_path, output_path, interval=10, field_name='ELEV', base=0):
    """从 DEM 生成等高线"""
    ds = gdal.Open(dem_path)
    if ds is None:
        raise FileNotFoundError(f"无法打开文件: {dem_path}")

    band = ds.GetRasterBand(1)

    driver = ogr.GetDriverByName('ESRI Shapefile')
    if output_path.endswith('.shp'):
        driver.DeleteDataSource(output_path)

    shp_ds = driver.CreateDataSource(output_path)
    if shp_ds is None:
        raise RuntimeError(f"无法创建文件: {output_path}")

    srs = osr.SpatialReference()
    srs.ImportFromWkt(ds.GetProjection())

    layer = shp_ds.CreateLayer(
        'contour',
        srs,
        ogr.wkbLineString
    )

    field = ogr.FieldDefn(field_name, ogr.OFTReal)
    layer.CreateField(field)

    gdal.ContourGenerate(band, base, interval, 0, 0, 0, layer, 0, 1)

    shp_ds = None
    ds = None

    feature_count = layer.GetFeatureCount() if 'layer' in dir() else 0
    print(f"等高线已保存至: {output_path}")
    print(f"等高线间隔: {interval}")
    print(f"字段名: {field_name}")

    return output_path


def generate_contour_with_levels(dem_path, output_path, levels):
    """从 DEM 生成指定高程的等高线"""
    ds = gdal.Open(dem_path)
    band = ds.GetRasterBand(1)

    driver = ogr.GetDriverByName('ESRI Shapefile')
    shp_ds = driver.CreateDataSource(output_path)

    srs = osr.SpatialReference()
    srs.ImportFromWkt(ds.GetProjection())
    layer = shp_ds.CreateLayer('contour', srs, ogr.wkbLineString)

    field = ogr.FieldDefn('ELEV', ogr.OFTReal)
    layer.CreateField(field)

    levels_array = [float(l) for l in levels]

    gdal.ContourGenerate(band, 0, 0, len(levels_array), levels_array, 0, layer, 0, 1)

    shp_ds = None
    ds = None

    print(f"等高线已保存至: {output_path}")
    print(f"高程级数: {len(levels)}")

    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法: python generate_contour.py <DEM文件> <输出shp> [间隔] [字段名]")
        print("示例: python generate_contour.py dem.tif contour.shp 10 ELEV")
        sys.exit(1)

    interval = float(sys.argv[3]) if len(sys.argv) > 3 else 10
    field_name = sys.argv[4] if len(sys.argv) > 4 else 'ELEV'

    generate_contour(sys.argv[1], sys.argv[2], interval, field_name)