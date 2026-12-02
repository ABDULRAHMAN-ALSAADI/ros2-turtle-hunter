#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from example_interfaces.msg import Int64


class number_publisher(Node):
    def __init__(self):
        super().__init__("number_publisher")
        self.declare_parameter("number", 1)
        self.declare_parameter("timer_period", 1.0)
        self.number_ = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value

        # we add this to listen to parameter changes
        self.add_post_set_parameters_callback(self.parameters_callback)

        self.publisher_ = self.create_publisher(Int64, "number", 10)
        self.timer_ = self.create_timer(self.timer_period_, self.publish_number)
        self.get_logger().info("The number publishing has started! ...")

    def publish_number(self):
        msg = Int64()
        msg.data = self.number_
        self.publisher_.publish(msg)
        # self.get_logger().info(f'Data: {msg.data}')

    # this function is called when a parameter is changed using set parameter service
    def parameters_callback(self, params: list[Parameter]):
        for param in params:
            if param.name == "number":
                self.number_ = param.value


def main(args=None):
    rclpy.init(args=args)
    node = number_publisher()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
