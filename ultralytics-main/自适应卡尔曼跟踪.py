import cv2
import numpy as np
from filterpy.kalman import KalmanFilter
from ultralytics import YOLO

# 加载预训练的 YOLOv8 模型
model = YOLO(r'D:\yolov8n\ultralytics-main\runs\detect\train\weights\best.pt')

# YOLOv8 检测函数
def detect_with_yolov8(frame):
    results = model.predict(frame, save=False, conf=0.3)  # 设置置信度阈值
    if len(results) > 0:
        result = results[0]  # 只处理第一个检测结果
        if len(result.boxes) > 0:
            det = result.boxes[0]  # 只保留第一个检测框
            xywh = det.xywh[0].cpu().numpy()  # 从 tensor 转为 numpy 数组
            x, y, w, h = xywh
            return [x, y, w, h]  # 返回单个目标的 [x, y, w, h]
    return None

# 自适应卡尔曼滤波器初始化
def create_adaptive_kalman_filter():
    kf = KalmanFilter(dim_x=7, dim_z=4)  # 状态变量[x, y, vx, vy, w, h, s]，测量为[x, y, w, h]
    dt = 1.0  # 时间间隔
    kf.F = np.array([[1, 0, dt, 0, 0, 0, 0],
                     [0, 1, 0, dt, 0, 0, 0],
                     [0, 0, 1, 0, 0, 0, 0],
                     [0, 0, 0, 1, 0, 0, 0],
                     [0, 0, 0, 0, 1, 0, 0],
                     [0, 0, 0, 0, 0, 1, 0],
                     [0, 0, 0, 0, 0, 0, 1]])
    kf.H = np.array([[1, 0, 0, 0, 0, 0, 0],
                     [0, 1, 0, 0, 0, 0, 0],
                     [0, 0, 0, 0, 1, 0, 0],
                     [0, 0, 0, 0, 0, 1, 0]])
    kf.P *= 100.0  # 初始不确定性
    kf.R = np.eye(4) * 2  # 初始测量噪声
    kf.Q = np.eye(7) * 0.5  # 初始过程噪声
    return kf

# 更新自适应过程
def adapt_kalman_filter(kf, z, residual_threshold=10.0, adaptation_factor=0.01):
    y = z - np.dot(kf.H, kf.x)  # 残差
    residual = np.linalg.norm(y)  # 残差的大小
    if residual > residual_threshold:  # 如果残差大于阈值，增加测量噪声
        kf.R += adaptation_factor * np.eye(4)
    else:  # 否则减小测量噪声
        kf.R -= adaptation_factor * np.eye(4)
        kf.R = np.maximum(kf.R, np.eye(4) * 0.1)  # 确保 R 不会过小
    return kf

# 单目标追踪类
class SingleObjectTracker:
    def __init__(self):
        self.kf = None
        self.object_tracked = False

    def add_object(self, detection):
        self.kf = create_adaptive_kalman_filter()
        x, y, w, h = detection
        self.kf.x = np.array([x, y, 0, 0, w, h, 0]).reshape((7, 1))
        self.object_tracked = True

    def update(self, detection):
        if self.object_tracked:
            self.kf.predict()
            if detection is not None:
                z = np.array(detection).reshape((4, 1))
                self.kf = adapt_kalman_filter(self.kf, z)  # 动态调整测量噪声
                self.kf.update(z)

    def get_state(self):
        if self.object_tracked:
            return self.kf.x[:6].flatten().tolist()
        return None

# 主程序，进行视频读取和单目标追踪
video = cv2.VideoCapture(r'D:\yolov8n\ultralytics-main\ultralytics\ceshi2.mp4')
tracker = SingleObjectTracker()

while video.isOpened():
    ret, frame = video.read()
    if not ret:
        break

    # 检测目标
    detection = detect_with_yolov8(frame)

    # 更新追踪器
    if detection is not None:
        if not tracker.object_tracked:
            tracker.add_object(detection)  # 初始化追踪器
        else:
            tracker.update(detection)  # 更新追踪器
    else:
        tracker.update(None)  # 继续预测，即使目标丢失

    # 获取目标状态
    state = tracker.get_state()

    # 在帧中绘制跟踪框
    if state is not None:
        x, y, vx, vy, w, h = map(int, state)
        cv2.rectangle(frame, (x - w // 2, y - h // 2), (x + w // 2, y + h // 2), (255, 0, 0), 2)

    # 显示结果
    cv2.imshow("Single Object Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
