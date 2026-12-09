# ROS 2 learning workspace

These are the original practice packages developed before Turtle Hunter. They are kept separately so building the featured project does not build every exercise.

| Package | Exercises |
|---|---|
| [my_py_pkg](src/my_py_pkg) | rclpy nodes, robot news station, smartphone subscriber, number publisher/counter, service examples, hardware status, LED panel and battery |
| [my_cpp_pkg](src/my_cpp_pkg) | rclcpp nodes, publishers/subscribers, number counter, AddTwoInts clients/server, custom status and rectangle area |
| [my_robot_interfaces](src/my_robot_interfaces) | HardwareStatus, LedPanelState, LedStateArray, ComputeRectangleArea, SetLed and SetLedPanel |
| [my_robot_bringup](src/my_robot_bringup) | XML launch, YAML parameters, namespaces and topic remapping |

## Build separately

From the repository root, open a fresh terminal:

```bash
cd learning
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --base-paths src --symlink-install
source install/setup.bash
ros2 launch my_robot_bringup number_app.launch.xml
```

The number app launches a Python publisher and C++ counter. Other exercises can be inspected via their package entry points and CMake targets. These files are preserved as learning examples, not claimed to be production-ready or newly runtime-tested. COLCON_IGNORE at this directory's root keeps the learning packages out of the parent workspace's default recursive discovery; explicitly using src above selects them when working here.
