from ultralytics import YOLO


class CarDetector:
    def __init__(self, model_name: str = "yolov8s.pt"):
        # модель скачается автоматически при первом запуске
        self.model = YOLO(model_name)

        # класс "car" в датасете COCO
        self.CAR_CLASS_ID = 2

    def detect(self, frame):
        results = self.model(frame, verbose=False)

        cars = []

        for box in results[0].boxes:
            cls_id = int(box.cls[0])

            if cls_id == self.CAR_CLASS_ID:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])

                cars.append((x1, y1, x2, y2, conf))

        return cars