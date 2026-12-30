# Training Log

## Experiment 1: Confidence threshold

**Date:** 29 Dec 2026

**Question:** How does the threshold change what YOLO detects?

**Setup:** YOLO26n pretrained, sample street photo, CPU

**Tried:** 0.10, 0.25, 0.70

**What happened:** At 0.25, YOLO found the bus and all 4 people. At 0.70, it missed one person who was cut off at the edge of the photo. At 0.10, it found everything from 0.25 but also labeled a no-parking sign as a stop sign.

**What I chose and why:** I chose 0.25 as my starting point. It found every bus and person in the photo without any wrong boxes. Going down to 0.10 only added a mistake.

**What I learned:** High recall doesn't necessarily mean better results. A lower threshold finds more objects but can add false positives, while a higher one can miss real objects. This was only one photo, so I need to test the threshold again on my own road videos.

## Experiment 2: Pretrained YOLO on Indian traffic

**Date:** 30 Dec 2026

**Question:** How well does the pretrained model work on a real Indian road video?

**Setup:** YOLO26n pretrained, confidence 0.25, 14-second stock clip filmed inside a car in Trivandrum

**What happened:**

- The boxes flickered a lot. The number of boxes changed in 224 of 332 frame-to-frame steps.
- The bike was missed for most of the video. Only 16 of 333 frames had a motorcycle box.
- It confused a minibus between bus and truck.
- It missed vehicles on the other side of the road.
- It labeled a white board on the left as a truck.
- It did not recognise the auto.

**Biggest weakness:** When there is a bike with a rider, the model often marks the person and overlooks the bike. Flickering is also a big issue.

**What I will try next:** Link objects between frames with tracking to reduce the flickering, so the same object keeps the same ID.

**What my training data needs:** Bikes with riders (both labeled), autos, minibuses, and small or partly hidden vehicles.

## Experiment 3: Adding ByteTrack

**Date:** 30 Dec 2026

**Question:** Does linking objects between frames reduce the flickering?

**Setup:** YOLO26n pretrained with ByteTrack, confidence 0.10, same clip as Experiment 2

**What happened:**

- The number of boxes changed in 109 frame-to-frame steps, down from 224 without tracking.
- The white car in front kept the same ID for all 333 frames.
- The minibus kept one ID for 309 frames, but its label changed 76 times: truck 161, bus 101, car 47.
- In 75 frames the minibus also had a duplicate box with a different ID.

**What I learned:** Tracking follows an object but does not fix a wrong label. The minibus was the clearest failure. Fixing it needs training on correctly labeled frames.

**Decision:** Wrote fixed labeling rules before labeling any frames. See `labeling_rules.md`.
