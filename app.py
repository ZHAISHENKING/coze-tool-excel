from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
from converter import JsonToExcelConverter
import os
import json
from dotenv import load_dotenv
import logging
from datetime import datetime

# 加载环境变量
load_dotenv()

# 创建Flask应用
app = Flask(__name__)
CORS(app)  # 启用跨域支持

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建转换器实例
converter = JsonToExcelConverter()

@app.route('/')
def index():
    """根路径，返回插件信息"""
    return jsonify({
        "name": "JSON to Excel Converter",
        "version": "1.0.0",
        "description": "将JSON数据转换为Excel文件的Coze插件",
        "endpoints": [
            "POST /convert - 转换JSON到Excel",
            "GET /download/{filename} - 下载Excel文件",
            "GET /sample - 获取示例数据格式",
            "GET /files - 列出所有生成的文件"
        ]
    })

@app.route('/.well-known/ai_plugin.json')
def serve_ai_plugin_manifest():
    """提供插件配置文件"""
    try:
        with open('ai-plugin.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return jsonify({"error": "Plugin manifest not found"}), 404

@app.route('/openapi.json')
def serve_openapi_spec():
    """提供OpenAPI规范"""
    try:
        with open('openapi.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return jsonify({"error": "OpenAPI spec not found"}), 404

@app.route('/convert', methods=['POST'])
def convert_json_to_excel():
    """
    将JSON数据转换为Excel文件
    
    请求体格式:
    {
        "data": [...],  # JSON数据数组
        "filename": "output"  # 可选，文件名
    }
    """
    try:
        # 获取请求数据
        request_data = request.get_json()
        
        if not request_data:
            return jsonify({
                "success": False,
                "error": "请提供JSON数据"
            }), 400
        
        json_data = request_data.get('data')
        filename = request_data.get('filename', 'output')
        
        if not json_data:
            return jsonify({
                "success": False,
                "error": "data字段不能为空"
            }), 400
        
        # 转换为Excel
        excel_filename = converter.convert_json_to_excel(json_data, filename)
        
        # 返回成功响应
        return jsonify({
            "success": True,
            "message": "转换成功",
            "filename": excel_filename,
            "download_url": f"/download/{excel_filename}",
            "total_rows": len(json_data)
        })
        
    except ValueError as e:
        logger.error(f"数据验证错误: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"数据格式错误: {str(e)}"
        }), 400
        
    except Exception as e:
        logger.error(f"转换过程中发生错误: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"转换失败: {str(e)}"
        }), 500

@app.route('/download/<filename>')
def download_file(filename):
    """下载生成的Excel文件"""
    try:
        file_path = converter.get_file_path(filename)
        
        if not file_path:
            return jsonify({
                "success": False,
                "error": "文件不存在"
            }), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        
    except Exception as e:
        logger.error(f"文件下载错误: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"下载失败: {str(e)}"
        }), 500

@app.route('/sample')
def get_sample_data():
    """获取示例JSON数据格式"""
    try:
        sample_data = converter.get_sample_data()
        
        return jsonify({
            "success": True,
            "description": "示例JSON数据格式",
            "usage": "请按照以下格式提供数据，data字段应该是对象数组",
            "examples": sample_data,
            "format_rules": [
                "数据必须是数组格式",
                "数组中每个元素必须是对象(字典)",
                "对象的键将作为Excel的列标题",
                "对象的值将作为Excel的单元格数据",
                "支持字符串、数字、日期等数据类型"
            ]
        })
        
    except Exception as e:
        logger.error(f"获取示例数据错误: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"获取示例数据失败: {str(e)}"
        }), 500

@app.route('/files')
def list_files():
    """列出所有生成的Excel文件"""
    try:
        files = converter.list_output_files()
        
        file_info = []
        for filename in files:
            file_path = converter.get_file_path(filename)
            if file_path:
                stat = os.stat(file_path)
                file_info.append({
                    "filename": filename,
                    "size": stat.st_size,
                    "created_time": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                    "download_url": f"/download/{filename}"
                })
        
        return jsonify({
            "success": True,
            "files": file_info,
            "total_count": len(file_info)
        })
        
    except Exception as e:
        logger.error(f"列出文件错误: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"获取文件列表失败: {str(e)}"
        }), 500

@app.route('/health')
def health_check():
    """健康检查端点"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "JSON to Excel Converter"
    })

@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({
        "success": False,
        "error": "接口不存在",
        "available_endpoints": [
            "POST /convert",
            "GET /download/{filename}",
            "GET /sample",
            "GET /files",
            "GET /health"
        ]
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return jsonify({
        "success": False,
        "error": "服务器内部错误"
    }), 500

if __name__ == '__main__':
    # 清理旧文件
    converter.cleanup_old_files(keep_count=20)
    
    # 启动应用
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'False').lower() == 'true'
    
    logger.info(f"启动JSON转Excel转换服务，端口: {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)