#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import LedPanelState
from my_robot_interfaces.srv import SetLed


class LedPanelStatePublisherNode(Node):
    def __init__(self):
        super().__init__("led_panel_state")
        self.led_panel_state_ = [False, False, False]
        self.publisher_ = self.create_publisher(LedPanelState, "led_panel_state", 10)
        self.timer_ = self.create_timer(1.0, self.publish_led_state)

        self.server_ = self.create_service(SetLed, "set_led", self.callback_set_led)
        self.get_logger().info("The LED Panel has been started...")

    def publish_led_state(self):
        msg = LedPanelState()
        msg.leds = self.led_panel_state_
        self.publisher_.publish(msg)

    def callback_set_led(self, request, response):
        # This check if led_number greatter or eaqual to 0 then compare it with
        # the led_panel_state array if those number same as the array size which
        # is 3 it will except it and make what you said other than that it will
        # give you invaild
        if 0 <= request.led_number < len(self.led_panel_state_):
            # This take the number of the array in the panel_led_state array you want
            # from the reques.led_number we put then make as the value from the
            # reques.state we choose
            self.led_panel_state_[request.led_number] = request.state
            response.success = True

            self.get_logger().info(f"LED {request.led_number} set to {request.state}")
        else:
            response.success = False
            self.get_logger().warn("Invalid LED number.")
        return response


def main(args=None):
    rclpy.init(args=args)
    node = LedPanelStatePublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
