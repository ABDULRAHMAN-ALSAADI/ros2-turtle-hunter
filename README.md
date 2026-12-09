# ROS 2 Turtle Hunter

**Autonomous target tracking, controller tuning & engineering validation**

![ROS 2 Jazzy](https://img.shields.io/badge/ROS%202-Jazzy-22314e?logo=ros) ![Python](https://img.shields.io/badge/Python-3.12-3776ab?logo=python&logoColor=white) ![Simulation](https://img.shields.io/badge/Simulation-Turtlesim-2bb7b5) ![Experiments](https://img.shields.io/badge/Experiments-7-16804b)

A hands-on robotics software project, developed while learning ROS 2. An autonomous hunter selects nearby stationary targets, approaches them using closed-loop proportional control, and requests their removal through asynchronous services. The project goes beyond a basic Turtlesim exercise by instrumenting, benchmarking and stress-testing the complete system.

| Endurance captures | Sustained throughput | Average hunt | Observed capacity violations |
|:---:|:---:|:---:|:---:|
| **1,723** | **115.04/min** | **0.45 s** | **0** |

*Endurance log: 898.68 seconds of recorded operation; hunting time is from the last periodic report at 890 s. Results are simulation measurements, not physical robot performance.*

![Measured controller throughput](docs/assets/throughput.svg)

## Simulation demonstrations

Watch the original Turtlesim recordings of three controller profiles. Each video opens the original MP4 directly, bypassing GitHub's file-preview size limit. Depending on your browser, it will play or download.

| Baseline · A | Fast · B | Aggressive · C |
|:---:|:---:|:---:|
| [![Watch baseline](https://img.shields.io/badge/▶_Watch-Baseline-527a9a?style=for-the-badge)](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/baseline.mp4) | [![Watch fast](https://img.shields.io/badge/▶_Watch-Fast-167d8d?style=for-the-badge)](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/fast.mp4) | [![Watch aggressive](https://img.shields.io/badge/▶_Watch-Aggressive-16804b?style=for-the-badge)](https://raw.githubusercontent.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/main/docs/media/aggressive.mp4) |
| 40.34 captures/min (normal) | 56.47 normal / 84.71 stress | 57.02 normal / 111.93 stress |

The numbers are from the separate recorded benchmark results, not measurements extracted from these clips. See [video index and controller settings](docs/media/README.md) for details.

## Project highlights

- Three ROS 2 packages: implementation, custom interfaces and system bringup.
- Nearest-target selection with target locking, pose feedback, normalized heading error and velocity limits.
- Non-blocking spawn, capture and pen service calls; pending request bookkeeping and configurable target capacity.
- Seeded target generation, YAML configuration, launch arguments and separate benchmark profiles.
- Performance monitoring: throughput, capture ratio, distance traveled, hunt duration and graceful shutdown reporting.
- Four controller profiles evaluated across normal load, stress and endurance experiments.

## System architecture

```mermaid
flowchart LR
    L["Launch + YAML"] -.-> S["turtle_spawner"]
    L -.-> C["turtle_controller"]
    L -.-> T["turtlesim"]
    S -->|"/alive_turtles · TurtleArray"| C
    C -->|"/turtle1/cmd_vel · Twist"| T
    T -->|"/turtle1/pose · Pose"| C
    C -.->|"/catch_turtle · CatchTurtle"| S
    S -.->|"/spawn · Spawn"| T
    S -.->|"/kill · Kill"| T
    C -.->|"/turtle1/set_pen · SetPen"| T
```

Solid connections are topics; dashed service edges indicate clients calling servers (launch/configuration edges are also dashed). See [architecture and control design](docs/architecture.md) for the target lifecycle and equations.

## Quick start

Prerequisites: Ubuntu 24.04 with ROS 2 Jazzy, a graphical session for Turtlesim, colcon and rosdep. In a new terminal:

```bash
source /opt/ros/jazzy/setup.bash
git clone https://github.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter.git
cd ros2-turtle-hunter
# If rosdep has not been initialized: sudo rosdep init
rosdep update
rosdep install --from-paths src --ignore-src -r -y
colcon build --base-paths src --symlink-install
source install/setup.bash
ros2 launch turtle_hunter_bringup turtle_hunter.launch.xml
```

Turtlesim opens and the hunter starts automatically. Press Ctrl+C to stop the launch. Inspect the graph with `rqt_graph` (install the ROS package if needed), or inspect live ROS interfaces:

```bash
ros2 node list
ros2 topic list
ros2 service list
ros2 param dump /turtle_controller
```

## Controller benchmarks

| Profile | Normal captures/min | Stress captures/min | Normal hunt (s) | Stress hunt (s) |
|---|---:|---:|---:|---:|
| A — Baseline | 40.34 | — | 1.40 | — |
| B — Fast | 56.47 | 84.71 | 0.97 | 0.64 |
| C — Aggressive | 57.02 | 111.93 | 0.95 | 0.46 |
| D — Smooth | 26.75 | — | 2.15 | — |

At normal load, B delivered about **40% higher throughput** than A while C added only one capture over B. At stress load, C delivered **32.14% more captures** than B, with a 28.13% shorter average hunt. These are single-run results using seed 42, not a statistically proven optimum.

![Endurance test results](docs/assets/endurance.svg)

The ~15-minute endurance test recorded 1,743 spawns, 1,723 confirmed captures, 20 remaining targets, no duplicate capture events and no logged errors. All 89 spawner statistics reports reconciled. The uploaded log ends before shutdown, so it does not verify graceful termination for that particular run.

For all metrics, plots, settings, caveats and reproduction commands, read the [benchmark report](benchmarks/README.md).

## Repository layout

```text
ros2-turtle-hunter/
├── src/
│   ├── turtle_hunter/             # Python spawner and controller
│   ├── turtle_hunter_interfaces/  # Turtle, TurtleArray, CatchTurtle
│   └── turtle_hunter_bringup/     # Launch files and YAML profiles
├── learning/                     # Original ROS 2 practice workspace
│   └── src/                      # Python, C++, interfaces, bringup
├── benchmarks/                   # Measurements and endurance audit
├── docs/                         # Architecture, development notes, plots
└── scripts/                      # Reusable log analysis
```

## Learning journey

The [learning workspace](learning/README.md) preserves the exercises that preceded Turtle Hunter: Python and C++ nodes, publishers/subscribers, service clients/servers, custom interfaces, parameters, namespaces, remapping and launch files. The [development notes](docs/development.md) describe how these concepts were integrated and debugged in the final project.

## Limitations and next steps

The current controller assumes stationary targets and the spawner's tracked list is the source of truth. Nearest-target selection may delay distant targets. The benchmarked implementation also contains a fixed negative angular limit of −4.0 rad/s; the positive limit is configurable. This behavior is retained for benchmark fidelity. Future work: symmetric saturation, service timeouts, parameter validation, target aging, repeated trials across seeds, automated ROS integration tests and a more realistic mobile robot simulation.

The Turtle Hunter packages declare Apache-2.0; package-level license files are included. The learning examples retain their original metadata; no blanket license is asserted for those files.
