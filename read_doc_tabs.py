
from docx import Document
import pandas as pd
from openpyxl import Workbook

skips='姓名,年龄,学历,职务,工作年限,拟在本合同任职'

def extract_tables(doc_path):
    doc = Document(doc_path)
    tables = []
    skip_words = skips.split(',')
    for table in doc.tables:
        table_data = []
        rown = 0
        for row in table.rows:
            row_data = []
            for cell in row.cells:
                # 清洗数据（去除换行符、多余空格）
                text = cell.text.strip().replace('\n', ' ')
                # row_data.append(text)
                if text in skip_words:
                    continue
                table_data.append(text)
            rown = rown +1 
            if rown >= 2:
                break 
        tables.append(table_data)
    return tables

def save_to_excel(tables, excel_path):
    wb = Workbook()
    ws = wb.create_sheet(f"Table")
    for i, table in enumerate(tables, 1):
        
        ws.append(table)
    wb.save(excel_path)

# 执行
word_file = "source-user.docx"
excel_file = "output.xlsx"
tables = extract_tables(word_file)
save_to_excel(tables, excel_file)