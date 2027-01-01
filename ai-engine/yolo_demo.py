import cv2
import torch
from ultralytics import YOLO

device = 0 if torch.cuda.is_available() else "cpu"

print(f"Using device: {device}")

model = YOLO("yolo26n.pt")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Unable to access camera")
    exit()

try:
    while True:
        success, frame = camera.read()

        if not success:
            break

        results = model(
            frame,
            device=device,
            conf=0.5,
            verbose=False
        )

        annotated_frame = results[0].plot()

        cv2.imshow("SafeVision AI - Object Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()