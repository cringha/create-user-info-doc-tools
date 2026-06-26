from pathlib import Path
import json
import os
import random
from docx.shared import Mm
import pandas as pd


import json  
from docxtpl import DocxTemplate  ,InlineImage
  

# # 加载PDF文件
# pdf_path = '软件工程师-李金宇.pdf'

class Cert:
    def __init__(self, name : str, cert_file:str ):
        self.name = name
        self.cert_file   = cert_file
        self.cert_image = None


class UserCerts:
    def __init__(self, user : str):
        self.user = user
        self.certs  = []
        self.cert_names = []

    def add(self, v: Cert):
        
        self.certs.append(v)
        self.cert_names.append( v.name )

    def insert_tpl_img(self, tpl, image_size ):
        for c in self.certs:
            image_file = str(c.cert_file)
            if os.path.exists(image_file):    

                imageP = InlineImage(tpl, image_file, width=Mm(image_size))
                print("user cert image ", image_file )
                c.cert_image = imageP
            else:
                
                print(f"❌ user cert image {image_file}： not exist")

    def full_cert_names(self, sp=","):
        return sp.join(self.cert_names)


def enum_all_user_certs(target_dir: str = "./" ):
    # 转换为Path对象，方便路径操作
    dir_path = Path(target_dir)
    # 筛选目录下所有PNG文件（不区分大小写，如.png/.PNG）
    png_files = [
        file for file in dir_path.iterdir() 
        if file.is_file() and file.suffix.lower() == ".png"
    ]
    
    # 按文件名排序（确保ID顺序固定）
    png_files.sort(key=lambda x: x.name)

    user_certs  = {}

    # 遍历文件并添加ID重命名
    for idx, file in enumerate(png_files, start=1):  # ID从1开始递增
        # 拆分文件名（不含后缀）和后缀
        file_stem = file.stem  # 例如 "Name"
        file_suffix = file.suffix  # 例如 ".png"

        tp = file_stem.split('-')
        user_name = tp[0]
        # cert_name = tp[0:-1]
        cert_name = "_".join(tp[1:])
        print("user name ", user_name, idx , cert_name)

        c = Cert( cert_name , file )

        if user_name not in user_certs:
            obj = UserCerts(user_name)
            user_certs[user_name] = obj 
            obj.add( c  )
        else:
            obj = user_certs[user_name]
            obj.add( c )

    return user_certs


def print_user_cert(user_cert_image_path):
    
    user_certs = enum_all_user_certs(user_cert_image_path)

    for user in user_certs:
        uc  = user_certs[user] 
        print(f"{uc.user},{uc.full_cert_names(" ")}")




def load_user_certs( user_cert_image_path, template_path, output_file=""   ):

    image_size = 140

    user_certs = enum_all_user_certs(user_cert_image_path)


# 加载模板文件，使用 DocxTemplate 类将模板文件转换为 docx 文档对象
    docx = DocxTemplate(template_path)  

    users  = []
    for user in user_certs:
        uc  = user_certs[user] 
        uc.insert_tpl_img( docx , image_size)
        users.append(uc)
        # insert_user_image(docx, user, "transformed_doc")



    

    obj = {
        "users": users
    }


    
    # 获取要插入到文档中的数据  
    # 渲染文档  
    docx.render(obj)  
        # 保存生成的文档  
    docx.save(output_file)  



if __name__ == "__main__":
    # 可修改为目标目录路径，例如 "./images"
    image_dir = "./cert-images"
    target_directory = "./certs"
    output_file = f"./output-user-certs.docx"
    template_file_name = "user_certs_template.docx"
    # load_user_certs(image_dir, template_file_name , output_file )
    print_user_cert(image_dir)