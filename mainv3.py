import json
import os
import random

from pathlib import Path
from docx.shared import Mm
from jinja2 import Environment
import pandas as pd

import json
from docxtpl import DocxTemplate, InlineImage

from duties.dutyinfo import convert_duty_2_dict, find_user_duty_info
from projectinfs.singleyearproject import build_projects, pick_rand_project


# 或者使用低层级方式
# app.jinja_env.globals['current_year'] = current_year


def read_row_value_to_dict(row, column_names):
    current = {}
    for col in column_names:
        value = row[col]
        if pd.notna(value):
            current[col] = value
        else:
            current[col] = ""
    return current


def trim_all_names(names):
    out = []
    for name in names:
        out.append(name.strip())
    return out


def read_excel_sheet_values(file_name, sheet_name):
    df = pd.read_excel(file_name, sheet_name)
    out_list = []

    names = df.columns.tolist()
    # print(names)
    names = trim_all_names(names)
    for _, row in df.iterrows():
        one = read_row_value_to_dict(row, names)
        out_list.append(one)

    return out_list


image_size = 120


def insert_user_image(tpl, user, base_dir):
    name = user["Name"]
    full = os.path.join(base_dir, f'{name}.ID.png')
    if os.path.exists(full):
        image = InlineImage(tpl, full, width=Mm(image_size))
        user["IDCard"] = [image]
    else:
        iml = []
        fullP = os.path.join(base_dir, f'{name}.ID-P.png')
        fullN = os.path.join(base_dir, f'{name}.ID-N.png')
        if os.path.exists(fullP):
            imageP = InlineImage(tpl, fullP, width=Mm(image_size))
            iml.append(imageP)
        else:
            print(f'User {name}, ID image not exist . {fullP}')
            # exit(-1)

        if os.path.exists(fullN):
            imageN = InlineImage(tpl, fullN, width=Mm(image_size))
            iml.append(imageN)
        else:
            print(f'User {name}, ID image not exist . {fullN}')
            # exit(-1)
        if len(iml) > 0:
            user["IDCard"] = iml


def user_project_exp(user, project):
    print("user name ", user['Name'], " project ", project['Name'])
    begin = project['Begin']
    end = project['End']
    return int((end - begin + 1) * 12)


# 根据工作年限，返回随机的 项目数
def gen_rand_project_by_work_exp(work_exp: int):
    if work_exp < 1:
        return [0, 1]

    if work_exp >= 5:
        return [4, 5]

    return [2, 5]


def read_excel_values(file_name, user_sheet_name, project_sheet_name, duties_sheet_name, template_path, output_file=""):
    tree = []

    project_cache = None
    duties_info = None
    users = read_excel_sheet_values(file_name=file_name, sheet_name=user_sheet_name)

    if project_sheet_name is not None:
        project = read_excel_sheet_values(file_name=file_name, sheet_name=project_sheet_name)
        project_cache = build_projects(project)

    if duties_sheet_name is not None and duties_sheet_name !="":
        duties = read_excel_sheet_values(file_name=file_name, sheet_name=duties_sheet_name)

        duties_info = convert_duty_2_dict(duties)
    # 加载模板文件，使用 DocxTemplate 类将模板文件转换为 docx 文档对象
    docx = DocxTemplate(template_path)

    for user in users:

        user_name = user['姓名']
        if user_name == "" or user_name is None:
            continue

        if project_cache is not None:
            work_exp = user['工作年限']
            pick_years = gen_rand_project_by_work_exp(work_exp)

            prj = pick_rand_project(project_cache, pick_years)
            user["Project"] = prj

        if duties_info is not None:
            duty = user['职责']
            user['职责内容'] = find_user_duty_info(duties_info, duty)
        # insert_user_image(docx, user, "transformed_doc")
        # print(user)
    obj = {
        "users": users
    }

    dest_file = Path(output_file)
    file_name = dest_file.stem
    base_path = dest_file.parent
    counter = 1
    while dest_file.exists():
        dest_file = dest_file.parent / f"{file_name}_{counter}{dest_file.suffix}"
        counter += 1

    output_file1 = str(dest_file)

    jinja_env = Environment()
    jinja_env.globals['user_project_exp'] = user_project_exp

    # 获取要插入到文档中的数据  
    # 渲染文档  
    docx.render(obj, jinja_env)
    # 保存生成的文档
    print(f"生成文件 : {output_file1} ")
    docx.save(output_file1)


if __name__ == "__main__":
    profile = "./profile1"

    input_path = f"./{profile}/users.xlsx"
    output_file = f"./{profile}/output-user1.docx"
    template_file_name = f"./{profile}/user_template.docx"
    read_excel_values(input_path, user_sheet_name="人员",
                      project_sheet_name="Projects",
                      duties_sheet_name="Duty",
                      template_path=template_file_name,
                      output_file=output_file)
