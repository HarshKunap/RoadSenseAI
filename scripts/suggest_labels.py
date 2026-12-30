# YOLO suggests boxes for unlabeled images. You then check and correct them in X-AnyLabeling.
# Run: .venv\Scripts\python scripts\suggest_labels.py data\my_dataset\images\train
import json
import sys
from pathlib import Path

from ultralytics import YOLO

CONFIDENCE = 0.25
ROAD_CLASSES = [0, 1, 2, 3, 5, 7]  # person, bicycle, car, motorcycle, bus, truck (no autos)

folder = Path(sys.argv[1])
model = YOLO("yolo26x.pt")  # the largest model: slower, but better suggestions

for image in sorted(folder.glob("*.jpg")):
    label_file = image.with_suffix(".json")
    if label_file.exists():
        print("Skipped, already labeled:", image.name)
        continue

    result = model.predict(image, conf=CONFIDENCE, classes=ROAD_CLASSES, imgsz=1280, verbose=False)[0]
    height, width = result.orig_shape

    shapes = []
    for box in result.boxes:
        left, top, right, bottom = box.xyxy[0].tolist()
        shapes.append({
            "label": model.names[int(box.cls)],
            "shape_type": "rectangle",
            "points": [[left, top], [right, top], [right, bottom], [left, bottom]],
            "group_id": None,
            "description": "",
            "difficult": False,
            "flags": {},
            "attributes": {},
        })

    label_file.write_text(json.dumps({
        "version": "4.3.5",
        "flags": {},
        "shapes": shapes,
        "imagePath": image.name,
        "imageData": None,
        "imageHeight": height,
        "imageWidth": width,
    }, indent=2))
    print(image.name, "-", len(shapes), "suggested boxes")
