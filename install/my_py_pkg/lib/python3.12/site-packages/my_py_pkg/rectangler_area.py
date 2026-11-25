#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import ComputeRectangleArea


class ComputeRectangleAreaNode(Node):
    def __init__(self):
        super().__init__("rectangle_area_server")

        self.server_ = self.create_service(
            ComputeRectangleArea,
            "rectangle_area",
            self.callbackRectangleAreaCalc)
        self.get_logger().info("Rectangle Area Server has been start.. ")

    def callbackRectangleAreaCalc(
            self, request: ComputeRectangleArea.Request, response: ComputeRectangleArea.Response):
        response.area = request.length * request.width
        self.get_logger().info(str(request.length) + " * " +
                               str(request.width) + " = " + str(response.area))
        return response


def main(args=None):
    rclpy.init(args=args)
    node = ComputeRectangleArea()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
