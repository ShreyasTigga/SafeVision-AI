from pathlib import Path
import torch
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parents[1]


def train_model():

    device = 0 if torch.cuda.is_available() else "cpu"

    print(f"Training device: {device}")

    model = YOLO(str(BASE_DIR / "yolo26n.pt"))

    model.train(
        data=str(BASE_DIR / "training" / "ppe.yaml"),
        epochs=30,
        imgsz=416,
        batch=4,
        device=device,
        workers=0,
        amp=False,
        cache=False,
        project=str(BASE_DIR / "runs"),
        name="ppe_v1"
    )


if __name__ == "__main__":
    train_model()