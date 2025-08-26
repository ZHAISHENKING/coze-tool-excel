# import pandas as pd  # 已移除pandas依赖
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
# from openpyxl.utils.dataframe import dataframe_to_rows  # 不再需要
import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional


class JsonToExcelConverter:
    """JSON到Excel转换器"""
    
    def __init__(self):
        self.output_dir = "output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def convert_json_to_excel(self, json_data: List[Dict[str, Any]], 
                            filename: str = "output", 
                            add_styling: bool = True) -> str:
        """
        将JSON数据转换为Excel文件
        
        Args:
            json_data: JSON数据列表，每个元素为一个字典
            filename: 输出文件名（不含扩展名）
            add_styling: 是否添加样式
            
        Returns:
            生成的Excel文件路径
        """
        if not json_data:
            raise ValueError("JSON数据不能为空")
        
        # 验证数据格式
        self._validate_json_data(json_data)
        
        # 生成文件路径
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        excel_filename = f"{filename}_{timestamp}.xlsx"
        filepath = os.path.join(self.output_dir, excel_filename)
        
        # 创建Excel文件（不使用pandas）
        self._create_excel_from_json(json_data, filepath, add_styling)
        
        return excel_filename
    
    def _validate_json_data(self, json_data: List[Dict[str, Any]]) -> None:
        """验证JSON数据格式"""
        if not isinstance(json_data, list):
            raise ValueError("JSON数据必须是列表格式")
        
        if not json_data:
            raise ValueError("JSON数据列表不能为空")
        
        # 检查第一个元素是否为字典
        if not isinstance(json_data[0], dict):
            raise ValueError("JSON数据列表中的每个元素必须是字典格式")
        
        # 获取第一行的列名作为参考
        expected_keys = set(json_data[0].keys())
        
        # 检查所有行是否有相同的键
        for i, item in enumerate(json_data):
            if not isinstance(item, dict):
                raise ValueError(f"第{i+1}行数据不是字典格式")
            
            current_keys = set(item.keys())
            if current_keys != expected_keys:
                # 警告：键不完全匹配，但不抛出异常，允许缺失值
                pass
    
    def _create_excel_from_json(self, json_data: List[Dict[str, Any]], filepath: str, add_styling: bool = True) -> None:
        """从 JSON 数据创建 Excel 文件（不使用 pandas）"""
        # 创建工作簿和工作表
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "数据"
        
        # 获取所有列名（保持顺序）
        all_columns = []
        for item in json_data:
            for key in item.keys():
                if key not in all_columns:
                    all_columns.append(key)
        
        # 写入标题行
        for col_idx, column_name in enumerate(all_columns, 1):
            ws.cell(row=1, column=col_idx, value=column_name)
        
        # 写入数据行
        for row_idx, item in enumerate(json_data, 2):  # 从第2行开始
            for col_idx, column_name in enumerate(all_columns, 1):
                value = item.get(column_name, None)  # 如果键不存在，使用None
                ws.cell(row=row_idx, column=col_idx, value=value)
        
        # 应用样式
        if add_styling:
            self._apply_excel_styling(ws, len(json_data) + 1)
        
        # 保存文件
        wb.save(filepath)
    
    def _create_styled_excel(self, df, filepath: str) -> None:
        """创建带样式的Excel文件（已废弃，保留以防兼容性问题）"""
        # 这个方法已经不再使用，但保留以防其他地方调用
        pass
    
    def _apply_excel_styling(self, ws, row_count: int) -> None:
        """应用Excel样式"""
        # 定义样式
        header_font = Font(name='Arial', size=11, bold=True, color='FFFFFF')
        header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
        header_alignment = Alignment(horizontal='center', vertical='center')
        
        data_font = Font(name='Arial', size=10)
        data_alignment = Alignment(horizontal='left', vertical='center')
        
        # 边框样式
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # 应用标题行样式
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
            cell.border = thin_border
        
        # 应用数据行样式
        for row in range(2, row_count + 1):
            for cell in ws[row]:
                cell.font = data_font
                cell.alignment = data_alignment
                cell.border = thin_border
        
        # 自动调整列宽
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            
            # 设置列宽，最小8，最大50
            adjusted_width = min(max(max_length + 2, 8), 50)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    def get_sample_data(self) -> Dict[str, Any]:
        """获取示例JSON数据"""
        try:
            with open('sample_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # 如果文件不存在，返回默认示例
            return {
                "employees": [
                    {
                        "员工ID": "EMP001",
                        "姓名": "张三",
                        "部门": "技术部",
                        "职位": "软件工程师",
                        "薪资": 15000,
                        "入职日期": "2023-01-15"
                    },
                    {
                        "员工ID": "EMP002", 
                        "姓名": "李四",
                        "部门": "市场部",
                        "职位": "市场专员",
                        "薪资": 12000,
                        "入职日期": "2023-03-20"
                    }
                ]
            }
    
    def list_output_files(self) -> List[str]:
        """列出输出目录中的所有Excel文件"""
        if not os.path.exists(self.output_dir):
            return []
        
        files = []
        for filename in os.listdir(self.output_dir):
            if filename.endswith('.xlsx'):
                files.append(filename)
        
        return sorted(files, reverse=True)  # 按时间倒序
    
    def get_file_path(self, filename: str) -> Optional[str]:
        """获取文件的完整路径"""
        filepath = os.path.join(self.output_dir, filename)
        if os.path.exists(filepath):
            return filepath
        return None
    
    def cleanup_old_files(self, keep_count: int = 10) -> None:
        """清理旧文件，只保留最新的几个"""
        files = self.list_output_files()
        if len(files) > keep_count:
            for old_file in files[keep_count:]:
                try:
                    os.remove(os.path.join(self.output_dir, old_file))
                except Exception:
                    pass