# JSON转Excel Coze插件

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/flask-2.3.3-green.svg)

一个基于Python Flask开发的Coze插件，用于将JSON数据转换为格式化的Excel文件。

## ✨ 特性

- 🚀 **高性能**: 基于openpyxl，无需pandas依赖，安装简单
- 🎨 **自动美化**: 自动应用Excel样式（标题行、数据格式、边框等）
- 📁 **文件管理**: 支持文件下载和列表管理
- 🔧 **API友好**: 完整的RESTful API，支持Coze插件标准
- 📋 **示例丰富**: 提供多种数据格式示例

## 🚀 快速开始

### 环境要求

- Python 3.7+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

### 启动服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动。

## 📖 API文档

### 转换JSON到Excel

```http
POST /convert
Content-Type: application/json

{
  "data": [
    {
      "员工ID": "EMP001",
      "姓名": "张三",
      "部门": "技术部",
      "薪资": 15000
    }
  ],
  "filename": "员工信息表"
}
```

### 其他API

- `GET /sample` - 获取示例数据格式
- `GET /download/{filename}` - 下载Excel文件
- `GET /files` - 列出所有文件
- `GET /health` - 健康检查

完整API文档请查看 `openapi.json`。

## 📊 数据格式

输入数据必须是JSON数组格式：

```json
[
  {
    "列名1": "值1",
    "列名2": "값2"
  },
  {
    "列명1": "값3",
    "列명2": "값4"
  }
]
```

## 🎨 Excel输出特性

- **标题行**: 蓝色背景，白色粗体字体，居中对齐
- **数据行**: 标准字体，左对齐，添加边框
- **列宽**: 根据内容自动调整
- **文件名**: 格式为 `{自定义名称}_{时间戳}.xlsx`

## 🔧 配置

复制 `.env.example` 为 `.env` 并根据需要修改配置。

## 🧪 测试

```
# 运行测试
python test_plugin.py

# 测试无pandas版本
python test_no_pandas.py
```

## 📁 项目结构

```
coze-tool/
├── app.py                # Flask应用主文件
├── converter.py          # JSON转Excel核心转换器
├── requirements.txt      # Python依赖包
├── ai-plugin.json       # Coze插件配置
├── openapi.json         # API接口规范
├── sample_data.json     # 示例数据
├── test_plugin.py       # 功能测试
├── test_no_pandas.py    # 无pandas依赖测试
├── .env.example         # 环境配置模板
├── .gitignore          # Git忽略文件
└── output/             # Excel输出目录
```

## 🚀 部署到Coze

1. 将项目部署到云服务器，确保公网可访问
2. 在Coze平台创建新插件
3. 配置插件的访问地址和 `ai-plugin.json`
4. 测试插件功能

## 🤝 贡献

欢迎提交Issue和Pull Request来改进项目。

## 📄 许可证

本项目采用 [MIT许可证](LICENSE)。

## 📞 支持

如有问题或建议，请通过以下方式联系：

- 提交Issue: [GitHub Issues](https://github.com/yourusername/coze-tool/issues)
- 邮件联系: your.email@example.com

---

⭐ 如果这个项目对您有帮助，请给个星标支持一下！
