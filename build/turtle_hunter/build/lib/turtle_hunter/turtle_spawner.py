#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
import random
from turtle_hunter_interfaces.msg import Turtle
from turtle_hunter_interfaces.msg import TurtleArray
from functools import partial
from turtlesim.srv import Kill
from turtle_hunter_interfaces.srv import CatchTurtle
import time
from rclpy.executors import ExternalShutdownException
import math


class TurtleSpawner(Node):
    def __init__(self):
        super().__init__('turtle_spawner')
        self.total_spawned_ = 0
        self.total_captured_ = 0
        self.pending_spawns_ = 0
        self.declare_parameter("random_seed", 42)
        self.random_seed_ = self.get_parameter("random_seed").value
        self.random_generator_ = random.Random(self.random_seed_)
        self.start_time_ = time.monotonic()
        self.services_client_ = self.create_client(Spawn, "/spawn")
        self.declare_parameter("spawn_period", 3.5)
        self.spawn_period_ = self.get_parameter("spawn_period").value
        self.timer_ = self.create_timer(self.spawn_period_, self.spawn_turtle_callback)
        self.declare_parameter("spawn_min", 1.0)
        self.declare_parameter("spawn_max", 10.0)
        self.spawn_min_ = self.get_parameter("spawn_min").value
        self.spawn_max_ = self.get_parameter("spawn_max").value
        self.counter_ = 0
        self.declare_parameter('max_alive_turtles', 10)
        self.max_alive_turtles_ = self.get_parameter("max_alive_turtles").value
        self.declare_parameter("stats_period", 10.0)
        self.stats_period_ = self.get_parameter("stats_period").value
        self.stats_timer_ = self.create_timer(self.stats_period_, self.publish_statistics)
        self.alive_turtles_ = []
        self.alive_turtles_publisher_ = self.create_publisher(TurtleArray, "/alive_turtles", 10)
        self.pending_kills_ = set()
        self.kill_client_ = self.create_client(Kill, "/kill")
        self.catch_turtle_server_ = self.create_service(
            CatchTurtle, "/catch_turtle", self.callback_catch_turtle)

        self.get_logger().info('Turtle Spawner Node has been started...')

    def spawn_turtle_callback(self):

        if (len(self.alive_turtles_) + self.pending_spawns_ >= self.max_alive_turtles_):
            return

        if not self.services_client_.service_is_ready():
            self.get_logger().info("Waiting for the service to become available...")
            return
        self.counter_ += 1

        request = Spawn.Request()
        request.x = self.random_generator_.uniform(
            self.spawn_min_, self.spawn_max_
        )
        request.y = self.random_generator_.uniform(
            self.spawn_min_, self.spawn_max_
        )
        request.theta = self.random_generator_.uniform(
            0.0, 2 * math.pi
        )
        request.name = f"turtle_{self.counter_}"

        self.pending_spawns_ += 1
        try:
            future = self.services_client_.call_async(request)
            future.add_done_callback(partial(self.callback_spawn_response, request=request))
        except Exception as e:
            self.pending_spawns_ -= 1
            self.get_logger().error(str(e))

    def callback_spawn_response(self, future, request):
        try:
            response = future.result()

            turtle = Turtle()
            turtle.name = response.name
            turtle.x = request.x
            turtle.y = request.y
            turtle.theta = request.theta
            self.alive_turtles_.append(turtle)
            self.total_spawned_ += 1
            self.publish_alive_turtles()
            self.get_logger().info(f"Total alive turtles: {len(self.alive_turtles_)}")
            self.get_logger().info(f"Spawned a turtle named: {response.name}")

        except Exception as e:
            self.get_logger().error(f"Service call failed: {e}")
        finally:
            self.pending_spawns_ -= 1

    def publish_alive_turtles(self):
        msg = TurtleArray()
        msg.turtles = self.alive_turtles_
        self.alive_turtles_publisher_.publish(msg)

    def kill_turtle(self, turtle_name):

        if turtle_name in self.pending_kills_:
            return False

        if not self.kill_client_.service_is_ready():
            return False

        self.pending_kills_.add(turtle_name)
        try:
            request = Kill.Request()
            request.name = turtle_name
            future = self.kill_client_.call_async(request)
            future.add_done_callback(
                partial(self.callback_kill_response, turtle_name=turtle_name)
            )
            return True
        except Exception as e:
            self.pending_kills_.discard(turtle_name)
            self.get_logger().error(str(e))
            return False

    def callback_kill_response(self, future, turtle_name):
        try:
            future.result()
            for turtle in self.alive_turtles_:
                if turtle.name == turtle_name:
                    self.alive_turtles_.remove(turtle)
                    self.total_captured_ += 1
                    break
            self.publish_alive_turtles()
            self.get_logger().info(f"Turtle {turtle_name} has been captured ")
        except Exception as e:
            self.get_logger().error(str(e))
        finally:
            self.pending_kills_.discard(turtle_name)

    def callback_catch_turtle(self, request, response):
        response.accepted = False
        for turtle in self.alive_turtles_:
            if turtle.name == request.name:
                response.accepted = self.kill_turtle(request.name)
                break
        return response

    def publish_statistics(self, final_report=False):
        elapsed_time = time.monotonic() - self.start_time_
        captures_per_minute = (self.total_captured_ * 60 / elapsed_time
                               if elapsed_time > 0 else 0.0)
        capture_ratio = (self.total_captured_ / self.total_spawned_ * 100
                         if self.total_spawned_ > 0 else 0.0)
        average_interval = (elapsed_time / self.total_captured_
                            if self.total_captured_ > 0 else 0.0)
        active_turtles = len(self.alive_turtles_)

        report = (
            f"\n--- TURTLE HUNTER STATISTICS ---\n"
            f"Operating time: {elapsed_time:.1f} s\n"
            f"Total spawned: {self.total_spawned_}\n"
            f"Total captured: {self.total_captured_}\n"
            f"Active targets: {active_turtles}\n"
            f"Captures/min: {captures_per_minute:.2f}\n"
            f"Capture ratio: {capture_ratio:.2f}%\n"
            f"Avg. capture interval: {average_interval:.2f} s\n"
            f"--------------------------------"
        )
        if final_report:
            print(report, flush=True)
        else:
            self.get_logger().info(report)


def main(args=None):
    rclpy.init(args=args)
    node = None

    try:
        node = TurtleSpawner()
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
