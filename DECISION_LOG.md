# Decision & Trial Log

Every meaningful decision, research trial, experiment, and the reasoning behind the final choice goes here, in chronological order, so the story reads top-to-bottom from project start to current state.

## Entry format
```
### [Phase N] Decision: <title>
Date:
Question: what needed to be decided
Options considered:
Research/topics studied:
Trial(s) run (if applicable): setup, data, results, numbers
Decision:
Reasoning:
```

---

## Log

### [Phase 0] Decision: Project scope & architecture
**Date:** 2026-08-29

**Question:** How should this rebuild differ from the original notebook project, and what should the end deliverable look like?

**Options considered:** (a) polished portfolio piece, (b) research/experimentation platform, (c) practical real-use tool, (d) quick prototype — crossed with per-frame vs tracked identity, hardcoded vs automatic team colors, and notebook vs package+CLI.

**Decision:** Research/experimentation platform; persistent tracking (ByteTrack/BoT-SORT); automatic team-color clustering; installable Python package + CLI; no data/models reused from the original.

**Reasoning:** Primary motivation is deepening AI/CV engineering skill (stated goal), so the design favors modularity, swappable components, and measurable accuracy over speed of delivery. Full table of decisions in `SESSION_STATE.md`.

### [Phase 1] Decision: Which Dataset to use for detecting tracking objects
**Date**: 2026-09-07
**Question**: Which dataset we will use to train our object detector to detect the players, goalkeepers, referees and ball

**Options considered**:
1. **Football-Players-Detection** (Roboflow Universe, yolo-class family)
   - Widely reused
   - Includes ball, goalkeeper, player, and referee classes
   - Exports directly to YOLO format

2. **SoccerNet Tracking (sn-tracking)**
   - Professional broadcast footage, ~225,375 annotated frames (200x30s clips + one 45-min half + 12 full matches)
   - MOT-style ground truth, but **class-agnostic**: `gt.txt` is `frame, track_id, bbox, ...` with no player/goalkeeper/referee labels; the challenge explicitly ignores object class
   - Role labels (player/goalkeeper/referee/other) exist only in the separate **SoccerNet-GSR** benchmark (2024), as track-level attributes needing a join, in a non-training-ready format
   - Requires a research-use NDA from SoccerNet (not an instant download); data cannot be redistributed in a public repo

3. **Adit-jain/Soccana_player_ball_detection_v1** (Hugging Face)
   - 23,372 images, YOLO + COCO formats -- much larger than option 1
   - Only 3 classes: player, referee, ball -- **no separate goalkeeper class**
   - Pairs with a matching keypoint dataset from the same author (one consistent source)

**Research/topics studied**: inspected the whole 3 datasets to find the points of strength and weaknesses of all of them.

**Trial(s) run (if applicable)**: did not try any of them.

**Decision**: option 1 (Roboflow Football-Players-Detection, 4-class YOLO format).

**Reasoning**: Of the datasets compared, it is the only one that exposes **goalkeeper as an explicit detection class** in a training-ready format. This matters for our pipeline: the automatic team-colour clustering step (Phase 0 architecture decision) assumes two outfield kit colours. Goalkeepers wear a third, contrasting kit; if the detector labels them as `player`, their colour becomes an outlier that distorts the 2-cluster assignment. Having the model emit a `goalkeeper` class directly lets us route those detections around the clustering step with no extra heuristics.
- SoccerNet-Tracking (225k frames) was rejected for this purpose: its annotations carry no class/role labels at all, so it would need substantial label engineering (and an NDA) before it could train a 4-class detector. The role labels live in SoccerNet-GSR, which is heavier still.
- Soccana (23k images) has more data but no goalkeeper class.

**Trade-off accepted**: this dataset is small (confirm the exact count on download -- Roboflow forks of `3zvbc` range from ~370 to ~9,400 images; the canonical `roboflow-jvuqo` base is ~660). Mitigation: fine-tune from COCO-pretrained weights rather than training from scratch.

**Deferred / revisit**: once an end-to-end baseline exists with measured metrics, run a documented experiment on whether scaling up to SoccerNet-GSR-grade data (with the required format conversion + NDA) actually improves detection/tracking numbers. Pay that cost only if the metrics justify it.

### [Phase 1] Decision: Which Dataset to use for Pitch keypoints detection
**Date**: 2026-09-07
**Question**: Which dataset we will use to train our object detector to detect the keypoints of the pitch

