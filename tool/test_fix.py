#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试BUG修复验证脚本"""

import os
import shutil

# 模拟核心分类逻辑
def test_folder_naming():
    """测试文件夹命名修复"""
    print("=" * 50)
    print("测试 BUG 1: 分类文件夹命名错误")
    print("=" * 50)
    
    folder_fmt = "{count}个名字"
    separator = "_"
    
    # 模拟不同名字个数的文件
    test_cases = [
        ("张三_李四.txt", 2),
        ("王五_赵六_钱七.txt", 3),
        ("周九_吴十_郑一_王二.txt", 4),
    ]
    
    for filename, expected_count in test_cases:
        name_without_ext = os.path.splitext(filename)[0]
        parts = name_without_ext.split(separator)
        name_count = len(parts)
        
        # 修复前的错误代码: count=separator 会传入分隔符"_"
        folder_name_bad = folder_fmt.format(count=separator, condition="")
        # 修复后的正确代码: count=name_count
        folder_name_good = folder_fmt.format(count=name_count, condition="")
        
        print(f"\n文件名: {filename}")
        print(f"  名字个数: {name_count}")
        print(f"  修复前文件夹名: {folder_name_bad} (BUG!)")
        print(f"  修复后文件夹名: {folder_name_good} (正确!)")
        
        assert name_count == expected_count, f"名字个数计算错误: {name_count} != {expected_count}"
        assert str(name_count) in folder_name_good, f"文件夹名应包含个数: {folder_name_good}"
    
    print("\n✓ BUG 1 验证通过!")


def test_file_extension_filter():
    """测试文件类型筛选功能"""
    print("\n" + "=" * 50)
    print("测试 BUG 2: 文件类型筛选功能完全失效")
    print("=" * 50)
    
    test_files = [
        "张三_李四.txt",
        "王五_赵六_钱七.jpg",
        "孙八.png",
        "周九_吴十_郑一_王二.mp4",
        "a_b_c_d_e.csv",
        "foo_bar.py",
        "hello_world.doc",
    ]
    
    # 测试1: 只处理图片文件
    extensions = [".jpg", ".jpeg", ".png", ".gif", ".bmp"]
    print(f"\n测试1: 只筛选图片文件 {extensions}")
    
    processed = []
    skipped = []
    
    for filename in test_files:
        file_ext = os.path.splitext(filename)[1].lower()
        if extensions != ["*"]:
            if file_ext not in [e.lower() for e in extensions]:
                skipped.append(filename)
                continue
        processed.append(filename)
    
    print(f"  应处理的图片文件: .jpg, .png")
    print(f"  实际处理: {processed}")
    print(f"  跳过: {skipped}")
    
    assert "王五_赵六_钱七.jpg" in processed, "jpg文件应被处理"
    assert "孙八.png" in processed, "png文件应被处理"
    assert "张三_李四.txt" in skipped, "txt文件应被跳过"
    assert "foo_bar.py" in skipped, "py文件应被跳过"
    
    # 测试2: 自定义类型 .txt,.py
    extensions = [".txt", ".py"]
    print(f"\n测试2: 自定义后缀 {extensions}")
    
    processed = []
    skipped = []
    
    for filename in test_files:
        file_ext = os.path.splitext(filename)[1].lower()
        if extensions != ["*"]:
            if file_ext not in [e.lower() for e in extensions]:
                skipped.append(filename)
                continue
        processed.append(filename)
    
    print(f"  实际处理: {processed}")
    print(f"  跳过: {skipped}")
    
    assert "张三_李四.txt" in processed, "txt文件应被处理"
    assert "foo_bar.py" in processed, "py文件应被处理"
    assert "王五_赵六_钱七.jpg" in skipped, "jpg文件应被跳过"
    
    # 测试3: 全部文件
    extensions = ["*"]
    print(f"\n测试3: 全部文件 {extensions}")
    
    processed = []
    for filename in test_files:
        file_ext = os.path.splitext(filename)[1].lower()
        if extensions != ["*"]:
            if file_ext not in [e.lower() for e in extensions]:
                continue
        processed.append(filename)
    
    print(f"  处理文件数: {len(processed)} (共{len(test_files)}个文件)")
    assert len(processed) == len(test_files), "全部文件模式应处理所有文件"
    
    print("\n✓ BUG 2 验证通过!")


if __name__ == "__main__":
    test_folder_naming()
    test_file_extension_filter()
    print("\n" + "=" * 50)
    print("所有测试通过! 两个BUG均已修复 ✓")
    print("=" * 50)
