# Simulation demonstrations

Original Turtlesim recordings supplied by the project author. The videos illustrate three controller profiles; their precise workload, duration and logged metrics have not been independently extracted from the recordings.

| Recording | Linear gain | Angular gain | Configured max linear speed | Configured positive angular limit | Normal captures/min | Stress captures/min |
|---|---:|---:|---:|---:|---:|---:|
| [A — Baseline](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/baseline.mp4) | 1.5 | 6.0 | 2.0 | 4.0 | 40.34 | — |
| [B — Fast](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/fast.mp4) | 3.0 | 8.0 | 4.0 | 6.0 | 56.47 | 84.71 |
| [C — Aggressive](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/aggressive.mp4) | 5.0 | 12.0 | 5.0 | 8.0 | 57.02 | 111.93 |

The table summarizes the separate [benchmark experiments](../../benchmarks/README.md). For controller details and the asymmetric negative angular limit, see [architecture](../architecture.md).

These links open the raw MP4 files directly. If your browser downloads a recording instead of playing it, open the downloaded file locally.
