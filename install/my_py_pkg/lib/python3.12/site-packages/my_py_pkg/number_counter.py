#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool


class number_counter(Node):
    def __init__(self):
        super().__init__("number_counter")
        self.subscriper_ = self.create_subscription(
            Int64, "number", self.callback_number, 10)

        self.publisher_ = self.create_publisher(
            Int64, "number_count", 10)
        self.timer_ = self.create_timer(0.5, self.publish_news)
        self.counter_ = 0

        self.server_ = self.create_service(SetBool, "reset_counter", self.callback_service_server)

        self.get_logger().info("The number counting has been started.")

    def callback_number(self, msg: Int64):
        self.get_logger().info(f'Data: {msg.data}')

    def publish_news(self):
        msg = Int64()
        msg.data = self.counter_
        self.counter_ += 2
        self.publisher_.publish(msg)

    def callback_service_server(self, request: SetBool.Request, response: SetBool.Response):
        if request.data:  # if we request to make the self.counter_ = 0 then we make it 0
            self.counter_ = 0
            response.success = True
            response.message = "Done the counter has been reset.."
        else:
            response.success = False
            response.message = "Counter has not been reset.."
        return response


def main(args=None):
    rclpy.init(args=args)
    node = number_counter()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
