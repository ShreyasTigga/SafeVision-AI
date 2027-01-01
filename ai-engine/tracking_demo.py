import cv2
import torch
from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "runs/ppe_v1/weights/best.pt"

device = 0 if torch.cuda.is_available() else "cpu"

model = YOLO(str(MODEL_PATH))

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Unable to access camera")
    exit()

try:
    while True:

        success, frame = camera.read()

        if not success:
            break

        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[5],
            device=device,
            imgsz=416,
            conf=0.25,
            verbose=False
        )

        annotated_frame = results[0].plot()

        cv2.imshow(
            "SafeVision AI - Worker Tracking",
            annotated_frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()