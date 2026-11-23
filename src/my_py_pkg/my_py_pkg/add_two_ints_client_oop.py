#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
from functools import partial


class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__("add_two_ints_client_oop")
        self.client_ = self.create_client(AddTwoInts, "add_two_ints")

    def call_add_two_ints(self, a, b):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("Waiting for Add Two Ints server..")

        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        future = self.client_.call_async(request)
        # we added the partial function here from the functool libary to add extra
        # argument of request or it will lead to error
        future.add_done_callback(partial(self.callback_call_add_two_ints, request=request))

    def callback_call_add_two_ints(self, future, request):
        response = future.result()
        self.get_logger().info(str(request.a) + " + " +
                               # here we print the response and we can do other stuff with the
                               # response
                               str(request.b) + " = " + str(response.sum))


def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsClient()
    node.call_add_two_ints(2, 7)  # This calling the function and you can call it multi times
    node.call_add_two_ints(10, 33)
    node.call_add_two_ints(1, 22)
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
