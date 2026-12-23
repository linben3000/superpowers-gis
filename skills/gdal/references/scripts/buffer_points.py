#!/usr/bin/env python3
"""点要素缓冲脚本"""

import sys
from osgeo import ogr


def buffer_points(input_path, output_path, distance, field_name=None):
    """点要素批量缓冲"""
    ds = ogr.Open(input_path)
    layer = ds.GetLayer()

    driver = ogr.GetDriverByName('ESRI Shapefile')
    driver.DeleteDataSource(output_path)

    out_ds = driver.CreateDataSource(output_path)
    out_layer = out_ds.CreateLayer('buffered', layer.GetSpatialRef(), ogr.wkbPolygon)

    if field_name:
        in_def = layer.GetLayerDefn()
        for i in range(in_def.GetFieldCount()):
            out_layer.CreateField(in_def.GetFieldDefn(i))

    out_feat_def = out_layer.GetLayerDefn()

    for feature in layer:
        geom = feature.GetGeometryRef()
        buffered = geom.Buffer(distance)

        out_feat = ogr.Feature(out_feat_def)
        out_feat.SetGeometry(buffered)

        if field_name:
            for i in range(in_def.GetFieldCount()):
                fname = in_def.GetFieldDefn(i).GetName()
                out_feat.SetField(fname, feature.GetField(fname))

        out_layer.CreateFeature(out_feat)

    out_ds = None
    ds = None

    print(f"缓冲完成 (距离={distance}): {output_path}")
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("用法: python buffer_points.py <输入shp> <输出shp> <距离>")
        print("示例: python buffer_points.py points.shp buffered.shp 1000")
        sys.exit(1)

    buffer_points(sys.argv[1], sys.argv[2], float(sys.argv[3]))