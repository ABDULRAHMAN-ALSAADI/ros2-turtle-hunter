#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed


class BatteryNode(Node):
    def __init__(self):
        super().__init__("battery")

        self.battery_state_ = True
        self.counter_ = 0
        self.client_ = self.create_client(SetLed, "set_led")
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("waiting for LED panel server...")

        self.timer_ = self.create_timer(1.0, self.callback_battery_state)
        self.get_logger().info("Battery is full.")

    def callback_battery_state(self):
        self.counter_ += 1
        if self.battery_state_ and self.counter_ >= 4:
            self.battery_state_ = False
            self.counter_ = 0

            self.get_logger().info("Battery is empty.")
            self.call_set_led(0, True)

        elif not self.battery_state_ and self.counter_ >= 6:
            self.battery_state_ = True
            self.counter_ = 0
            self.get_logger().info("Battery is full. ")
            self.call_set_led(0, False)

    def call_set_led(self, led_number, state):
        request = SetLed.Request()
        request.led_number = led_number
        request.state = state

        future = self.client_.call_async(request)
        future.add_done_callback(self.callback_set_led_response)

    def callback_set_led_response(self, future):
        try:
            response = future.result()
            if response.success:
                self.get_logger().info("LED state updated successfully.")
            else:
                self.get_logger().warn("Failed to update LED state.")
        except Exception as e:
            self.get_logger().error(f"Service call failed: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
