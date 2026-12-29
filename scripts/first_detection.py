# Runs pretrained YOLO on one photo using the CPU.
import sys
from pathlib import Path

from ultralytics import YOLO
from ultralytics.utils import ASSETS

CONFIDENCE = float(sys.argv[1])  # the number you type after the script name

model = YOLO("yolo26n.pt")  # small pretrained model, downloads the first time
photo = ASSETS / "bus.jpg"  # sample photo that comes with Ultralytics

result = model.predict(photo, conf=CONFIDENCE, device="cpu")[0]

for box in result.boxes:
    label = model.names[int(box.cls)]
    print(label, round(float(box.conf), 2), box.xyxy[0].int().tolist())

Path("outputs").mkdir(exist_ok=True)
result.save(f"outputs/first_detection_{CONFIDENCE}.jpg")
