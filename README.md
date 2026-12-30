
# SafeVision AI

## AI-Powered Workplace Safety Monitoring and Incident Detection System

SafeVision AI is an intelligent computer vision-based workplace safety monitoring system designed to identify potential safety violations, monitor personal protective equipment (PPE), track workers and automatically generate incident records with photographic evidence.

The system uses a custom-trained YOLO26n deep learning model, GPU-accelerated inference and a FastAPI backend to support real-time workplace safety monitoring in industrial environments, construction sites, warehouses and coal mines.

## Project Status

Under active development.

## Features

- Real-time PPE detection using YOLO26n
- Custom-trained object detection model with 12 classes
- GPU-accelerated inference using NVIDIA CUDA and PyTorch
- Multi-person tracking using ByteTrack
- Worker-specific PPE association
- Helmet and safety vest compliance evaluation
- Time-based potential safety violation detection
- Duplicate incident prevention
- Automated photographic evidence capture
- JSON-based incident logging
- FastAPI REST APIs
- Interactive Swagger API documentation

## Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python |
| Deep Learning Model | YOLO26n |
| Deep Learning Framework | PyTorch |
| Computer Vision | OpenCV |
| Numerical Computing | NumPy |
| Object Tracking | ByteTrack |
| GPU Acceleration | NVIDIA CUDA |
| Backend | FastAPI |
| API Server | Uvicorn |
| Database (Planned) | PostgreSQL, SQLAlchemy |
| Frontend (Planned) | Next.js |

## System Architecture

```mermaid
flowchart TD
    A[Camera or Video Input] --> B[OpenCV]
    B --> C[YOLO26n PPE Detection]
    B --> D[ByteTrack Worker Tracking]
    C --> E[PPE Association Engine]
    D --> E
    E --> F[Safety Rule Engine]
    F --> G[Time-Based Violation Detection]
    G --> H[Incident Generation]
    H --> I[JSON Incident Storage]
    H --> J[Photographic Evidence]
    I --> K[FastAPI Backend]
    J --> K
    K -.-> L[PostgreSQL - Planned]
    K -.-> M[Next.js Dashboard - Planned]
```

## Machine Learning Model

The system uses transfer learning to fine-tune a pretrained YOLO26n model on the Ultralytics Construction-PPE dataset.

### Training Configuration

| Parameter | Value |
|-----------|-------|
| Model | YOLO26n |
| Training Images | 800 |
| Validation Images | 200 |
| Classes | 12 |
| Epochs | 30 |
| Image Size | 416 |
| Batch Size | 4 |
| GPU | NVIDIA GeForce GTX 1650 |
| GPU Memory | 4 GB |
| Optimizer | AdamW |
| Learning Rate | 0.000625 |

### Model Performance

| Metric | Initial Model (1 Epoch) | Trained Model (30 Epochs) |
|--------|-------------------------|---------------------------|
| Precision | 74.0% | 79.8% |
| Recall | 27.0% | 58.5% |
| mAP@50 | 32.0% | 64.1% |
| mAP@50-95 | 19.8% | 43.5% |

Additional results:

- Model size: 5.4 MB
- Measured GPU inference time: 8.4 ms per image
- Validation images: 200

These results are based on the dataset's validation split, not an independent real-world test dataset.

### Supported Detection Classes

- Person
- Helmet
- Gloves
- Safety Vest
- Boots
- Goggles
- No Helmet
- No Gloves
- No Vest
- No Boots
- No Goggles
- Forklift

The current safety rule engine focuses on helmet and vest detection.

## Incident Detection Workflow

1. Capture a video frame.
2. Detect workers and protective equipment.
3. Assign temporary tracking IDs to workers.
4. Associate PPE detections with individual workers.
5. Evaluate potential safety violations.
6. Monitor persistent violations for five seconds.
7. Capture photographic evidence.
8. Generate a structured incident record.
9. Prevent duplicate alerts for ongoing violations.

## Project Structure

```text
SafeVision-AI/
├── ai-engine/
│   ├── datasets/
│   ├── models/
│   ├── training/
│   │   ├── ppe.yaml
│   │   ├── train.py
│   │   └── resume.py
│   ├── rules/
│   │   ├── ppe_rules.py
│   │   └── incident_rules.py
│   ├── services/
│   │   └── incident_store.py
│   ├── storage/
│   │   ├── evidence/
│   │   └── incidents/
│   ├── main.py
│   ├── yolo_demo.py
│   ├── detection.py
│   ├── ppe_detection.py
│   ├── tracking_demo.py
│   └── safety_engine.py
├── backend/
│   └── app/
│       ├── __init__.py
│       └── main.py
├── .gitignore
├── LICENSE
└── README.md
```

Datasets, model checkpoints, virtual environments and incident evidence are excluded from Git history.

## Installation

### AI Engine

Navigate to the AI engine directory:

```powershell
cd ai-engine
```

Create and activate the virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install ultralytics==8.4.254 opencv-python numpy lap
```

For compatible NVIDIA GPUs, install CUDA-enabled PyTorch using the appropriate instructions at:

https://pytorch.org/get-started/locally/

### Dataset Preparation

Download the Construction-PPE dataset from:

https://github.com/ultralytics/assets/releases/download/v0.0.0/construction-ppe.zip

Extract it into:

```text
ai-engine/datasets/construction-ppe/
```

Update the dataset path in `training/ppe.yaml` to match your local installation.

Download the original pretrained YOLO26n model:

```powershell
python -c "from ultralytics import YOLO; YOLO('yolo26n.pt')"
```

### Model Training

```powershell
python training/train.py
```

Ensure the trained model is available at:

```text
runs/ppe_v1/weights/best.pt
```

If the training run generates a different directory name, update the model path in the inference scripts accordingly.

### Run the Safety Engine

```powershell
python safety_engine.py
```

Press Q to close the camera window.

### Backend Setup

Open a separate terminal from the project root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install fastapi "uvicorn[standard]"
```

Start the backend:

```powershell
python -m uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API health check |
| GET | /api/incidents | Retrieve all incidents |
| GET | /api/incidents/{incident_id} | Retrieve individual incident |
| GET | /api/evidence/{incident_id} | Retrieve photographic evidence |

## Development Roadmap

- [x] Computer vision fundamentals
- [x] GPU acceleration
- [x] Custom YOLO model training
- [x] Real-time PPE detection
- [x] Multi-person tracking
- [x] PPE association engine
- [x] Time-based violation detection
- [x] Incident logging and evidence capture
- [x] FastAPI backend
- [ ] PostgreSQL integration
- [ ] User authentication and authorization
- [ ] Incident review workflow
- [ ] Next.js monitoring dashboard
- [ ] Live camera streaming
- [ ] Restricted-zone monitoring
- [ ] Independent model testing and optimization
- [ ] Dockerized deployment
- [ ] CI/CD pipeline

## Dataset Attribution

This project uses the Ultralytics Construction-PPE dataset, distributed under the Creative Commons Attribution 4.0 International License.

Dataset source:
https://docs.ultralytics.com/datasets/detect/construction-ppe/

## Disclaimer

SafeVision AI is an educational and research-oriented prototype. Its predictions may contain false positives and false negatives. It is not a replacement for certified industrial safety systems, safety personnel or human supervision.

The current API is intended for local development and does not yet implement production-grade authentication or access controls.

## License

This project is intended to be distributed under the GNU Affero General Public License v3.0.

Third-party datasets, models and dependencies remain subject to their respective licensing requirements.

## Author

Shreyas Vaibhav Tigga
