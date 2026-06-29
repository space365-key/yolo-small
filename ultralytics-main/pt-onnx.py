
from ultralytics import YOLO
model = YOLO(r'D:\yolov8n\ultralytics-main\yolov8n.pt')
model.export(format="onnx")  # export the model to onnx format


#from ultralytics import YOLO
#import cv2
#import math


#model = YOLO(r'D:\yolov8n\ultralytics-main\ultralytics\cfg\models\v8\my_yolov81.yaml')  # build a new model from scratch

#model = YOLO(r'D:\yolov8n\ultralytics-main\runs\detect\train4\weights\best.pt')
#model.export(format='onnx', batch=1, dynamic=False)