import os
import random
import shutil


def copy_matched_files(jpg_dir, txt_dir, output_jpg_dir, output_txt_dir, count):
    # 确保输出文件夹存在
    os.makedirs(output_jpg_dir, exist_ok=True)
    os.makedirs(output_txt_dir, exist_ok=True)

    # 获取jpg和txt文件的名称列表
    jpg_files = [f for f in os.listdir(jpg_dir) if f.lower().endswith('.jpg')]
    txt_files = [f for f in os.listdir(txt_dir) if f.lower().endswith('.txt')]

    # 保留匹配的文件名（去除扩展名）
    matched_filenames = set(f[:-4] for f in jpg_files) & set(f[:-4] for f in txt_files)

    # 如果匹配的文件数少于所需数量，则打印警告
    if len(matched_filenames) < count:
        print(f"Warning: There are less than {count} matched files. Only {len(matched_filenames)} found.")
        count = len(matched_filenames)  # 调整数量以匹配实际可用数

    # 随机选择文件名
    selected_filenames = random.sample(list(matched_filenames), count)

    # 复制文件
    for filename in selected_filenames:
        jpg_path = os.path.join(jpg_dir, f"{filename}.jpg")
        txt_path = os.path.join(txt_dir, f"{filename}.txt")
        shutil.copy(jpg_path, os.path.join(output_jpg_dir, f"{filename}.jpg"))
        shutil.copy(txt_path, os.path.join(output_txt_dir, f"{filename}.txt"))

    # 示例用法


jpg_folder = r'C:\Users\PC\Desktop\shuju\img-new'  # 替换为你的jpg文件夹路径
txt_folder = r'C:\Users\PC\Desktop\shuju\txt-new'  # 替换为你的txt文件夹路径
output_jpg_folder = r'C:\Users\PC\Desktop\shuju\img'  # 替换为你想要保存jpg的文件夹路径
output_txt_folder = r'C:\Users\PC\Desktop\shuju\txt'  # 替换为你想要保存txt的文件夹路径
number_of_files = 5000  # 你想要抽取的文件数量

copy_matched_files(jpg_folder, txt_folder, output_jpg_folder, output_txt_folder, number_of_files)