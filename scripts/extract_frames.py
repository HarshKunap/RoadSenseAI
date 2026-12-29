# Saves one frame every few seconds from your videos, ready for labeling.
#
# 1. Name each video by its drive: drive01_a.mp4, drive01_b.mp4, drive02_a.mp4
# 2. Put it in data/incoming/train, data/incoming/val or data/incoming/test
# 3. Run: .venv\Scripts\python scripts\extract_frames.py --every 2
import argparse
from pathlib import Path

import cv2

parser = argparse.ArgumentParser()
parser.add_argument("--every", type=float, default=2, help="seconds between saved frames")
args = parser.parse_args()
if args.every <= 0:
    raise SystemExit("--every must be more than 0")

data = Path(__file__).resolve().parent.parent / "data"

# Find the videos, and stop if one drive is in two splits (that is leakage).
videos = []
split_of_drive = {}
for split in ["train", "val", "test"]:
    for video in sorted((data / "incoming" / split).glob("*")):
        if video.suffix.lower() not in [".mp4", ".mov", ".avi", ".mkv"]:
            continue
        drive = video.stem.split("_")[0].lower()
        if split_of_drive.setdefault(drive, split) != split:
            raise SystemExit(f"{drive} is in both {split_of_drive[drive]} and {split}. Keep it in one.")
        videos.append((split, video))

if not videos:
    raise SystemExit("No videos found in data/incoming/train, val or test.")

# Read each video and save every Nth frame.
for split, video in videos:
    folder = data / "my_dataset" / "images" / split
    folder.mkdir(parents=True, exist_ok=True)

    reader = cv2.VideoCapture(str(video))
    fps = reader.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, round(fps * args.every))

    number = 0
    saved = 0
    while True:
        ok, frame = reader.read()
        if not ok:
            break
        if number % step == 0:
            image = folder / f"{video.stem}_f{number:06d}.jpg"
            if not cv2.imwrite(str(image), frame):
                raise SystemExit(f"Could not save {image}")
            saved += 1
        number += 1
    reader.release()

    print(f"{split}/{video.name}: read {number} frames, saved {saved}")
