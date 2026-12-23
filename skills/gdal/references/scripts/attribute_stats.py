#!/usr/bin/env python3
"""属性统计分析脚本"""

import sys
from osgeo import ogr


def attribute_stats(input_path, group_field, stat_field, output_path=None):
    """按字段分组统计"""
    ds = ogr.Open(input_path)
    layer = ds.GetLayer()

    layer_def = layer.GetLayerDefn()
    stat_idx = layer_def.GetFieldIndex(stat_field)
    group_idx = layer_def.GetFieldIndex(group_field)

    if stat_idx < 0 or group_idx < 0:
        raise ValueError(f"字段不存在: {stat_field} 或 {group_field}")

    stats = {}

    for feature in layer:
        group = feature.GetField(group_idx)
        value = feature.GetField(stat_idx)

        if value is None:
            continue

        if group not in stats:
            stats[group] = {'count': 0, 'sum': 0, 'values': []}

        stats[group]['count'] += 1
        stats[group]['sum'] += value
        stats[group]['values'].append(value)

    results = []
    for group, data in stats.items():
        results.append({
            group_field: group,
            'count': data['count'],
            'sum': data['sum'],
            'mean': data['sum'] / data['count'],
            'min': min(data['values']),
            'max': max(data['values'])
        })

    if output_path:
        driver = ogr.GetDriverByName('ESRI Shapefile')
        out_ds = driver.CreateDataSource(output_path)
        out_layer = out_ds.CreateLayer('stats', layer.GetSpatialRef(), ogr.wkbPolygon)

        fld_group = ogr.FieldDefn(group_field, ogr.OFTString)
        out_layer.CreateField(fld_group)
        out_layer.CreateField(ogr.FieldDefn('count', ogr.OFTInteger))
        out_layer.CreateField(ogr.FieldDefn('sum', ogr.OFTReal))
        out_layer.CreateField(ogr.FieldDefn('mean', ogr.OFTReal))
        out_layer.CreateField(ogr.FieldDefn('min', ogr.OFTReal))
        out_layer.CreateField(ogr.FieldDefn('max', ogr.OFTReal))

        for r in results:
            feat = ogr.Feature(out_layer.GetLayerDefn())
            feat.SetField(group_field, r[group_field])
            feat.SetField('count', r['count'])
            feat.SetField('sum', r['sum'])
            feat.SetField('mean', r['mean'])
            feat.SetField('min', r['min'])
            feat.SetField('max', r['max'])
            out_layer.CreateFeature(feat)

        out_ds = None
        print(f"统计结果已保存至: {output_path}")
    else:
        for r in results:
            print(f"{group_field}={r[group_field]}: count={r['count']}, sum={r['sum']:.2f}, mean={r['mean']:.2f}, min={r['min']}, max={r['max']}")

    ds = None
    return results


if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("用法: python attribute_stats.py <输入shp> <分组字段> <统计字段> [输出shp]")
        print("示例: python attribute_stats.py parcels.shp zone area stats.shp")
        sys.exit(1)

    output = sys.argv[4] if len(sys.argv) > 4 else None
    attribute_stats(sys.argv[1], sys.argv[2], sys.argv[3], output)