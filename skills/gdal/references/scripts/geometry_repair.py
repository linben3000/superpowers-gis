#!/usr/bin/env python3
"""几何修复脚本"""

import sys
from osgeo import ogr


def repair_geometry(input_path, output_path):
    """修复无效几何"""
    ds = ogr.Open(input_path)
    layer = ds.GetLayer()

    driver = ogr.GetDriverByName('ESRI Shapefile')
    driver.DeleteDataSource(output_path)

    out_ds = driver.CreateDataSource(output_path)
    out_layer = out_ds.CreateLayer('repaired', layer.GetSpatialRef(), layer.GetGeomType())

    in_def = layer.GetLayerDefn()
    for i in range(in_def.GetFieldCount()):
        out_layer.CreateField(in_def.GetFieldDefn(i))

    out_feat_def = out_layer.GetLayerDefn()

    fixed = 0
    for feature in layer:
        geom = feature.GetGeometryRef()

        if not geom.IsValid():
            fixed += 1
            geom = geom.Buffer(0)

        out_feat = ogr.Feature(out_feat_def)
        out_feat.SetGeometry(geom)

        for i in range(in_def.GetFieldCount()):
            fname = in_def.GetFieldDefn(i).GetName()
            out_feat.SetField(fname, feature.GetField(fname))

        out_layer.CreateFeature(out_feat)

    out_ds = None
    ds = None

    print(f"修复完成: {fixed} 个几何被修复")
    print(f"输出: {output_path}")
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法: python geometry_repair.py <输入shp> <输出shp>")
        sys.exit(1)

    repair_geometry(sys.argv[1], sys.argv[2])