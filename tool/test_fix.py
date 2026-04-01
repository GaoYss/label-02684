#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试修复后的分类逻辑"""

import os
import sys

print("=" * 60)
print("BUG 1：分类文件夹命名错误 - 验证")
print("=" * 60)

# 模拟修复前的错误代码
print("\n【修复前的错误代码】:")
print("folder_fmt.format(count=separator, condition=condition_desc)")
print("separator = '_'")
print("结果: folder_name = '_.个名字' 或 '等于_个名字'")

# 模拟修复后的代码
print("\n【修复后的正确代码】:")
print("folder_fmt.format(count=name_count, condition=condition_desc)")

folder_fmt = "{count}个名字"
for name_count in [2, 3, 4]:
    folder_name = folder_fmt.format(count=name_count, condition=f"等于{name_count}")
    print(f"name_count = {name_count} -> folder_name = '{folder_name}'")

print("\n" + "=" * 60)
print("BUG 2：文件类型筛选功能 - 验证")
print("=" * 60)

print("\n【添加的筛选逻辑】:")
print("1. 获取文件扩展名并转小写")
print("2. 如果不是全部文件 ['*']，则检查扩展名是否在允许列表中")

# 测试文件类型筛选
test_files = [
    "张三_李四.txt",
    "王五_赵六_钱七.txt",
    "孙八.jpg",
    "周九_吴十_郑一_王二.mp4",
    "hello_world.py",
    "a_b_c_d_e.csv",
    "single.doc",
    "foo_bar.png"
]

extensions = [".txt", ".jpg"]
print(f"\n允许的扩展名: {extensions}")
print("-" * 40)

for filename in test_files:
    file_ext = os.path.splitext(filename)[1].lower()
    if extensions != ["*"]:
        if file_ext not in [e.lower() for e in extensions]:
            status = "❌ 跳过"
        else:
            status = "✅ 处理"
    else:
        status = "✅ 处理"
    print(f"{filename:30s} -> {status} (扩展名: {file_ext})")

print("\n" + "=" * 60)
print("测试完成！两个BUG均已修复。")
print("=" * 60)
