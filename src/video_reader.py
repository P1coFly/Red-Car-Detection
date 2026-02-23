import cv2


class VideoReader:
    def __init__(self, path: str):
        self.cap = cv2.VideoCapture(path)

        if not self.cap.isOpened():
            raise ValueError(f"Cannot open video: {path}")

    def read(self):
        return self.cap.read()

    def release(self):
        self.cap.release() 