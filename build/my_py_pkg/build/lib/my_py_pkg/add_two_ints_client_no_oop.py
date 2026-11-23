#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


def main(args=None):
    rclpy.init(args=args)  # initialize ros2 communication
    node = Node("add_two_ints_client_no_oop")  # creating a node

    client = node.create_client(AddTwoInts, "add_two_ints")  # creating a client
    while not client.wait_for_service(1.0):  # wait for the service to be up
        node.get_logger().warn("Waiting for Add Two Ints server...")

    request = AddTwoInts.Request()  # create a request
    request.a = 3
    request.b = 8

    future = client.call_async(request)  # send that request
    # make the node spin until the future is complete which means that we got
    # the response from the server
    rclpy.spin_until_future_complete(node, future)

    response = future.result()  # we get the response using the future object
    node.get_logger().info(str(request.a) + " + " +
                           # here we print the response and we can do other stuff with the response
                           str(request.b) + " = " + str(response.sum))

    rclpy.shutdown()


if __name__ == "__main__":
    main()
