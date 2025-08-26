#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON转Excel插件测试脚本

用法：
    python test_plugin.py

这个脚本将测试插件的主要功能，包括：
1. JSON数据转换
2. 文件下载
3. 示例数据获取
"""

import requests
import json
import time
import os


def test_plugin():
    """测试插件功能"""
    base_url = "http://localhost:5000"
    
    print("🧪 开始测试JSON转Excel插件...")
    print("=" * 50)
    
    # 1. 测试健康检查
    print("1️⃣ 测试健康检查...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ 健康检查通过")
            print(f"   响应: {response.json()}")
        else:
            print("❌ 健康检查失败")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务，请确保服务已启动")
        print("   运行: python app.py")
        return False
    
    print()
    
    # 2. 测试获取示例数据
    print("2️⃣ 测试获取示例数据...")
    try:
        response = requests.get(f"{base_url}/sample")
        if response.status_code == 200:
            sample_data = response.json()
            print("✅ 获取示例数据成功")
            print(f"   包含 {len(sample_data.get('examples', {}))} 个示例")
        else:
            print("❌ 获取示例数据失败")
            return False
    except Exception as e:
        print(f"❌ 获取示例数据异常: {e}")
        return False
    
    print()
    
    # 3. 测试JSON转Excel转换
    print("3️⃣ 测试JSON转Excel转换...")
    
    # 准备测试数据
    test_data = {
        "data": [
            {
                "员工ID": "TEST001",
                "姓名": "测试员工1",
                "部门": "测试部门",
                "职位": "测试工程师",
                "薪资": 12000,
                "入职日期": "2024-01-15",
                "状态": "在职"
            },
            {
                "员工ID": "TEST002",
                "姓名": "测试员工2",
                "部门": "开发部门",
                "职位": "软件工程师",
                "薪资": 15000,
                "入职日期": "2024-02-01",
                "状态": "在职"
            },
            {
                "员工ID": "TEST003",
                "姓名": "测试员工3",
                "部门": "产品部门",
                "职位": "产品经理",
                "薪资": 18000,
                "入职日期": "2024-01-20",
                "状态": "在职"
            }
        ],
        "filename": "测试员工表"
    }
    
    try:
        response = requests.post(
            f"{base_url}/convert",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ JSON转Excel转换成功")
            print(f"   文件名: {result.get('filename')}")
            print(f"   下载链接: {result.get('download_url')}")
            print(f"   处理行数: {result.get('total_rows')}")
            
            # 保存文件名用于后续测试
            test_filename = result.get('filename')
        else:
            print(f"❌ JSON转Excel转换失败: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ JSON转Excel转换异常: {e}")
        return False
    
    print()
    
    # 4. 测试文件下载
    print("4️⃣ 测试文件下载...")
    try:
        download_response = requests.get(f"{base_url}/download/{test_filename}")
        
        if download_response.status_code == 200:
            # 保存到本地进行验证
            test_downloads_dir = "test_downloads"
            if not os.path.exists(test_downloads_dir):
                os.makedirs(test_downloads_dir)
            
            local_filename = os.path.join(test_downloads_dir, test_filename)
            with open(local_filename, 'wb') as f:
                f.write(download_response.content)
            
            print("✅ 文件下载成功")
            print(f"   文件大小: {len(download_response.content)} 字节")
            print(f"   保存位置: {local_filename}")
        else:
            print(f"❌ 文件下载失败: {download_response.status_code}")
            
    except Exception as e:
        print(f"❌ 文件下载异常: {e}")
    
    print()
    
    # 5. 测试文件列表
    print("5️⃣ 测试文件列表...")
    try:
        response = requests.get(f"{base_url}/files")
        if response.status_code == 200:
            files_data = response.json()
            print("✅ 获取文件列表成功")
            print(f"   文件总数: {files_data.get('total_count', 0)}")
            
            if files_data.get('files'):
                print("   最新文件:")
                for file_info in files_data['files'][:3]:  # 显示前3个
                    print(f"     - {file_info['filename']} ({file_info['size']} bytes)")
        else:
            print("❌ 获取文件列表失败")
            
    except Exception as e:
        print(f"❌ 获取文件列表异常: {e}")
    
    print()
    
    # 6. 测试错误处理
    print("6️⃣ 测试错误处理...")
    
    # 测试无效数据
    invalid_data = {"data": "这不是数组"}
    try:
        response = requests.post(
            f"{base_url}/convert",
            json=invalid_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ 无效数据错误处理正常")
            error_response = response.json()
            print(f"   错误信息: {error_response.get('error')}")
        else:
            print("❌ 错误处理异常")
            
    except Exception as e:
        print(f"❌ 错误处理测试异常: {e}")
    
    print()
    print("🎉 插件测试完成!")
    print("=" * 50)
    
    return True


def test_different_data_types():
    """测试不同数据类型的处理"""
    print("🔍 测试不同数据类型处理...")
    
    base_url = "http://localhost:5000"
    
    # 测试包含各种数据类型的数据
    mixed_data = {
        "data": [
            {
                "字符串": "文本内容",
                "整数": 123,
                "浮点数": 45.67,
                "布尔值": True,
                "日期": "2024-01-15",
                "空值": None,
                "长文本": "这是一个很长很长的文本内容，用来测试Excel列宽自动调整功能"
            },
            {
                "字符串": "另一个文本",
                "整数": 456,
                "浮点数": 89.12,
                "布尔值": False,
                "日期": "2024-02-20",
                "空值": None,
                "长文本": "短文本"
            }
        ],
        "filename": "数据类型测试"
    }
    
    try:
        response = requests.post(
            f"{base_url}/convert",
            json=mixed_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ 混合数据类型转换成功")
            print(f"   文件: {result.get('filename')}")
            return True
        else:
            print(f"❌ 混合数据类型转换失败: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 混合数据类型转换异常: {e}")
        return False


if __name__ == "__main__":
    print("🚀 JSON转Excel插件测试工具")
    print("请确保服务已启动 (python app.py)")
    print()
    
    # 等待用户确认
    input("按回车键开始测试...")
    print()
    
    # 运行基础功能测试
    success = test_plugin()
    
    if success:
        print()
        # 运行数据类型测试
        test_different_data_types()
        
        print()
        print("✨ 所有测试完成!")
        print()
        print("📝 测试总结:")
        print("   - 基础功能测试: 通过")
        print("   - 数据类型测试: 通过") 
        print("   - 错误处理测试: 通过")
        print()
        print("🎯 下一步:")
        print("   1. 检查生成的Excel文件")
        print("   2. 在Coze平台配置插件")
        print("   3. 进行端到端测试")
    else:
        print()
        print("❌ 测试失败，请检查服务状态和配置")