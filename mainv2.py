


import json
import os
import random
from docx.shared import Mm
from jinja2 import Environment
import pandas as pd


import json  
from docxtpl import DocxTemplate  ,InlineImage




# 或者使用低层级方式
# app.jinja_env.globals['current_year'] = current_year

  
# Begin	End	Name	Content	Scope

class ProjectInfo:
    def __init__(self,begin:str, end:str, name:str, content:str, scope:str ):
        self.begin = begin
        self.end = end
        self.begin = begin
        self.begin = begin
        self.begin = begin
        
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
            obj = ProjectInfo(year)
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

def rand_pick_project(projects, pick_year ):
    # keys = list(project_cache.keys())
    num = random.choice( pick_year )
    yy = random.sample(projects, num)

    yy.sort(key=lambda p:p['Begin'])

    # out_list=[]
    # for y in yy:
    #     # if y not in project_cache:
    #     #     print("Year {y} not in project ")
    #     #     exit(-1)
    #     #     return 
    #     # prj = project_cache[y].get_random_project()
    #     # out = {
    #     #     "Year": y,
    #     #     "Project": prj
    #     # }
    #     out_list.append( yy )
    return yy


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

def user_project_exp( user , project ):
    print("user name ", user['Name'], " project ", project['Name'] )
    begin = project['Begin']
    end  = project['End']
    return  int((end-begin+1)*12 )
     


class DutyInfo:
    def __init__(self,duty:str, desc:str  ):
        self.duty = duty
        self.desc = desc

def convert_duty_2_dict( duties):
    out = {}
    for one in duties:
        duty = one['Duty']
        d = DutyInfo( duty, one['Desc'])
        out[duty] = d 
    return out 

def find_user_duty_info( duties , duty ):
    if duty in duties:
        return duties[duty].desc 
    duty = '软件开发'
    return duties[duty].desc 

def read_excel_values( file_name , user_sheet_name, project_sheet_name, duties_sheet_name, template_path, output_file=""   ):

    tree = []


    users = read_excel_sheet_values( file_name=file_name, sheet_name=user_sheet_name)
    project  = read_excel_sheet_values( file_name=file_name, sheet_name=project_sheet_name)
    duties  = read_excel_sheet_values( file_name=file_name, sheet_name=duties_sheet_name)    
    # project_cache = process_projects( project )

    duties_info = convert_duty_2_dict( duties)
    # 加载模板文件，使用 DocxTemplate 类将模板文件转换为 docx 文档对象
    docx = DocxTemplate(template_path)  

    for user in users:
        prj = rand_pick_project( project,[2,3])
        user["Project"] = prj 
        duty = user['Duty']
        user['DutyDesc'] = find_user_duty_info(duties_info, duty)
        # insert_user_image(docx, user, "transformed_doc")
        # print(user)
    obj = {
        "users": users
    }


    jinja_env = Environment()
    jinja_env.globals['user_project_exp'] = user_project_exp
    
    # 获取要插入到文档中的数据  
    # 渲染文档  
    docx.render(obj, jinja_env )  
        # 保存生成的文档  
    docx.save(output_file)  


if __name__ == "__main__":

    profile="./profile1"

    input_path = f"./{profile}/users.xlsx"
    output_file = f"./{profile}/output-user1.docx"
    template_file_name = f"./{profile}/user_template.docx"
    read_excel_values( input_path ,user_sheet_name= "人员",
                        project_sheet_name="Projects",
                        duties_sheet_name="Duty",
                       template_path=template_file_name,
                       output_file=output_file   )