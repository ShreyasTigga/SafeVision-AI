import cv2
import torch
from ultralytics import YOLO

device = 0 if torch.cuda.is_available() else "cpu"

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

        boxes = results[0].boxes.cpu()

        for box in boxes:

            # Extract coordinates
            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            # Extract confidence
            confidence = box.conf.item()

            # Extract class information
            class_id = int(box.cls.item())
            class_name = model.names[class_id]

            if class_name != "person":
                continue

            # Draw bounding box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # Create label
            label = f"{class_name} {confidence:.2f}"

            cv2.putText(
                frame,
                label,
                (x1, max(20, y1 - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        cv2.imshow("SafeVision AI", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()