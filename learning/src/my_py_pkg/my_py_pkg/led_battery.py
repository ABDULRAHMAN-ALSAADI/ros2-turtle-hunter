
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLedPanel


class BatteryNode(Node):  # Node class name
    def __init__(self):
        super().__init__("battery")  # Node name
        self.battery_state_ = "full"
        self.last_time_battery_state_changed_ = self.get_current_time_seconds()
        self.battery_timer_ = self.create_timer(0.1, self.check_battery_state)
        self.get_logger().info("Battery node has been started..")
        self.set_led_client_ = self.create_client(
            SetLedPanel, "set_led")  # our client we have created with our interface and the name

    def get_current_time_seconds(self):  # A ros2 function that get the current time in seconds
        seconds, nanoseconds = self.get_clock().now().seconds_nanoseconds()
        return seconds + nanoseconds / 1000000000.0

    # a timer function that simulate the battery full and empty over time of uses
    def check_battery_state(self):
        time_now = self.get_current_time_seconds()
        if self.battery_state_ == "full":  # here we said that the battery is full
            if time_now - self.last_time_battery_state_changed_ > 4.0:  # and here after a duration of 4sec it will be empty
                self.battery_state_ = "empty"  # here will trigger the emptynes of the battery
                self.get_logger().info("Battery is empty! Charging...")  # here we will print a log of it
                # when the battery is empty I will notifiy the user by sending led_number
                # 2 and the state 1 which is ture
                self.call_set_led(2, 1)
                # here the timer will rest to start from the now time after the empty of the battery
                self.last_time_battery_state_changed_ = time_now
        elif self.battery_state_ == "empty":  # here after the battery is empty it will start count 6 second to be charging full
            if time_now - self.last_time_battery_state_changed_ > 6.0:
                self.battery_state_ = "full"  # here will trigger the fullnes of the battery
                # it will give us a log that is the battery is full again
                self.get_logger().info("Battery is now full.")
                # when the battery is full will notifiy the user by sending led_number 2
                # and the state 0 which is off
                self.call_set_led(2, 0)
                # rest the timer from the last time to start again from the time the
                # battery become full
                self.last_time_battery_state_changed_ = time_now

    def call_set_led(self, led_number, state):
        while not self.set_led_client_.wait_for_service(1.0):  # a function to wait for the service
            self.get_logger().warn("Waiting for Set Led service..")

        # we created the request here
        request = SetLedPanel.Request()
        request.led_number = led_number
        request.state = state

        # we called async the service and we registred the callback
        future = self.set_led_client_.call_async(request)
        future.add_done_callback(self.callback_call_set_led)

    # this going to be called when the serivce reply to the client
    def callback_call_set_led(self, future):
        response: SetLedPanel.Response = future.result()  # we get the response
        if response.success:  # we print the log here
            self.get_logger().info("LED state was changed..")
        else:
            self.get_logger().info("LED not changed..")


def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
