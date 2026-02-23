import cv2
import numpy as np


class RedColorFilter:
    def __init__(self, threshold: float = 0.15):
        # минимальная доля красного цвета
        self.threshold = threshold

        # HSV диапазоны красного (ВАЖНО: их два)
        self.lower_red1 = np.array([0, 80, 50])
        self.upper_red1 = np.array([15, 255, 255])

        self.lower_red2 = np.array([165, 80, 50])
        self.upper_red2 = np.array([180, 255, 255])

    def is_red(self, image) -> bool:
        if image.size == 0:
            return False

        # берём только центр машины
        image = self.crop_center(image, scale=0.5)

        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

        mask1 = cv2.inRange(hsv, self.lower_red1, self.upper_red1)
        mask2 = cv2.inRange(hsv, self.lower_red2, self.upper_red2)

        red_mask = mask1 + mask2
        kernel = np.ones((5, 5), np.uint8)
        red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel)

        red_pixels = cv2.countNonZero(red_mask)
        total_pixels = red_mask.size

        red_ratio = red_pixels / total_pixels

        return red_ratio > self.threshold
    
    def crop_center(self, image, scale: float = 0.5):
        h, w = image.shape[:2]

        new_w = int(w * scale)
        new_h = int(h * scale)

        x1 = (w - new_w) // 2
        y1 = (h - new_h) // 2
        x2 = x1 + new_w
        y2 = y1 + new_h

        return image[y1:y2, x1:x2]