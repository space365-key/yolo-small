from ultralytics import YOLO

def main():
    # Load a model
    model = YOLO(r'D:\yolov8n\ultralytics-main\ultralytics\cfg\models\v8\yolov8+MobileNetV3.yaml')  # build a new model from YAML
    #model = YOLO(r'D:\yolov8n\ultralytics-main\runs\detect\train11\weights\best.pt')  # load a pretrained model (recommended for training)
    #model = YOLO('yolov8n.yaml').load(r'D:\yolov8n\ultralytics-main\yolov8n.pt')  # build from YAML and transfer weights


    # Train the model
    results = model.train(data=r'D:\yolov8n\ultralytics-main\ultralytics\cfg\datasets\my_coco1281.yaml', epochs=100, imgsz=480)
    results = model.val()
if __name__ == '__main__':
    main()