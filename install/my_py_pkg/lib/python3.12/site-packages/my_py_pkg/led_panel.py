#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import LedStateArray
from my_robot_interfaces.srv import SetLedPanel


class LedPanelNode(Node):  # our node class name
    def __init__(self):
        super().__init__("led_panel")  # our node name
        # we declare the parameter with the name and the default value
        self.declare_parameter("led_states", [0, 0, 0])
        # we made an array with 3 spaces which is 0,1,2 with the name led_states
        self.led_states_ = self.get_parameter("led_states").value
        self.led_states_pub_ = self.create_publisher(
            # Here we add the interface name then the topic name then the Q size or hz
            LedStateArray, "led_panel_state", 10)
        self.led_states_timer_ = self.create_timer(
            5.0, self.publish_led_states)  # this a timer with 5 sec and the fucntion of it that we are going to call it
        self.set_led_service_ = self.create_service(  # here we created the service with the server name and the callback that will execute
            SetLedPanel, "set_led", self.callback_set_led)
        self.get_logger().info("LED panel node has been started..")

    def publish_led_states(self):
        msg = LedStateArray()
        msg.led_states = self.led_states_
        self.led_states_pub_.publish(msg)

    def callback_set_led(self, request: SetLedPanel.Request, response: SetLedPanel.Response):
        led_number = request.led_number  # getting the different element of the request
        state = request.state  # from the interface we made and give it a name here

        # this first "if" is to make sure that the number of led in the panel will
        # be from 0,1,2 and this mean 3 space in the array and if we add a greater
        # number from those it will return false to us
        if led_number >= len(self.led_states_) or led_number < 0:
            response.success = False
            return response

        # This one make sure the input of the array should be only 0 or 1 if it
        # another number it will return false
        if state not in [0, 1]:
            response.success = False
            return response

        # And here we saying the the led_number we give is the state of the led
        self.led_states_[led_number] = state
        self.publish_led_states()
        response.success = True
        return response


def main(args=None):
    rclpy.init(args=args)
    node = LedPanelNode()  # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
