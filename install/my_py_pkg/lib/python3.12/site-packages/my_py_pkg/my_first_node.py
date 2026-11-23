#!/usr/bin/env python3
import rclpy  # This is going to import the rclpy library for you
from rclpy.node import Node  # This is going to import the Node class from the rclpy library for you


class MyNode(Node):  # This is going to create a class called MyNode that inherits from the Node class

    def __init__(self):
        super().__init__("py_test")  # This is going to create a node called py_test
        self.counter_ = 0  # This is going to create a counter variable for you
        # This is going to print "Hello ROS2" in the terminal when you run the node
        self.get_logger().info("Hello ROS2")
        # This is going to create a timer that calls the timer_callback function every 1 second)
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):  # This is going to create a timer callback function for you
        # This is going to print "Hello ROS2" in the terminal every time the timer
        # callback is called
        self.get_logger().info("Hello ROS2 GUY " + str(self.counter_))
        self.counter_ += 1  # This is going to increment the counter variable by


def main(args=None):  # This is going to create a main function for you
    rclpy.init(args=args)  # This is going to initialize the ROS2 communication for you
    node = MyNode()  # This is going to create an instance of the MyNode class for you
    rclpy.spin(node)  # is goint to keep the node alive until you stop it with ctrl+c
    rclpy.shutdown()  # close the node and clean up resources when you press ctrl+c


if __name__ == "__main__":  # This going to call the program main function for you from the terminal
    main()
