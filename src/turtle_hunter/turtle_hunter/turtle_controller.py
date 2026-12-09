#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
from turtle_hunter_interfaces.msg import TurtleArray
import math
from turtle_hunter_interfaces.srv import CatchTurtle
from functools import partial
import time
from turtlesim.srv import SetPen
from rclpy.executors import ExternalShutdownException


class TurtleControllerNode(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.pose_ = None
        self.target_ = None
        self.capture_pending_ = None
        self.capture_retry_at_ = None

        self.declare_parameter("control_period", 0.05)  # Control loop period
        self.declare_parameter("linear_gain", 1.5)  # Linear proportional gain
        self.declare_parameter("angular_gain", 6.0)  # Angular proportional gain
        self.declare_parameter("max_linear_speed", 2.0)  # Maximum forward speed
        self.declare_parameter("max_angular_speed", 4.0)  # Maximum rotation speed
        self.declare_parameter("capture_distance", 0.4)  # Distance required to capture
        # Permitted heading error for forward movement
        self.declare_parameter("angle_tolerance", 0.3)
        # Time before retrying an accepted capture
        self.declare_parameter("capture_retry_period", 2.0)
        self.declare_parameter("pen_r", 255)
        self.declare_parameter("pen_g", 255)
        self.declare_parameter("pen_b", 255)
        self.declare_parameter("pen_width", 3)
        self.declare_parameter("draw_trail", True)

        self.control_period_ = self.get_parameter("control_period").value
        self.linear_gain_ = self.get_parameter("linear_gain").value
        self.angular_gain_ = self.get_parameter("angular_gain").value
        self.max_linear_speed_ = self.get_parameter("max_linear_speed").value
        self.max_angular_speed_ = self.get_parameter("max_angular_speed").value
        self.capture_distance_ = self.get_parameter("capture_distance").value
        self.angle_tolerance_ = self.get_parameter("angle_tolerance").value
        self.capture_retry_period_ = self.get_parameter("capture_retry_period").value
        self.pen_r_ = self.get_parameter("pen_r").value
        self.pen_g_ = self.get_parameter("pen_g").value
        self.pen_b_ = self.get_parameter("pen_b").value
        self.pen_width_ = self.get_parameter("pen_width").value
        self.draw_trail_ = self.get_parameter("draw_trail").value

        self.declare_parameter("stats_period", 10.0)
        self.stats_period_ = self.get_parameter("stats_period").value
        self.stats_timer_ = self.create_timer(self.stats_period_, self.publish_statistics)

        self.total_distance_ = 0.0

        self.hunt_start_time_ = None
        self.total_hunting_time_ = 0.0
        self.completed_hunts_ = 0
        self.fastest_hunt_ = float("inf")

        self.pose_subscriber_ = self.create_subscription(
            Pose, "/turtle1/pose", self.callback_pose, 10)

        self.alive_turtles_ = []
        self.alive_turtles_subscriber_ = self.create_subscription(
            TurtleArray, "/alive_turtles", self.callback_alive_turtles, 10)

        self.cmd_vel_publisher_ = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10)

        self.catch_client_ = self.create_client(CatchTurtle, "/catch_turtle")

        self.pen_client_ = self.create_client(SetPen, "/turtle1/set_pen")
        self.pen_timer_ = self.create_timer(0.5, self.configure_pen)

        self.control_loop_timer_ = self.create_timer(self.control_period_, self.control_loop)

        self.get_logger().info('Turtle Controller has been started...')

    def callback_pose(self, msg):

        if self.pose_ is not None:
            dx = msg.x - self.pose_.x
            dy = msg.y - self.pose_.y
            distance = math.hypot(dx, dy)
            self.total_distance_ += distance

        self.pose_ = msg

    def callback_alive_turtles(self, msg):
        self.alive_turtles_ = msg.turtles

        if self.target_ is not None:
            if not any(turtle.name == self.target_.name
                       for turtle in self.alive_turtles_):
                if self.capture_pending_ == self.target_.name:
                    self.record_completed_hunt()
                self.hunt_start_time_ = None
                self.target_ = None

        self.get_logger().info(f"Received {len(self.alive_turtles_)} alive turtles.")

    def control_loop(self):

        if self.capture_pending_ is not None:
            self.cmd_vel_publisher_.publish(Twist())
            if self.capture_retry_at_ is None:
                return
            still_alive = any(
                turtle.name == self.capture_pending_
                for turtle in self.alive_turtles_
            )
            if not still_alive:
                self.capture_pending_ = None
            elif time.monotonic() >= self.capture_retry_at_:
                self.capture_pending_ = None
                self.capture_retry_at_ = None
            return

        if self.pose_ is None or not self.alive_turtles_:
            # Stop the turtle if no pose or no alive turtles
            self.cmd_vel_publisher_.publish(Twist())
            return

        if self.target_ is None:
            self.target_ = self.get_closest_turtle()
            if self.target_ is not None:
                self.hunt_start_time_ = time.monotonic()
        target = self.target_

        if target is None:
            self.cmd_vel_publisher_.publish(Twist())
            return

        # Implement control logic here
        dx = target.x - self.pose_.x
        dy = target.y - self.pose_.y
        distance = math.sqrt(dx**2 + dy**2)  # you can write it math.hypot(dx,dy)
        target_angle = math.atan2(dy, dx)
        angle_error = target_angle - self.pose_.theta  # angle orientation erro
        angle_error = math.atan2(  # This the angle normalization
            math.sin(angle_error),
            math.cos(angle_error)
        )
        msg = Twist()
        if distance > self.capture_distance_:
            msg.angular.z = max(-4.0, min(self.max_angular_speed_,
                                self.angular_gain_ * angle_error))
            if abs(angle_error) < self.angle_tolerance_:
                msg.linear.x = min(self.max_linear_speed_, self.linear_gain_ * distance)

            else:
                msg.linear.x = 0.0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0

            self.catch_turtle(target.name)

        self.cmd_vel_publisher_.publish(msg)

    def get_closest_turtle(self):
        if self.pose_ is None or not self.alive_turtles_:
            return None
        closest_turtle = None
        min_distance = float("inf")

        for turtle in self.alive_turtles_:
            dx = turtle.x - self.pose_.x
            dy = turtle.y - self.pose_.y
            distance = math.hypot(dx, dy)
            if distance < min_distance:
                min_distance = distance
                closest_turtle = turtle
        return closest_turtle

    def catch_turtle(self, turtle_name):
        if self.capture_pending_ is not None:
            return
        if not self.catch_client_.service_is_ready():
            return

        request = CatchTurtle.Request()
        request.name = turtle_name
        self.capture_pending_ = turtle_name
        self.capture_retry_at_ = None

        future = self.catch_client_.call_async(request)
        future.add_done_callback(
            partial(self.callback_catch_response,
                    turtle_name=turtle_name)
        )

    def callback_catch_response(self, future, turtle_name):
        try:
            response = future.result()
            if response.accepted:
                self.get_logger().info(
                    f"Capture request accepted for {turtle_name}"
                )
                self.capture_retry_at_ = time.monotonic() + self.capture_retry_period_
            else:
                self.capture_pending_ = None
        except Exception as e:
            self.get_logger().error(str(e))
            self.capture_pending_ = None

    def configure_pen(self):
        if not self.pen_client_.service_is_ready():
            return

        request = SetPen.Request()
        request.r = self.pen_r_
        request.g = self.pen_g_
        request.b = self.pen_b_
        request.width = self.pen_width_
        request.off = 0 if self.draw_trail_ else 1
        future = self.pen_client_.call_async(request)
        future.add_done_callback(self.callback_pen_response)
        self.pen_timer_.cancel()

    def callback_pen_response(self, future):
        try:
            future.result()
            self.get_logger().info("Drawing trail configured successfully...")
        except Exception as e:
            self.get_logger().error(str(e))
            self.pen_timer_.reset()

    def record_completed_hunt(self):
        if self.hunt_start_time_ is None:
            return
        hunting_time = time.monotonic() - self.hunt_start_time_
        self.total_hunting_time_ += hunting_time
        self.completed_hunts_ += 1
        self.fastest_hunt_ = min(self.fastest_hunt_, hunting_time)
        self.hunt_start_time_ = None

    def publish_statistics(self, final_report=False):
        average_hunting_time = (
            self.total_hunting_time_ / self.completed_hunts_
            if self.completed_hunts_ > 0 else 0.0)
        fastest_hunt = (
            self.fastest_hunt_
            if self.completed_hunts_ > 0 else 0.0
        )
        report = (
            f"\n--- TURTLE HUNTER STATISTICS ---\n"
            f"Completed hunts: {self.completed_hunts_}\n"
            f"Total distance: {self.total_distance_:.2f} units\n"
            f"Average hunting time: {average_hunting_time:.2f} s\n"
            f"Fastest hunt: {fastest_hunt:.2f} s\n"
            f"-----------------------------"
        )
        if final_report:
            print(report, flush=True)
        else:
            self.get_logger().info(report)


def main(args=None):
    rclpy.init(args=args)
    node = None

    try:
        node = TurtleControllerNode()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.publish_statistics(final_report=True)
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
