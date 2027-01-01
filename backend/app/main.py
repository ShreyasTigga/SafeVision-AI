import json

from pathlib import Path
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse


app = FastAPI(
    title="SafeVision AI API",
    description="AI Workplace Safety Monitoring System",
    version="1.0.0"
)


BASE_DIR = Path(__file__).resolve().parents[2]

STORAGE_DIR = BASE_DIR / "ai-engine" / "storage"

INCIDENT_DIR = STORAGE_DIR / "incidents"

EVIDENCE_DIR = STORAGE_DIR / "evidence"


# Health check API
@app.get("/")
def home():

    return {
        "application": "SafeVision AI",
        "status": "running",
        "version": "1.0.0"
    }


# Retrieve all incidents
@app.get("/api/incidents")
def get_incidents():

    incidents = []

    for file in INCIDENT_DIR.glob("*.json"):

        try:

            with open(file, "r", encoding="utf-8") as f:

                incident = json.load(f)

            incidents.append(incident)

        except json.JSONDecodeError:

            # A record may still be getting written
            continue

    incidents.sort(
        key=lambda incident: incident["timestamp"],
        reverse=True
    )

    return incidents


# Retrieve a specific incident
@app.get("/api/incidents/{incident_id}")
def get_incident(incident_id: UUID):

    file_path = INCIDENT_DIR / f"{incident_id}.json"

    if not file_path.is_file():

        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    try:

        with open(file_path, "r", encoding="utf-8") as f:

            return json.load(f)

    except json.JSONDecodeError:

        raise HTTPException(
            status_code=503,
            detail="Incident record is not ready"
        )


# Retrieve incident evidence
@app.get("/api/evidence/{incident_id}")
def get_evidence(incident_id: UUID):

    image_path = EVIDENCE_DIR / f"{incident_id}.jpg"

    if not image_path.is_file():

        raise HTTPException(
            status_code=404,
            detail="Evidence not found"
        )

    return FileResponse(
        path=image_path,
        media_type="image/jpeg"
    )