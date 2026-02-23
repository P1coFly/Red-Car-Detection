import cv2
from video_reader import VideoReader
from file_dialog import select_video_file
from detector import CarDetector
from color_filter import RedColorFilter


def main():
    video_path = select_video_file()

    if not video_path:
        print("Видео не выбрано")
        return

    reader = VideoReader(video_path)
    detector = CarDetector()
    red_filter = RedColorFilter()

    while True:
        ret, frame = reader.read()
        if not ret:
            break

        cars = detector.detect(frame)

        for x1, y1, x2, y2, conf in cars:
            car_roi = frame[y1:y2, x1:x2]

            is_red = red_filter.is_red(car_roi)

            color = (0, 0, 255) if is_red else (0, 255, 0)

            label = "RED CAR" if is_red else "car"

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2,
            )

        cv2.imshow("Red Car Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    reader.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()