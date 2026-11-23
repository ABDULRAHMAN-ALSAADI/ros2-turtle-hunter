#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64


class number_publisher(Node):
    def __init__(self):
        super().__init__("number_publisher")
        self.nummber_ = 1
        self.publisher_ = self.create_publisher(Int64, "number", 10)
        self.timer_ = self.create_timer(0.5, self.publish_number)
        self.get_logger().info("The number publishing has started! ...")

    def publish_number(self):
        msg = Int64()
        msg.data = self.nummber_
        self.publisher_.publish(msg)
        # self.get_logger().info(f'Data: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = number_publisher()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