**Options considered**:
1. **[Soccer Field Keypoints Detection](https://universe.roboflow.com/soccer-pitch-u7hw9/soccer-field-keypoints-detection)** (Roboflow Universe)
   - 32-point schema
   - Already in YOLO-pose-compatible keypoint format

2. **[football-field-detection](https://universe.roboflow.com/roboflow-jvuqo/football-field-detection-f07vi)** (Roboflow, official)
   - This is the dataset behind the `roboflow/sports` repo

3. **[SoccerNet Field Localization / Camera Calibration Challenge](https://www.soccer-net.org/tasks/field-localization)**
   - Academic gold standard; 25,506 images + 226,305 annotated polylines (2023 edition)
   - Annotations are **polylines (pitch line segments), not keypoints** -- needs conversion to a keypoint schema before a pose model can use it
   - Requires a research-use NDA; data cannot be redistributed in a public repo

4. **[Adit-jain/Soccana_Keypoint_detection_v1](https://huggingface.co/datasets/Adit-jain/Soccana_Keypoint_detection_v1)** (Hugging Face)
   - Pairs with the matching player/ball detection dataset from the same author

**Research/topics studied**: What is pose detection. inspected the whole 4 datasets to find the points of strength and weaknesses of all of them
**Trial(s) run (if applicable)**: did not try any of them yet.
**Decision**: football-field-detection (`roboflow-jvuqo`, ~317 images).

**Reasoning**:
- **Correct annotation format**: genuine keypoint annotations (x, y + visibility per landmark), which satisfies the Phase 0 architecture decision to use a real pose model instead of the original project's bbox-centre-as-point hack. (SoccerNet Calibration, though far larger at 25.5k images, stores polylines, not keypoints -- using it would require building a keypoint schema and regenerating labels.)
- **Permissive licence**: MIT on the `roboflow-jvuqo` base project (some community forks are CC BY 4.0 -- use the base).
- **Proven for this exact task**: this is the dataset behind the `roboflow/sports` reference implementation, whose published field-detection model is a YOLOv8-pose model. That is working evidence that a ~317-image keypoint set is sufficient to train an adequate pose model for tactical-map calibration.

**Trade-off accepted**: small dataset. Same mitigation as Decision A -- fine-tune from COCO-pose pretrained weights.

**Deferred / revisit**: SoccerNet Calibration as a future data-scaling experiment, if baseline calibration error (reprojection-error metric) turns out too high.


### [Phase 1] Decision: Which object detection architecture we will use
**Date**: 2026-09-07
**Question**: Which object detector we will use to train it on these datasets and use it in this project
**Options considered**:
1. **YOLO v8** 
2. **YOLO v11**
**Research/topics studied**: 
1. **One-stage vs. two-stage detectors — why one-stage (YOLO-family, SSD) dominates real-time video, and what two-stage (Faster R-CNN) buys you instead**
2. **Anchor-based vs. anchor-free detection heads — YOLOv8+ moved anchor-free; understand what that changed and why**
3. **YOLO version lineage (v5 vs v8 vs v9/v10 vs 11) — architectural differences, and critically, which versions natively support a pose/keypoint task (you need this for Decision B's model, not just detection)**
4. **License implications: Ultralytics ships under AGPL-3.0. Understand what that requires of you if you publish this repo publicly, vs. alternatives like RF-DETR or Detectron2 (Apache-2.0) — this is a real decision with consequences, not a footnote**
5. **Small/fast object detection — why the ball (tiny, motion-blurred, frequently occluded) is the hardest class in this whole project, and how input resolution and multi-scale detection heads affect small-object recall**
6. **Keypoint estimation approaches — how a pose head (heatmap or direct regression) actually predicts (x, y, visibility) per point, and why that's a fundamentally different (and better) formulation than the original's bbox-center hack**
7. **Transfer learning basics — fine-tuning from COCO-pretrained weights vs. training from scratch, and roughly how much data fine-tuning actually needs**
8. **Detection evaluation metrics — mAP@0.5, mAP@0.5:0.95, precision/recall — you'll need these to judge whether your trained model is actually good, not just eyeball the video output**

**Trial(s) run (if applicable)**: did not try any of them yet.

**Decision**: YOLO v11 as a option A and YOLO v8 as option B and will train both and make a comparison between them throughout the project.

**Reasoning**: both of them are anchor free and and support pose detections. YOLO v8 is the most one used for research purposes and has a lot of question bank that could help me as someone still learning. YOLO v11 showed a huge advantage over YOLO v8 as it has much better accuracy as it has a better detection network according to ultralytics documentations. YOLOv9 and YOLOv10 were excluded because the Ultralytics framework ships pose/keypoint variants only for v8 and v11, and Decision B needs a pose model -- restricting the family to {v8, v11} keeps one framework across both models.

---
