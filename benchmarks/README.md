# Controller benchmark report

## Method

The six short tests were reported by the project author. The seventh (endurance) was independently audited from the uploaded endurance_test.log. Normal trials used a 1.0 s spawn period and capacity 10; stress trials used 0.1 s and capacity 20. Configured seed: 42, spawn coordinates 1–10, loop 0.05 s, capture radius 0.4 and heading tolerance 0.3 rad. Fresh simulations started each trial. Actual sequence timing can vary because the capacity gate and ROS scheduling depend on controller performance.

| Profile | Linear gain | Angular gain | Max linear speed | Positive angular limit |
|---|---:|---:|---:|---:|
| A — Baseline | 1.5 | 6.0 | 2.0 | 4.0 |
| B — Fast | 3.0 | 8.0 | 4.0 | 6.0 |
| C — Aggressive | 5.0 | 12.0 | 5.0 | 8.0 |
| D — Smooth | 1.0 | 3.0 | 2.0 | 3.0 |

**Important:** in the benchmarked code the negative angular limit is always −4.0 rad/s. These are the configured positive limits, not symmetric magnitude limits. The control implementation was intentionally preserved during repository organization.

## Simulation recordings

[Baseline](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/baseline.mp4) · [Fast](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/fast.mp4) · [Aggressive](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/aggressive.mp4)

These are author-provided demonstrations; the benchmark measurements below are separate reported trials, not measurements extracted from the video files.

## Results

See [results.csv](results.csv) for the six reported trials and derived metrics.

| Profile / workload | Spawned | Captured | Seconds | Captures/min | Hunt (s) | Distance |
|---|---:|---:|---:|---:|---:|---:|
| A / normal | 88 | 80 | 119 | 40.34 | 1.40 | 119.43 |
| B / normal | 118 | 112 | 119 | 56.47 | 0.97 | 228.75 |
| C / normal | 118 | 113 | 118.9 | 57.02 | 0.95 | 327.80 |
| D / normal | 63 | 53 | 118.9 | 26.75 | 2.15 | 90.05 |
| B / stress | 188 | 168 | 119 | 84.71 | 0.64 | 163.95 |
| C / stress | 242 | 222 | 119 | 111.93 | 0.46 | 228.79 |

![Throughput](../docs/assets/throughput.svg)
![Hunt time](../docs/assets/hunt-time.svg)
![Distance per capture](../docs/assets/distance-per-capture.svg)

B versus A under normal load: throughput +40.0%, average hunt duration −30.7%. C versus B under stress: throughput +32.14%, hunt duration −28.13%; distance per capture increases by about 5.6%. At normal load, B and C approach the nominal 60 targets/min supply ceiling. At high density, nearest-target selection likely reduces travel per capture, but initial target distance was not instrumented to confirm this explanation.

## Endurance audit

[Machine-readable summary](endurance_summary.json) · [Per-minute counts](endurance_minutes.csv)

![Endurance](../docs/assets/endurance.svg)

Observed window: 898.682 s from spawner startup log to the final timestamp. 1,743 unique spawns, 1,723 unique accepted requests, 1,723 unique confirmed captures; 20 remaining. All 89 periodic spawner reports satisfy spawned = captured + active. Observed active target counts never exceed 20; no error/warning/traceback matches. No accepted request lacked a matching confirmation. The last controller report (890 s) records 1,707 hunts, 1,742.84 units, mean hunt 0.45 s, fastest 0.01 s. The remaining events do not include an updated distance or final report.

For 14 complete one-minute bins, mean throughput = 114.86 and sample standard deviation = 3.63 captures/min (CV 3.16%); the last bin is 58.682 s and contains 115 captures. Mean accepted-to-confirmed log interval = 26.45 ms (not end-to-end ROS service RTT). Median target wait from spawn confirmation to capture = 8.17 s; longest captured target wait = 68.71 s. Nearest-first selection may starve distant targets.

The original full log is retained by the author outside this repository. The audit summary includes its SHA-256 digest; the raw file was not published. No shutdown lines were present in that supplied log, so this run does not prove graceful shutdown. No CPU/memory, physical energy, pose error or multi-seed confidence intervals were measured.

## Reproduce the experiments

After building and sourcing the featured workspace, select an explicit profile. Original launch files/configs remain available; benchmark profiles remove ambiguity between normal and stress settings.

```bash
CONFIG="$(ros2 pkg prefix --share turtle_hunter_bringup)/config"
timeout --signal=INT 120s ros2 launch turtle_hunter_bringup turtle_hunter.launch.xml \
  config_file:="$CONFIG/benchmark_baseline_normal.yaml"
```

Replace the filename with benchmark_fast_normal.yaml, benchmark_aggressive_normal.yaml, benchmark_smooth_normal.yaml, benchmark_fast_stress.yaml or benchmark_aggressive_stress.yaml. Restart Turtlesim between trials. For the endurance case:

```bash
set -o pipefail
timeout --signal=INT 900s ros2 launch turtle_hunter_bringup turtle_hunter.launch.xml \
  config_file:="$CONFIG/benchmark_aggressive_stress.yaml" 2>&1 | tee endurance_test.log
python3 scripts/analyze_endurance.py endurance_test.log --csv /tmp/endurance_minutes.csv
```

GNU timeout normally exits 124 when its time limit is reached. Inspect both process exit messages and final statistics, and record actual elapsed time. The analyzer uses the observable log window, not the requested timeout. Repeat each profile across several shared seeds for a stronger comparison.
