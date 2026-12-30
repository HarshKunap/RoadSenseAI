# Runs YOLO + ByteTrack on a video. Saves a video with boxes and a JSONL file with the details.
# Run: .venv\Scripts\python scripts\track_video.py path\to\video.mp4
import json
import sys
from pathlib import Path

import cv2
from ultralytics import YOLO

CONFIDENCE = 0.10  # low on purpose: ByteTrack uses weak boxes to keep following an object
ROAD_CLASSES = [0, 1, 2, 3, 5, 7]  # person, bicycle, car, motorcycle, bus, truck

video = Path(sys.argv[1])
model = YOLO("yolo26n.pt")

reader = cv2.VideoCapture(str(video))
fps = reader.get(cv2.CAP_PROP_FPS) or 30
reader.release()

Path("outputs").mkdir(exist_ok=True)
writer = None

with open(f"outputs/{video.stem}_tracked.jsonl", "w") as log:
    # stream=True handles one frame at a time, so long videos don't fill the memory
    results = model.track(video, tracker="bytetrack.yaml", conf=CONFIDENCE, classes=ROAD_CLASSES,
                          stream=True, verbose=False)

    for number, result in enumerate(results):
        picture = result.plot()  # the frame with boxes drawn on it

        if writer is None:
            height, width = picture.shape[:2]
            codec = cv2.VideoWriter_fourcc(*"mp4v")
            writer = cv2.VideoWriter(f"outputs/{video.stem}_tracked.mp4", codec, fps, (width, height))
        writer.write(picture)

        for box in result.boxes:
            log.write(json.dumps({
                "frame": number,
                "time_s": round(number / fps, 2),
                "label": model.names[int(box.cls)],
                "confidence": round(float(box.conf), 2),
                "box_xyxy": box.xyxy[0].int().tolist(),
                "track_id": int(box.id) if box.id is not None else None,
            }) + "\n")

writer.release()
print(f"Done: {number + 1} frames. Look in the outputs folder.")
