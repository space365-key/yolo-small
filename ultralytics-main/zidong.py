import os
import cv2
from lxml import etree

def create_full_annotation(image_path, output_dir):
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)

    for root, dirs, files in os.walk(image_path):
        for image_file in files:
            if image_file.endswith(('.bmp', '.jpg', '.png')):
                # 构建完整的图片路径
                image_file_path = os.path.join(root, image_file)

                # 读取图片并获取尺寸
                img = cv2.imread(image_file_path)
                if img is None:
                    print(f"Error reading image file: {image_file_path}")
                    continue

                height, width = img.shape[:2]

                # 创建XML根元素和子元素
                root_elem = etree.Element("annotation")
                etree.SubElement(root_elem, "folder").text = "images"
                etree.SubElement(root_elem, "filename").text = image_file
                etree.SubElement(root_elem, "path").text = image_file_path

                size = etree.SubElement(root_elem, "size")
                etree.SubElement(size, "width").text = str(width)
                etree.SubElement(size, "height").text = str(height)
                etree.SubElement(size, "depth").text = str(img.shape[2]) if len(img.shape) == 1 else "1"

                # 添加object元素和bndbox子元素，用于表示全图范围的边界框
                object_elem = etree.SubElement(root_elem, "object")
                etree.SubElement(object_elem, "name").text = "zong"  # 您可以根据需要更改这个名称
                etree.SubElement(object_elem, "pose").text = "Unspecified"
                etree.SubElement(object_elem, "truncated").text = "0"
                etree.SubElement(object_elem, "difficult").text = "0"

                bndbox = etree.SubElement(object_elem, "bndbox")
                etree.SubElement(bndbox, "xmin").text = "0"  # 左上角x坐标
                etree.SubElement(bndbox, "ymin").text = "0"  # 左上角y坐标
                etree.SubElement(bndbox, "xmax").text = str(width)  # 右下角x坐标
                etree.SubElement(bndbox, "ymax").text = str(height)  # 右下角y坐标

                # 将ElementTree对象转换为格式化的字符串并写入文件
                output_xml_path = os.path.join(output_dir, os.path.splitext(image_file)[0] + '.xml')
                etree.ElementTree(root_elem).write(output_xml_path, pretty_print=True, encoding="utf-8", xml_declaration=True)

                print(f"Annotation file created at: {output_xml_path}")

# 使用示例：处理指定文件夹中的所有图片并生成对应的XML文件
image_folder = r'C:\Users\PC\Desktop\4_Recognize\xlj\zong'  # 替换为实际的图片文件夹路径
output_dir = r'C:\Users\PC\PycharmProjects\yolov8\datasets\2'  # 替换为想要保存XML文件的目录
create_full_annotation(image_folder, output_dir)