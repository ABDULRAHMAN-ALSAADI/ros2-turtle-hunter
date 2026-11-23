#include "rclcpp/rclcpp.hpp"  /* This header file includes the necessary components for creating a ROS 2 node using the rclcpp library. */

class MyNode : public rclcpp::Node
{
public:
  MyNode(): Node("cpp_test"), counter_(0)/* Constructor for the MyNode class, which initializes the node with the name "cpp_test". */
  {
    RCLCPP_INFO(this->get_logger(), "Hello ROS2"); /* Logs an informational message using the node's logger. The message "Hello ROS2" will be printed to the console or log file, depending on the logging configuration. */
    timer_ = this->create_wall_timer(std::chrono::seconds(1),
                                       std::bind(&MyNode::timer_callback, this)); /* Creates a wall timer that triggers the timer_callback function every second. The std::bind function is used to bind the member function timer_callback to the current instance of MyNode (this). */
  }
private:
  void timer_callback() /* A private member function that serves as a callback for the timer. This function will be called at regular intervals defined by the timer. */
  {
    RCLCPP_INFO(this->get_logger(), "Hello %d", counter_); /* Logs an informational message indicating that the timer callback has been triggered. */
    counter_++; /* Increments the counter variable each time the timer callback is called. This allows for tracking how many times the callback has been executed. */
  }

  rclcpp::TimerBase::SharedPtr timer_; /* A private member variable that holds a shared pointer to a TimerBase object. This can be used to create timers that trigger callbacks at specified intervals, allowing the node to perform periodic tasks. */
  int counter_;
};

int main(int argc, char **argv) /* The main function serves as the entry point for the program. It takes command-line arguments (argc and argv) which can be used to configure the node or pass parameters. */
{
  rclcpp::init(argc, argv); /* Initializes the ROS 2 client library, allowing the program to communicate with the ROS 2 system. */
  auto node = std::make_shared<MyNode>(); /* Creates a shared pointer to an instance of the MyNode class, which represents the ROS 2 node. This allows for automatic memory management and ensures that the node is properly cleaned up when it is no longer needed. */
  rclcpp::spin(node); /* Enters a loop that keeps the node alive, allowing it to process incoming messages and events. The node will continue to run until it is shut down. */
  rclcpp:: shutdown();
  return 0;
}