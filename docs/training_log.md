# Training Log

## Experiment 1: Confidence threshold

**Date:** 29 Dec 2026

**Question:** How does the threshold change what YOLO detects?

**Setup:** YOLO26n pretrained, sample street photo, CPU

**Tried:** 0.10, 0.25, 0.70

**What happened:** At 0.25, YOLO found the bus and all 4 people. At 0.70, it missed one person who was cut off at the edge of the photo. At 0.10, it found everything from 0.25 but also labeled a no-parking sign as a stop sign.

**What I chose and why:** I chose 0.25 as my starting point. It found every bus and person in the photo without any wrong boxes. Going down to 0.10 only added a mistake.

**What I learned:** High recall doesn't necessarily mean better results. A lower threshold finds more objects but can add false positives, while a higher one can miss real objects. This was only one photo, so I need to test the threshold again on my own road videos.
