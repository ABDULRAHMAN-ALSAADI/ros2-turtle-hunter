#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"
using namespace std::chrono_literals;

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv); /* we initialize ros2 communication here*/
  auto node = std::make_shared<rclcpp::Node>("add_two_ints_client"); /* we started a node here*/

  auto client = node->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints"); /* we created a client here*/
  while (!client -> wait_for_service(1s)) /* we are waiting for service to be up here */
  {
    RCLCPP_WARN(node->get_logger(), "Waiting for the server...");
  }
  auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>(); /* after the service is up we can create a request */
  request -> a = 6;
  request -> b = 2;

  auto future = client->async_send_request(request); /* we send the request asynchronously */
  rclcpp:spin_until_future_complete(node, future); /* we going to make the node spin until that future is complete*/

  auto response = future.get(); /* then we get the request from the future */
  RCLCPP_INFO(node->get_logger(), "%d + %d = %d", /* here we printing it */
            (int)request->a, (int)request->b, (int)response->sum);

  rclcpp::shutdown();
  return 0;
}