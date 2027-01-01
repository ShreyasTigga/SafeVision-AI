import cv2
import torch

from pathlib import Path
from ultralytics import YOLO

from rules.ppe_rules import (
    is_helmet_associated,
    is_vest_associated,
    get_ppe_status
)

from rules.incident_rules import IncidentManager
from services.incident_store import save_incident


BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "runs/ppe_v1/weights/best.pt"

device = 0 if torch.cuda.is_available() else "cpu"

# Independent detection and tracking instances
tracking_model = YOLO(str(MODEL_PATH))
ppe_model = YOLO(str(MODEL_PATH))

# Initialise incident manager
incident_manager = IncidentManager(
    violation_duration=5
)

# Initialise camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Unable to access camera")
    exit()

try:

    while True:

        success, frame = camera.read()

        if not success:
            break

        # STEP 1: Track individual people
        tracking_results = tracking_model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[5],
            device=device,
            imgsz=416,
            conf=0.25,
            verbose=False
        )

        # STEP 2: Detect PPE and missing PPE
        ppe_results = ppe_model.predict(
            frame,
            classes=[0, 2, 6, 11],
            device=device,
            imgsz=416,
            conf=0.25,
            verbose=False
        )

        workers = {}

        tracked_boxes = tracking_results[0].boxes.cpu()

        # STEP 3: Store individual worker information
        for box in tracked_boxes:

            if box.id is None:
                continue

            worker_id = int(box.id.item())

            coordinates = tuple(
                map(int, box.xyxy[0].tolist())
            )

            workers[worker_id] = {
                "box": coordinates,
                "detections": set()
            }

        # STEP 4: Associate PPE detections with workers
        for box in ppe_results[0].boxes.cpu():

            coordinates = tuple(
                map(int, box.xyxy[0].tolist())
            )

            class_id = int(box.cls.item())

            class_name = ppe_model.names[class_id].lower()

            candidates = []

            for worker_id, worker in workers.items():

                person_box = worker["box"]

                if class_name in ["helmet", "no_helmet"]:

                    if is_helmet_associated(
                        person_box, coordinates
                    ):
                        candidates.append(worker_id)

                elif class_name in ["vest", "no_vest"]:

                    if is_vest_associated(
                        person_box, coordinates
                    ):
                        candidates.append(worker_id)

            # Avoid assigning ambiguous detections
            if len(candidates) == 1:

                worker_id = candidates[0]

                workers[worker_id]["detections"].add(
                    class_name
                )

        # STEP 5: Initialise statuses for the current frame
        worker_statuses = {}

        # STEP 6: Determine each worker's safety status
        for worker_id, worker in workers.items():

            detections = worker["detections"]

            helmet_status = get_ppe_status(
                detections, "helmet", "no_helmet"
            )

            vest_status = get_ppe_status(
                detections, "vest", "no_vest"
            )

            # Store worker's safety status
            worker_statuses[worker_id] = {
                "NO_HELMET": helmet_status,
                "NO_VEST": vest_status
            }

            # Determine bounding box colour
            if "MISSING" in [helmet_status, vest_status]:

                color = (0, 0, 255)

            elif (
                helmet_status == "DETECTED"
                and vest_status == "DETECTED"
            ):

                color = (0, 255, 0)

            else:

                color = (0, 255, 255)

            x1, y1, x2, y2 = worker["box"]

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            labels = [
                f"Worker ID: {worker_id}",
                f"Helmet: {helmet_status}",
                f"Vest: {vest_status}"
            ]

            for i, label in enumerate(labels):

                cv2.putText(
                    frame,
                    label,
                    (x1, max(20, y1 + 20) + i * 22),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    color,
                    2
                )

        # STEP 7: Check for persistent violations
        new_incidents = incident_manager.update(
            worker_statuses
        )

        # STEP 8: Save incidents and photographic evidence
        for incident in new_incidents:

            save_incident(incident, frame)

        # STEP 9: Display the processed frame
        cv2.imshow(
            "SafeVision AI - Safety Engine",
            frame
        )

        # STEP 10: Exit application
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    camera.release()
    cv2.destroyAllWindows()