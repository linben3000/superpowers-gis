#!/usr/bin/env python3
"""
3D Tiles 批量转换脚本
支持 GLB、LAS、GeoJSON 格式转换
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path

def convert_glb(input_file, output_dir, options=None):
    """转换 GLB 文件"""
    cmd = ['py3dtilers', str(input_file), '-o', str(output_dir)]

    if options:
        if options.lod:
            cmd.extend(['--lod', str(options.lod)])
        if options.crs:
            cmd.extend(['--crs-transformation', options.crs])

    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def convert_las(input_file, output_dir):
    """转换 LAS 点云"""
    cmd = ['py3dtilers', str(input_file), '-o', str(output_dir)]
    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def convert_geojson(input_file, output_dir, options=None):
    """转换 GeoJSON"""
    cmd = ['py3dtilers', str(input_file), '-o', str(output_dir)]

    if options and options.color_by:
        cmd.extend(['--color-by-attribute', options.color_by])

    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def batch_convert(input_dir, output_dir, file_pattern='*.glb', options=None):
    """批量转换目录中的文件"""
    input_path = Path(input_dir)
    files = list(input_path.glob(file_pattern))

    if not files:
        print(f"No files found matching {file_pattern} in {input_dir}")
        return

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for i, file in enumerate(files):
        print(f"[{i+1}/{len(files)}] Converting: {file.name}")

        file_output = output_path / file.stem
        file_output.mkdir(parents=True, exist_ok=True)

        try:
            if file.suffix.lower() == '.glb':
                convert_glb(file, file_output, options)
            elif file.suffix.lower() in ['.las', '.laz']:
                convert_las(file, file_output)
            elif file.suffix.lower() in ['.geojson', '.json']:
                convert_geojson(file, file_output, options)
            else:
                print(f"Skipping unsupported format: {file.suffix}")
        except subprocess.CalledProcessError as e:
            print(f"Error converting {file.name}: {e}")

def main():
    parser = argparse.ArgumentParser(description='3D Tiles 批量转换工具')
    parser.add_argument('input', help='输入文件或目录')
    parser.add_argument('-o', '--output', default='./tilesets', help='输出目录')
    parser.add_argument('--pattern', default='*.glb', help='文件匹配模式')
    parser.add_argument('--lod', type=int, help='LOD 级别')
    parser.add_argument('--crs', help='源坐标系 (如 EPSG:4490)')
    parser.add_argument('--color-by', help='颜色属性名')

    args = parser.parse_args()

    if os.path.isdir(args.input):
        batch_convert(args.input, args.output, args.pattern, args)
    else:
        input_file = Path(args.input)
        output_dir = Path(args.output)

        if input_file.suffix.lower() == '.glb':
            convert_glb(input_file, output_dir, args)
        elif input_file.suffix.lower() in ['.las', '.laz']:
            convert_las(input_file, output_dir)
        elif input_file.suffix.lower() in ['.geojson', '.json']:
            convert_geojson(input_file, output_dir, args)
        else:
            print(f"Unsupported format: {input_file.suffix}")
            sys.exit(1)

if __name__ == '__main__':
    main()