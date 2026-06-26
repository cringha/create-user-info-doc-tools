


import json
import os
import random
from docx.shared import Mm
import pandas as pd


import json  
from docxtpl import DocxTemplate  ,InlineImage
  
  
class YearProject:
    def __init__(self,year: str):
        self.year = year
        self.projects  = []
    
    def add(self, v):
        self.projects.append(v)

    def get_random_project(self):
        one = random.sample(self.projects, 1)
        return one[0]



def process_projects( projects ):
    project_cache = {}
    for pro in projects:
        year = pro["Year"]
        project = pro["Project"]

        if year not in project_cache:
            obj = YearProject(year)
            project_cache[year] = obj 
            obj.add( project )
        else:
            obj = project_cache[year]
            obj.add( project )

    return project_cache


def read_row_value_to_dict( row , column_names  ):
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




def read_excel_sheet_values( file_name , sheet_name   ):

    df = pd.read_excel(file_name, sheet_name )
    out_list= []

    names = df.columns.tolist()
    # print(names)
    names = trim_all_names(names)
    for _, row in df.iterrows():
        
        one = read_row_value_to_dict( row, names )
        out_list.append(one)

    return out_list

def rand_pick_project(project_cache, pick_year ):
    keys = list(project_cache.keys())
    num = random.choice( pick_year )
    yy = random.sample(keys, num)

    yy.sort()

    out_list=[]
    for y in yy:
        if y not in project_cache:
            print("Year {y} not in project ")
            exit(-1)
            return 
        prj = project_cache[y].get_random_project()
        out = {
            "Year": y,
            "Project": prj
        }
        out_list.append(out )
    return out_list


image_size = 120

def insert_user_image( tpl, user, base_dir  ):
    name = user["Name"]
    full = os.path.join( base_dir, f'{name}.ID.png')
    if os.path.exists(full):
        image = InlineImage(tpl, full, width=Mm(image_size))
        user["IDCard"] = [ image  ]
    else:
        iml =[]
        fullP = os.path.join( base_dir, f'{name}.ID-P.png')
        fullN = os.path.join( base_dir, f'{name}.ID-N.png')
        if os.path.exists(fullP):
            imageP = InlineImage(tpl, fullP, width=Mm(image_size))
            iml.append(imageP)
        else:
            print(f'User {name}, ID image not exist . {fullP}')
            # exit(-1)

        
        if  os.path.exists(fullN):
            imageN = InlineImage(tpl, fullN, width=Mm(image_size))
            iml.append(imageN)
        else:
            print(f'User {name}, ID image not exist . {fullN}')
            # exit(-1)
        if len( iml )> 0:
            user["IDCard"] = iml

        

def read_excel_values( file_name , user_sheet_name, project_sheet_name, template_path, output_file=""   ):

    tree = []


    users = read_excel_sheet_values( file_name=file_name, sheet_name=user_sheet_name)
    project  = read_excel_sheet_values( file_name=file_name, sheet_name=project_sheet_name)
        
    project_cache = process_projects( project )


    # 加载模板文件，使用 DocxTemplate 类将模板文件转换为 docx 文档对象
    docx = DocxTemplate(template_path)  

    for user in users:
        prj = rand_pick_project( project_cache,[2,3])
        user["Project"] = prj 
        insert_user_image(docx, user, "transformed_doc")

    obj = {
        "users": users
    }


    
    # 获取要插入到文档中的数据  
    # 渲染文档  
    docx.render(obj)  
        # 保存生成的文档  
    docx.save(output_file)  


if __name__ == "__main__":  
    input_path = f"./users.xls"  
    output_file = f"./output-user.docx"
    template_file_name = "user_template.docx"
    read_excel_values( input_path ,user_sheet_name= "Users",
                        project_sheet_name="Projects",
                       template_path=template_file_name,
                       output_file=output_file   )