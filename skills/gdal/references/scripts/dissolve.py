#!/usr/bin/env python3
"""要素合并(Dissolve)脚本"""

import sys
from osgeo import ogr
from osgeo import osr


def dissolve(input_path, output_path, field_name=None):
    """按字段合并要素"""
    ds = ogr.Open(input_path)
    layer = ds.GetLayer()

    srs = layer.GetSpatialRef()

    driver = ogr.GetDriverByName('ESRI Shapefile')
    driver.DeleteDataSource(output_path)

    out_ds = driver.CreateDataSource(output_path)
    out_layer = out_ds.CreateLayer('dissolved', srs, layer.GetGeomType())

    out_layer_def = out_layer.GetLayerDefn()
    in_layer_def = layer.GetLayerDefn()

    for i in range(in_layer_def.GetFieldCount()):
        fld = in_layer_def.GetFieldDefn(i)
        if field_name is None or fld.GetName() == field_name:
            out_layer.CreateField(fld)

    if field_name:
        field_idx = in_layer_def.GetFieldIndex(field_name)
        groups = {}

        for feature in layer:
            key = feature.GetField(field_idx)
            geom = feature.GetGeometryRef().Clone()

            if key not in groups:
                groups[key] = {'geoms': [], 'attrs': {}}
                for i in range(in_layer_def.GetFieldCount()):
                    if i != field_idx:
                        groups[key]['attrs'][i] = feature.GetField(i)

            groups[key]['geoms'].append(geom)

        for key, data in groups.items():
            if len(data['geoms']) == 1:
                merged_geom = data['geoms'][0]
            else:
                merged_geom = data['geoms'][0]
                for g in data['geoms'][1:]:
                    merged_geom = merged_geom.Union(g)

            feat_def = out_layer.GetLayerDefn()
            out_feat = ogr.Feature(feat_def)
            out_feat.SetField(field_name, key)

            for idx, val in data['attrs'].items():
                fname = in_layer_def.GetFieldDefn(idx).GetName()
                out_feat.SetField(fname, val)

            out_feat.SetGeometry(merged_geom)
            out_layer.CreateFeature(out_feat)
    else:
        all_geoms = []
        for feature in layer:
            all_geoms.append(feature.GetGeometryRef().Clone())

        if len(all_geoms) > 1:
            merged = all_geoms[0]
            for g in all_geoms[1:]:
                merged = merged.Union(g)
        else:
            merged = all_geoms[0]

        out_feat = ogr.Feature(out_layer.GetLayerDefn())
        out_feat.SetGeometry(merged)
        out_layer.CreateFeature(out_feat)

    out_ds = None
    ds = None

    print(f"已合并保存至: {output_path}")
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法: python dissolve.py <输入shp> <输出shp> [分组字段]")
        print("示例: python dissolve.py counties.shp dissolved.shp region")
        sys.exit(1)

    field = sys.argv[3] if len(sys.argv) > 3 else None
    dissolve(sys.argv[1], sys.argv[2], field)