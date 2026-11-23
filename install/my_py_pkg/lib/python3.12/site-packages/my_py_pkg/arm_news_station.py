import rclpy
from rclpy.node import Node
from example_interfaces.msg import String


class ArmNewsStation(Node):
    def __init__(self):
        super().__init__("Arm_News_Station")
        self.arm_name_ = " R2D2 "
        self.publisher_ = self.create_publisher(String, "arm_news", 10)
        self.timers_ = self.create_timer(1.0, self.publish_news)
        self.get_logger().info("Arm News Station Has Been Started. ")

    def publish_news(self):
        msg = String()
        msg.data = "Hi, this is" + self.arm_name_ + "from the arm news station."
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ArmNewsStation()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
