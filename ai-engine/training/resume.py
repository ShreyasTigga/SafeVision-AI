from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parents[1]


def resume_training():

    checkpoint = (
        BASE_DIR / "runs" / "ppe_v1" / "weights" / "last.pt"
    )

    model = YOLO(str(checkpoint))

    model.train(resume=True)


if __name__ == "__main__":
    resume_training()