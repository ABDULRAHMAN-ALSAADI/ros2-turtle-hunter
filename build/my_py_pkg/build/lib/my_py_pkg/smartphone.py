#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String


class Smartphone(Node):
    def __init__(self):
        super().__init__("smartphone")
        self.subscriper_ = self.create_subscription(
            String, "robot_news", self.callback_robot_news, 10)
        self.subscriper_ = self.create_subscription(
            String, "arm_news", self.callback_arm_news, 10)
        self.get_logger().info("Smartphone has been started")

    def callback_robot_news(self, msg: String):
        self.get_logger().info(msg.data)

    def callback_arm_news(self, msg: String):
        self.get_logger().info(msg.data)


def main(args=None):
    rclpy.init(args=args)
    smartphone = Smartphone()
    rclpy.spin(smartphone)
    smartphone.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
