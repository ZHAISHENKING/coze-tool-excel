#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试无pandas版本的JSON转Excel功能

这个脚本用于验证移除pandas依赖后，所有功能是否正常工作。
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from converter import JsonToExcelConverter
    print("✅ 成功导入JsonToExcelConverter类")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    print("请检查依赖是否正确安装")
    sys.exit(1)

def test_basic_conversion():
    """测试基本的JSON转Excel功能"""
    print("\n🧪 测试基本转换功能...")
    
    converter = JsonToExcelConverter()
    
    # 测试数据
    test_data = [
        {
            "姓名": "张三",
            "年龄": 25,
            "部门": "技术部",
            "薪资": 12000.50,
            "入职日期": "2023-01-15",
            "在职": True
        },
        {
            "姓名": "李四", 
            "年龄": 30,
            "部门": "市场部",
            "薪资": 15000.00,
            "入职日期": "2022-06-20",
            "在职": True
        },
        {
            "姓名": "王五",
            "年龄": 28,
            "部门": "财务部", 
            "薪资": 13500.75,
            "入职日期": "2023-03-10",
            "在职": False
        }
    ]
    
    try:
        filename = converter.convert_json_to_excel(test_data, "测试数据")
        print(f"✅ 转换成功！生成文件: {filename}")
        
        # 检查文件是否存在
        file_path = converter.get_file_path(filename)
        if file_path and os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print(f"   文件大小: {file_size} 字节")
            print(f"   文件路径: {file_path}")
        else:
            print("❌ 文件未正确生成")
            return False
            
    except Exception as e:
        print(f"❌ 转换失败: {e}")
        return False
    
    return True

def test_data_types():
    """测试不同数据类型的处理"""
    print("\n🔍 测试数据类型处理...")
    
    converter = JsonToExcelConverter()
    
    # 包含各种数据类型的测试数据
    test_data = [
        {
            "字符串": "文本内容",
            "整数": 123,
            "浮点数": 45.67,
            "布尔值": True,
            "空值": None,
            "日期字符串": "2024-01-15",
            "长数字": 1234567890123
        },
        {
            "字符串": "另一段文本",
            "整数": 456,
            "浮点数": 89.12,
            "布尔值": False,
            "空值": None,
            "日期字符串": "2024-02-20",
            "长数字": 9876543210987
        }
    ]
    
    try:
        filename = converter.convert_json_to_excel(test_data, "数据类型测试")
        print(f"✅ 数据类型测试成功！文件: {filename}")
        return True
    except Exception as e:
        print(f"❌ 数据类型测试失败: {e}")
        return False

def test_missing_keys():
    """测试缺失键的处理"""
    print("\n🔧 测试缺失键处理...")
    
    converter = JsonToExcelConverter()
    
    # 包含不完整数据的测试
    test_data = [
        {
            "姓名": "完整数据",
            "年龄": 25,
            "部门": "技术部",
            "邮箱": "complete@example.com"
        },
        {
            "姓名": "缺失邮箱",
            "年龄": 30,
            "部门": "市场部"
            # 缺少邮箱字段
        },
        {
            "姓名": "缺失部门和邮箱",
            "年龄": 28
            # 缺少部门和邮箱字段
        }
    ]
    
    try:
        filename = converter.convert_json_to_excel(test_data, "缺失键测试")
        print(f"✅ 缺失键测试成功！文件: {filename}")
        return True
    except Exception as e:
        print(f"❌ 缺失键测试失败: {e}")
        return False

def test_error_handling():
    """测试错误处理"""
    print("\n🚨 测试错误处理...")
    
    converter = JsonToExcelConverter()
    
    # 测试空数据
    try:
        converter.convert_json_to_excel([], "空数据测试")
        print("❌ 应该抛出空数据错误")
        return False
    except ValueError:
        print("✅ 正确处理空数据错误")
    
    # 测试非字典数据
    try:
        converter.convert_json_to_excel(["not", "dict", "data"], "非字典测试")
        print("❌ 应该抛出非字典数据错误")
        return False
    except ValueError:
        print("✅ 正确处理非字典数据错误")
    
    # 测试非列表数据
    try:
        converter.convert_json_to_excel({"not": "list"}, "非列表测试")
        print("❌ 应该抛出非列表数据错误")
        return False
    except ValueError:
        print("✅ 正确处理非列表数据错误")
    
    return True

def test_large_data():
    """测试大数据量处理"""
    print("\n📊 测试大数据量处理...")
    
    converter = JsonToExcelConverter()
    
    # 生成1000行测试数据
    large_data = []
    for i in range(1000):
        large_data.append({
            "ID": f"EMP{i:04d}",
            "姓名": f"员工{i}",
            "部门": f"部门{i % 10}",
            "薪资": 10000 + i * 10,
            "序号": i
        })
    
    try:
        import time
        start_time = time.time()
        filename = converter.convert_json_to_excel(large_data, "大数据测试")
        end_time = time.time()
        
        print(f"✅ 大数据测试成功！")
        print(f"   处理时间: {end_time - start_time:.2f} 秒")
        print(f"   文件: {filename}")
        
        # 检查文件大小
        file_path = converter.get_file_path(filename)
        if file_path:
            file_size = os.path.getsize(file_path)
            print(f"   文件大小: {file_size:,} 字节")
        
        return True
    except Exception as e:
        print(f"❌ 大数据测试失败: {e}")
        return False

def test_sample_data():
    """测试示例数据功能"""
    print("\n📋 测试示例数据功能...")
    
    converter = JsonToExcelConverter()
    
    try:
        sample_data = converter.get_sample_data()
        print("✅ 成功获取示例数据")
        print(f"   包含 {len(sample_data)} 个示例分类")
        
        # 测试转换示例数据
        if 'employees' in sample_data:
            filename = converter.convert_json_to_excel(sample_data['employees'], "示例员工数据")
            print(f"✅ 示例数据转换成功: {filename}")
        
        return True
    except Exception as e:
        print(f"❌ 示例数据测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始测试无pandas版本的JSON转Excel功能")
    print("=" * 60)
    
    tests = [
        ("基本转换功能", test_basic_conversion),
        ("数据类型处理", test_data_types), 
        ("缺失键处理", test_missing_keys),
        ("错误处理", test_error_handling),
        ("大数据量处理", test_large_data),
        ("示例数据功能", test_sample_data)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} - 通过")
            else:
                print(f"❌ {test_name} - 失败")
        except Exception as e:
            print(f"❌ {test_name} - 异常: {e}")
    
    print("\n" + "=" * 60)
    print(f"🎯 测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有测试通过！无pandas版本工作正常。")
        print("\n📝 总结:")
        print("   ✅ 移除pandas依赖成功")
        print("   ✅ 功能完全正常")
        print("   ✅ 错误处理正确")
        print("   ✅ 性能表现良好")
        print("\n🚀 可以安全使用新版本！")
    else:
        print("⚠️  部分测试失败，请检查实现。")
    
    print(f"\n📁 生成的测试文件位于: output/ 目录")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    
    print("\n按回车键退出...")
    input()
    
    sys.exit(0 if success else 1)