#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class Mynode2(Node):
    def __init__(self):
        super().__init__("Node2")
        self.counter_ = 0

        self.get_logger().info("My Second Node is here ")

        self.create_timer(2.0, self.timers_callback)

    def timers_callback(self):
        self.get_logger().info("My Second Node is here " + str(self.counter_))
        self.counter_ += 1


def main(args=None):
    rclpy.init(args=args)
    node = Mynode2()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
