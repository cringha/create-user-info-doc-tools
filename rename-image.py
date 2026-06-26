from pathlib import Path

def rename_png_files(target_dir: str = "./"):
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
        if file.is_file() and file.suffix.lower() == ".png"
    ]
    
    # 按文件名排序（确保ID顺序固定）
    png_files.sort(key=lambda x: x.name)
    
    # 遍历文件并添加ID重命名
    for idx, file in enumerate(png_files, start=1):  # ID从1开始递增
        # 拆分文件名（不含后缀）和后缀
        file_stem = file.stem  # 例如 "Name"
        file_suffix = file.suffix  # 例如 ".png"

        tp = file_stem.split('-')
        if len(tp) == 1:
            # 构造新文件名（原文件名 + "-ID" + 后缀）
            new_file_name = f"{file_stem}.ID{file_suffix}"
            new_file_path = dir_path / new_file_name
        else:
            new_file_name = f"{tp[0]}.ID-{tp[1]}{file_suffix}"
            new_file_path = dir_path / new_file_name

        # 检查新文件是否已存在，避免覆盖
        if new_file_path.exists():
            print(f"⚠️ 跳过 {file.name}：新文件名 {new_file_name} 已存在")
            continue
        
        # 执行重命名
        try:
            file.rename(new_file_path)
            print(f"✅ 已重命名：{file.name} → {new_file_name}")
        except Exception as e:
            print(f"❌ 重命名失败 {file.name}：{str(e)}")

if __name__ == "__main__":
    # 可修改为目标目录路径，例如 "./images"
    target_directory = "./transformed_doc"
    rename_png_files(target_directory)