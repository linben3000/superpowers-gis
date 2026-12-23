#!/usr/bin/env python3
"""空间连接脚本"""

import sys
from osgeo import ogr


def spatial_join(point_path, polygon_path, output_path, join_op='intersects', stat_field=None):
    """空间连接 - 点面聚合"""
    point_ds = ogr.Open(point_path)
    poly_ds = ogr.Open(polygon_path)

    point_layer = point_ds.GetLayer()
    poly_layer = poly_ds.GetLayer()

    srs = poly_layer.GetSpatialRef()

    driver = ogr.GetDriverByName('ESRI Shapefile')
    driver.DeleteDataSource(output_path)

    out_ds = driver.CreateDataSource(output_path)
    out_layer = out_ds.CreateLayer('joined', srs, ogr.wkbPolygon)

    poly_def = poly_layer.GetLayerDefn()
    for i in range(poly_def.GetFieldCount()):
        out_layer.CreateField(poly_def.GetFieldDefn(i))

    out_feat_def = out_layer.GetLayerDefn()

    poly_layer.ResetReading()

    for poly_feat in poly_layer:
        poly_geom = poly_feat.GetGeometryRef()
        point_layer.SetSpatialFilter(poly_geom)

        out_feat = ogr.Feature(out_feat_def)
        out_feat.SetGeometry(poly_geom.Clone())

        for i in range(poly_def.GetFieldCount()):
            fname = poly_def.GetFieldDefn(i).GetName()
            out_feat.SetField(fname, poly_feat.GetField(fname))

        count = point_layer.GetFeatureCount()
        out_feat.SetField('point_count', count)

        out_layer.CreateFeature(out_feat)

    out_ds = None
    point_ds = None
    poly_ds = None

    print(f"空间连接完成: {output_path}")
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("用法: python spatial_join.py <点shp> <面shp> <输出shp>")
        sys.exit(1)

    spatial_join(sys.argv[1], sys.argv[2], sys.argv[3])