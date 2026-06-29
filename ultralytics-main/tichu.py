import os
import glob

# 定义文件夹路径
image_folder = r'C:\Users\PC\Desktop\img'  # 图片所在文件夹路径
txt_folder = r'C:\Users\PC\Desktop\xml'  # txt文件所在文件夹路径

# 获取jpg文件列表和文件名集合
jpg_files = glob.glob(os.path.join(image_folder, '*.jpg'))
jpg_names = {os.path.splitext(os.path.basename(f))[0] for f in jpg_files}

# 获取txt文件名集合
txt_files = glob.glob(os.path.join(txt_folder, '*.xml'))
txt_names = {os.path.splitext(os.path.basename(f))[0] for f in txt_files}

# 找出多余的jpg文件名
extra_jpg_names = jpg_names - txt_names

# 删除多余的jpg图片
for name in extra_jpg_names:
    jpg_file_path = os.path.join(image_folder, name + '.jpg')
    try:
        os.remove(jpg_file_path)
        print(f"Deleted extra JPG file: {jpg_file_path}")
    except OSError as e:
        print(f"Error deleting file {jpg_file_path}: {e.strerror}")

print("Finished deleting extra JPG files.")