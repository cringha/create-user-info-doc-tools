from pathlib import Path
import fitz  # PyMuPDF

# # 加载PDF文件
# pdf_path = '软件工程师-李金宇.pdf'




def rename_pdf_files(target_dir: str = "./"):
    """
    枚举目标目录下所有PNG文件，按序号添加ID重命名（如"Name.png" → "Name-1.png"）
    
    参数:
        target_dir: 目标目录路径，默认为当前目录
    """
    # 转换为Path对象，方便路径操作
    dir_path = Path(target_dir)
    
    # 筛选目录下所有PNG文件（不区分大小写，如.png/.PNG）
    png_files = [
        file for file in dir_path.iterdir() 
        if file.is_file() and file.suffix.lower() == ".pdf"
    ]
    
    # 按文件名排序（确保ID顺序固定）
    png_files.sort(key=lambda x: x.name)

    # 遍历文件并添加ID重命名
    for idx, file in enumerate(png_files, start=1):  # ID从1开始递增
        # 拆分文件名（不含后缀）和后缀
        file_stem = file.stem  # 例如 "Name"
        file_suffix = file.suffix  # 例如 ".png"

        tp = file_stem.split('-')
        user_name = tp[-1]
        # cert_name = tp[0:-1]
        cert_name = "_".join(tp[0:-1])
        print("user name ", user_name, idx , cert_name)

        new_file_name = f"{user_name}-{cert_name}{file_suffix}"
        new_file_path = dir_path / new_file_name
        try:
            file.rename(new_file_path)
            print(f"✅ 已重命名：{file.name} → {new_file_name}")
        except Exception as e:
            print(f"❌ 重命名失败 {file.name}：{str(e)}")
        


def convert_pdf( pdf_file, new_file_name  ):
    doc = None
    try:

        doc = fitz.open(pdf_file)
        if len(doc) != 1:
            print(f"PDF {pdf_file}, doc size err {len(doc)}")
            return 
        
        # 遍历每一页并保存为图片
        # for page_number in range(len(doc)):
        page = doc.load_page(0)  # 获取页面对象
        pix = page.get_pixmap()  # 获取页面图像对象
        pix.save(new_file_name)  # 保存为图片文件
          
    except Exception as e:
        print(f"❌ 保存失败 {pdf_file}：{str(e)}")
    finally:
        if doc is not None:
            doc.close()

def convert_pdf_2_img(target_dir: str = "./", target_image_dir="./" ):
    # 转换为Path对象，方便路径操作
    dir_path = Path(target_dir)
    target_path = Path(target_image_dir)
    # 筛选目录下所有PNG文件（不区分大小写，如.png/.PNG）
    png_files = [
        file for file in dir_path.iterdir() 
        if file.is_file() and file.suffix.lower() == ".pdf"
    ]
    
    # 按文件名排序（确保ID顺序固定）
    png_files.sort(key=lambda x: x.name)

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

        new_file_name = f"{user_name}-{cert_name}.png"
        new_file_path = target_path / new_file_name
        try:
            convert_pdf( file , new_file_path)
            print(f"✅ 已重命名：{file} → {new_file_path}")
        except Exception as e:
            print(f"❌ 重命名失败 {file}：{str(e)}")


if __name__ == "__main__":
    # 可修改为目标目录路径，例如 "./images"
    target_directory = "./certs"
    convert_pdf_2_img(target_directory,"./cert-images")
    