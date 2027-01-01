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

        results = model(
            frame,
            device=device,
            imgsz=416,
            conf=0.25,
            verbose=False
        )

        boxes = results[0].boxes.cpu()

        for box in boxes:

            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            confidence = box.conf.item()

            class_id = int(box.cls.item())

            class_name = model.names[class_id].lower()

            # Assign bounding box colours
            if class_name.startswith("no_"):
                color = (0, 0, 255)

            elif class_name == "person":
                color = (255, 0, 0)

            else:
                color = (0, 255, 0)

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            label = f"{class_name} {confidence:.2f}"

            cv2.putText(
                frame,
                label,
                (x1, max(20, y1 - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

        cv2.imshow("SafeVision AI - PPE Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()