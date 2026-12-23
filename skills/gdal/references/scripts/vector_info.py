#!/usr/bin/env python3
"""矢量元信息获取脚本"""

import sys
from osgeo import ogr


def get_vector_info(vector_path):
    """获取矢量文件的详细信息"""
    ds = ogr.Open(vector_path)
    if ds is None:
        raise FileNotFoundError(f"无法打开文件: {vector_path}")

    layers = []
    for i in range(ds.GetLayerCount()):
        layer = ds.GetLayer(i)
        layer_def = layer.GetLayerDefn()

        fields = []
        for j in range(layer_def.GetFieldCount()):
            fld = layer_def.GetFieldDefn(j)
            fields.append({
                'name': fld.GetName(),
                'type': ogr.GetFieldTypeName(fld.GetType()),
                'width': fld.GetWidth(),
                'precision': fld.GetPrecision()
            })

        layers.append({
            'name': layer.GetName(),
            'feature_count': layer.GetFeatureCount(),
            'geometry_type': ogr.GeometryTypeToName(layer_def.GetGeomType()),
            'extent': layer.GetExtent(),
            'fields': fields
        })

    ds = None
    return {'path': vector_path, 'layers': layers}


def print_vector_info(vector_path):
    """打印矢量信息"""
    info = get_vector_info(vector_path)

    print(f"文件: {info['path']}")
    print(f"图层数: {len(info['layers'])}")

    for idx, layer in enumerate(info['layers']):
        print(f"\n--- 图层 {idx + 1}: {layer['name']} ---")
        print(f"要素数: {layer['feature_count']}")
        print(f"几何类型: {layer['geometry_type']}")
        print(f"范围: {layer['extent']}")
        print(f"字段数: {len(layer['fields'])}")
        for field in layer['fields']:
            print(f"  - {field['name']} ({field['type']})")

    return info


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python vector_info.py <矢量文件>")
        sys.exit(1)

    print_vector_info(sys.argv[1])