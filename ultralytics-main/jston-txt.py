import json
import os

# 假设json文件名为annotations.json
# 假设您希望将txt文件保存在名为'yolo_labels'的文件夹中
output_dir = r'C:\Users\PC\Desktop\train-txt'

with open(r'C:\Users\PC\Desktop\Annotations\train.json', 'r') as f:
    data = json.load(f)

# 确保目录存在，如果不存在则创建
os.makedirs(output_dir, exist_ok=True)

# 遍历每张图片和其对应的标注
for image in data['images']:
    image_id = image['id']
    image_name = image['file_name']

    # 初始化txt文件内容
    yolo_lines = []

    # 遍历所有标注，找到与当前图片ID匹配的标注
    for annotation in data['annotations']:
        if annotation['image_id'] == image_id:
            # 提取边界框信息
            bbox = annotation['bbox']
            x, y, w, h = bbox

            # 计算YOLO格式的中心点坐标和宽高比例
            center_x = (x + w / 2.0) / image['width']
            center_y = (y + h / 2.0) / image['height']
            width = w / image['width']
            height = h / image['height']

            # 假设category_id就是YOLO的类别索引（这里假设是）
            class_id = annotation['category_id']

            # 构建YOLO格式的字符串
            yolo_line = f"{class_id} {center_x} {center_y} {width} {height}"
            yolo_lines.append(yolo_line)

            # 构建txt文件的完整路径
    txt_file_path = os.path.join(output_dir, f"{image_name.split('.')[0]}.txt")

    # 将YOLO格式的字符串写入txt文件
    with open(txt_file_path, 'w') as txt_file:
        txt_file.write('\n'.join(yolo_lines))

print("YOLO格式的txt文件已生成在'yolo_labels'目录中。")