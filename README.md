# Football Analytics Research Platform

A from-scratch, research-oriented rebuild of a football (soccer) video analytics pipeline: player/ball/referee detection, multi-object tracking, automatic camera calibration, automatic team identification, and projection of every detection onto a real-world pitch coordinate system.

## Status
🚧 Early development. Architecture and tooling decisions are in progress; nothing is runnable yet.

## Why this project exists
This is being built primarily to develop real computer vision / applied ML engineering skill, not just to produce a demo video. Every non-trivial technical decision — detector architecture, tracking algorithm, calibration method, team-clustering approach — is researched, trialed, and documented rather than assumed. See [`DECISION_LOG.md`](./DECISION_LOG.md) for the full trail of decisions and reasoning behind each one.

## Goals
- Detect players, referees, and the ball in broadcast football video
- Track each detection with a persistent ID across frames, not just per-frame detection
- Automatically calibrate the camera view to a real-world pitch coordinate system (meters) via detected pitch landmarks — no manual per-video setup
- Automatically group players into teams by kit color — no hardcoded per-match colors
- Measure and report the accuracy of each stage (calibration error, tracking stability, classification accuracy, runtime), not just produce a nice-looking output video

## Planned architecture
```
football_analytics/
  config.py                 # run configuration schema
  detection/                # player/ball/referee detector, pitch-keypoint detector
  tracking/                 # persistent player/ball ID tracking
  calibration/              # homography estimation, pitch coordinate model
  teams/                    # jersey color extraction + clustering
  ball/                     # ball trajectory smoothing
  pipeline/                 # per-frame and per-video orchestration
  viz/                      # annotated frame + tactical map rendering
  metrics/                  # evaluation harness
  cli.py                    # command-line entry point
configs/                    # per-run YAML configs
scripts/                    # training / evaluation entry points
tests/
```

## Development log
Decisions and experiment results are tracked in [`DECISION_LOG.md`](./DECISION_LOG.md) as the project progresses.

## License
TBD
