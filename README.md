# RoadSenseAI

Detects and tracks road users in recorded dashcam videos, with a focus on Indian roads.

The main question: **does fine-tuning YOLO on my own labeled road footage make it better on drives it has never seen?**

This is an offline student research project. It is not a driver assistance or safety system.

## Status

- [x] Object detection on images and video
- [x] Object tracking with ByteTrack
- [x] Labeling rules and label suggestion script
- [ ] Record and label my own road videos
- [ ] Score the pretrained model on a held-out test set
- [ ] Fine-tune and compare both models on the same test set

No fine-tuned results yet. They will be added here once measured.

## Findings so far

From one 14-second traffic clip, using the pretrained YOLO26n model:

- **Autos are not recognised.** The pretrained model has no autorickshaw class.
- **Motorcycles are often missed.** Only 16 of 333 frames had a motorcycle box.
- **Labels are unstable.** One minibus was called a truck, a bus and a car while keeping the same tracking ID.
- **Tracking reduced flickering.** The number of boxes changed in 109 frame-to-frame steps with ByteTrack (confidence 0.10), compared with 224 without it (confidence 0.25).

These are observations from a single clip, not accuracy scores. Details are in the [training log](docs/training_log.md).

## How it works

```
Road video -> YOLO finds objects -> ByteTrack gives each one an ID -> boxed video + JSONL file
```

Each line of the JSONL file is one detected object:

```json
{"frame": 42, "time_s": 1.4, "label": "car", "confidence": 0.87, "box_xyxy": [310, 220, 480, 350], "track_id": 3}
```

For training, frames are taken from my videos, YOLO suggests boxes, and I correct them by hand using fixed [labeling rules](docs/labeling_rules.md). The seven classes are person, bicycle, car, motorcycle, bus, truck and autorickshaw. All videos from one drive stay in a single train, validation or test split, so the test footage is always new to the model.

## Setup

Windows with an NVIDIA GPU. Developed with Python 3.13 on an RTX 4090 Laptop GPU.

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
.venv\Scripts\python -m pip install ultralytics
.venv\Scripts\python scripts\check_gpu.py
```

## Usage

Detect or track objects in a video. Results are saved in `outputs`.

```powershell
.venv\Scripts\python scripts\detect_video.py path\to\video.mp4
.venv\Scripts\python scripts\track_video.py path\to\video.mp4
```

Prepare training frames from videos in `data\incoming\train`, `val` or `test`:

```powershell
.venv\Scripts\python scripts\extract_frames.py --every 2
.venv\Scripts\python scripts\suggest_labels.py data\my_dataset\images\train
```

## Data and privacy

Videos, frames, labels and model weights are not included in this repository, because road footage can show faces and number plates.

## Credits

- Machine learning, data and evaluation: Harshith Kunaparaju
- Built with [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) (AGPL-3.0), ByteTrack, PyTorch, OpenCV and X-AnyLabeling
- AI assistants (Claude and ChatGPT) helped with planning, code and documentation. I ran the experiments and made the modeling decisions.
