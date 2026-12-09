# Architecture and control design

| Package | Responsibility |
|---|---|
| [turtle_hunter](../src/turtle_hunter) | rclpy spawner and controller; feedback, target lifecycle, performance reports |
| [turtle_hunter_interfaces](../src/turtle_hunter_interfaces) | ROS IDL messages and capture service |
| [turtle_hunter_bringup](../src/turtle_hunter_bringup) | ament_cmake installation of launch/configuration |

## Communication contract

| Interface | Type | Direction |
|---|---|---|
| /alive_turtles | TurtleArray | Spawner → controller |
| /turtle1/pose | turtlesim/Pose | Simulator → controller |
| /turtle1/cmd_vel | geometry_msgs/Twist | Controller → simulator |
| /catch_turtle | CatchTurtle | Controller → spawner |
| /spawn | turtlesim/Spawn | Spawner → simulator |
| /kill | turtlesim/Kill | Spawner → simulator |
| /turtle1/set_pen | turtlesim/SetPen | Controller → simulator |

Turtle.msg stores name and x, y, theta; TurtleArray.msg carries a list of targets. CatchTurtle.srv requests a name and returns whether the spawner accepted the request. Acceptance is not removal confirmation.

```mermaid
sequenceDiagram
    participant S as Spawner
    participant T as Turtlesim
    participant C as Controller
    S->>T: Async Spawn
    T-->>S: Spawn response
    S->>C: Publish alive targets
    C->>C: Select nearest, lock target
    loop Feedback control
        T->>C: Pose
        C->>T: Twist
    end
    C->>S: CatchTurtle
    S->>T: Async Kill
    S-->>C: Accepted
    T-->>S: Kill response
    S->>C: Updated alive targets
    C->>C: Record completed hunt
```

## Control equations

For current pose (x,y,theta) and stationary target (xt,yt):

- d = hypot(xt − x, yt − y)
- heading = atan2(yt − y, xt − x)
- e = atan2(sin(heading − theta), cos(heading − theta))
- For d > capture_distance: angular velocity = max(−4.0, min(max_angular_speed, angular_gain × e)) in the benchmarked code.
- Linear velocity = min(max_linear_speed, linear_gain × d) when the absolute heading error is below angle_tolerance; otherwise zero.
- At or within capture_distance: stop and request capture.

The closest target is selected by a linear scan (O(n)) and locked until removal; this avoids switching targets each loop. The current negative limit is asymmetric; a future corrected implementation would use −max_angular_speed and should be re-benchmarked, rather than silently relabeling these results.

## Asynchronous lifecycle and timing

The spawner reserves a slot before sending a request. It releases it on send failure or in the response callback's finally block. The active limit uses confirmed active targets plus pending spawns. A pending-kill set avoids duplicate in-flight requests. The controller stops while a capture is pending and retries an accepted request after the configured delay if the target remains.

Monotonic time measures operating and hunt duration. Path distance is accumulated from successive pose samples, not start-to-end displacement. The completed-hunt metric measures target selection to disappearance after a pending capture, assuming only the spawner removes targets. The mean interval between captures includes idle time; it is not the same metric.

## Reliability boundaries

The default single-threaded executor avoids concurrent updates within callbacks. Lost service responses can still leave pending operations unresolved; request deadlines and recovery are future work. There is no physical dynamics, obstacle avoidance, perception sensor model or real actuator validation.
