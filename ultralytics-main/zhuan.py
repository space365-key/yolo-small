import json
import os
from PIL import Image


def process_folder(img_folder, json_folder, txt_folder):
    # 确保txt_folder存在
    if not os.path.exists(txt_folder):
        os.makedirs(txt_folder)

    # 遍历json文件夹中的所有json文件
    for json_file in os.listdir(json_folder):
        if json_file.endswith('.json'):
            json_path = os.path.join(json_folder, json_file)
            process_json(json_path, img_folder, txt_folder)


def process_json(json_file, img_folder, txt_folder):
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 读取对应的图像路径，这里假设图像和json文件名相同，只是扩展名不同
    json_filename = os.path.splitext(os.path.basename(json_file))[0]
    img_path = os.path.join(img_folder, json_filename + '.jpg')  # 或者其他图像格式，如.png等
    img = Image.open(img_path)
    img_width, img_height = img.size

    # 生成对应的 txt 文件路径
    txt_file = os.path.join(txt_folder, json_filename + '.txt')

    with open(txt_file, 'w', encoding='utf-8') as f:
        # 获取注释信息
        annotations = data.get('ann', [])

        # 处理每个注释信息
        for ann in annotations:
            x1, y1, x2, y2, label = ann

            # 将标签类型为1.0的改为0
            if label == 1.0:
                label = 0

            # 归一化坐标
            x_center = (x1 + x2) / (2 * img_width)
            y_center = (y1 + y2) / (2 * img_height)
            width = abs(x2 - x1) / img_width
            height = abs(y2 - y1) / img_height

            # 写入单行注释信息到txt文件
            annotation_str = f"{label} {x_center} {y_center} {width} {height}\n"
            f.write(annotation_str)

# 示例用法
if __name__ == "__main__":
    img_folder = r'C:\Users\PC\Desktop\img-new'  # 替换为你的图片文件夹路径
    json_folder = r'C:\Users\PC\Desktop\xml-new'  # 替换为你的json文件夹路径
    txt_folder = r'C:\Users\PC\Desktop\txt-new'  # 替换为你想要保存txt文件的文件夹路径
    process_folder(img_folder, json_folder, txt_folder)