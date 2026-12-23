#!/usr/bin/env python3
"""栅格合并/镶嵌脚本"""

import sys
from osgeo import gdal
from osgeo import gdalconst


def merge_rasters(input_files, output_path, nodata=-9999, combine=False):
    """合并多个栅格文件"""
    if isinstance(input_files, str):
        input_files = [input_files]

    gdal.UseExceptions()

    options = gdal.BuildVRTOptions(
        separate=combine,
        nodata=nodata
    )

    vrt_ds = gdal.BuildVRT('merged.vrt', input_files, options=options)

    driver = gdal.GetDriverByName('GTiff')
    out_ds = gdal.Warp(
        output_path,
        vrt_ds,
        options=gdal.TranslateOptions(
            ['COMPRESS=LZW', 'TILED=YES']
        )
    )

    out_ds = None

    print(f"已合并 {len(input_files)} 个文件: {output_path}")
    return output_path


def mosaic_tiles(input_files, output_path, target_srs=None, resampling='cubic'):
    """高级镶嵌 (支持投影转换)"""
    if isinstance(input_files, str):
        input_files = [input_files]

    gdal.UseExceptions()

    if target_srs:
        warp_options = gdal.WarpOptions(
            dstSRS=target_srs,
            resampling=resampling,
            targetAlignedPixels=True,
            multithread=True
        )
    else:
        warp_options = gdal.WarpOptions(
            resampling=resampling,
            targetAlignedPixels=True,
            multithread=True
        )

    out_ds = gdal.Warp(output_path, input_files, options=warp_options)

    out_ds = None

    print(f"已镶嵌 {len(input_files)} 个文件: {output_path}")
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("用法: python merge_rasters.py <输入1> [输入2 ...] <输出>")
        print("示例: python merge_rasters.py tile1.tif tile2.tif merged.tif")
        sys.exit(1)

    inputs = sys.argv[1:-1]
    output = sys.argv[-1]

    merge_rasters(inputs, output)