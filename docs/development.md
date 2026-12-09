# Development journey

This repository preserves the progression from ROS 2 fundamentals to a complete instrumented simulation. The benchmarked source is traceable to [the pre-organization commit](https://github.com/ABDULRAHMAN-ALSAADI/ros2-turtle-hunter/commit/7d03d0e67cbae2185723ba3d0577a561b4c867dc).

| Stage | Practical outcome |
|---|---|
| 1–3 | ament_python package, spawner, custom IDL messages |
| 4–5 | Target-list publication, pose feedback and controller node |
| 6–8 | Proportional motion control, nearest-target selection, capture service |
| 9 | Continuous hunting, locked target and pending capture state |
| 10–12 | Startup parameters, centralized YAML, one-command XML launch |
| 13.1–13.2 | Bounded target capacity, configurable pen service |
| 13.3 | Spawner throughput and controller path/hunt statistics |
| 13.4 | Pending request cleanup and graceful shutdown |
| 13.5 | Fixed-seed experiments, stress testing and endurance analysis |

## Debugging lessons

- An async response callback must receive the request arguments it needs (e.g. via partial). A service acceptance response must be boolean, not None.
- A locked target can be None before the first selection: guard before accessing its name.
- Select the nearest target only after checking all candidates; returning inside the loop selects prematurely.
- Pending requests must be released when the future finishes, not in the sending function's finally block. Otherwise the capacity counter can become negative or allow excess requests.
- A ROS parameter is an object: use .value when passing its integer seed to random.Random. Declare doubles with floating-point defaults.
- A Timer is not a time value. Subtract a saved monotonic clock reading, not the timer object.
- Handle KeyboardInterrupt and ExternalShutdownException; use try_shutdown and flushed final statistics. The repository cleanup also directs launch output to screen and ensures the controller flushes its shutdown report.

## What comes next

A realistic ROS 2 mobile robot project can extend these concepts to URDF, TF2, RViz, Gazebo and navigation. The current system remains a simulation learning project; results should not be presented as physical robot or navigation-stack validation.
