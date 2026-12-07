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


class TurtleSpawner(Node):
    def __init__(self):
        super().__init__('turtle_spawner')
        self.services_client_ = self.create_client(Spawn, "/spawn")
        self.declare_parameter("spawn_period", 3.5)
        self.spawn_period_ = self.get_parameter("spawn_period").value
        self.timer_ = self.create_timer(self.spawn_period_, self.spawn_turtle_callback)
        self.declare_parameter("spawn_min", 1.0)
        self.declare_parameter("spawn_max", 10.0)
        self.spawn_min_ = self.get_parameter("spawn_min").value
        self.spawn_max_ = self.get_parameter("spawn_max").value
        self.counter_ = 0
        self.alive_turtles_ = []
        self.alive_turtles_publisher_ = self.create_publisher(TurtleArray, "/alive_turtles", 10)
        self.pending_kills_ = set()
        self.kill_client_ = self.create_client(Kill, "/kill")
        self.catch_turtle_server_ = self.create_service(
            CatchTurtle, "/catch_turtle", self.callback_catch_turtle)

        self.get_logger().info('Turtle Spawner Node has been started...')

    def spawn_turtle_callback(self):
        if not self.services_client_.service_is_ready():
            self.get_logger().info("Waiting for the service to become available...")
            return
        self.counter_ += 1

        request = Spawn.Request()
        request.x = random.uniform(self.spawn_min_, self.spawn_max_)
        request.y = random.uniform(self.spawn_min_, self.spawn_max_)
        request.theta = random.uniform(0.0, 2 * 3.14159)
        request.name = f"turtle_{self.counter_}"

        future = self.services_client_.call_async(request)
        future.add_done_callback(partial(self.callback_spawn_response, request=request))

    def callback_spawn_response(self, future, request):
        try:
            response = future.result()

            turtle = Turtle()
            turtle.name = response.name
            turtle.x = request.x
            turtle.y = request.y
            turtle.theta = request.theta
            self.alive_turtles_.append(turtle)
            self.publish_alive_turtles()
            self.get_logger().info(f"Total alive turtles: {len(self.alive_turtles_)}")
            self.get_logger().info(f"Spawned a turtle named: {response.name}")

        except Exception as e:
            self.get_logger().error(f"Service call failed: {e}")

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
            self.get_logger().error(str(e))
            return False
        finally:
            self.pending_kills_.discard(turtle_name)

    def callback_kill_response(self, future, turtle_name):
        try:
            future.result()
            for turtle in self.alive_turtles_:
                if turtle.name == turtle_name:
                    self.alive_turtles_.remove(turtle)
                    break
            self.publish_alive_turtles()
            self.get_logger().info(f"Turtle {turtle_name} has been captured ")
        except Exception as e:
            self.get_logger().error(str(e))

    def callback_catch_turtle(self, request, response):
        response.accepted = False
        for turtle in self.alive_turtles_:
            if turtle.name == request.name:
                response.accepted = self.kill_turtle(request.name)
                break
        return response


def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawner()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
