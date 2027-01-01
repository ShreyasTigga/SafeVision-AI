import cv2
import json

from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


BASE_DIR = Path(__file__).resolve().parents[1]

EVIDENCE_DIR = BASE_DIR / "storage" / "evidence"

INCIDENT_DIR = BASE_DIR / "storage" / "incidents"

EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

INCIDENT_DIR.mkdir(parents=True, exist_ok=True)


def save_incident(incident, frame):

    incident_id = str(uuid4())

    timestamp = datetime.now(timezone.utc).isoformat()

    image_path = EVIDENCE_DIR / f"{incident_id}.jpg"

    json_path = INCIDENT_DIR / f"{incident_id}.json"

    success = cv2.imwrite(str(image_path), frame)

    if not success:
        raise IOError("Unable to save incident evidence")

    record = {
        "incident_id": incident_id,
        "camera_id": "CAM_001",
        "timestamp": timestamp,
        **incident,
        "evidence": image_path.relative_to(
            BASE_DIR
        ).as_posix()
    }

    with open(json_path, "w", encoding="utf-8") as file:

        json.dump(record, file, indent=4)

    print("\nNEW SAFETY INCIDENT")

    print(json.dumps(record, indent=4))

    return record