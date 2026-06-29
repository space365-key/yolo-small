from ultralytics import YOLO
from PIL import Image
import cv2
model=YOLO(r'D:\yolov8n\ultralytics-main\runs\detect\train8\weights\best.pt')
results = model.predict(source=r'C:\Users\PC\Desktop\雄赫实验数据\12345678.mp4',show=True,save=True)