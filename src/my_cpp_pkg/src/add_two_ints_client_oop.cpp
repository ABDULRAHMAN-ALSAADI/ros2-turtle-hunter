#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

using namespace std::chrono_literals;
using namespace std::placeholders;

class AddTwoIntsClientNode : public rclcpp::Node
{
  public:
    AddTwoIntsClientNode() : Node("add_two_ints_client_oop") /* we going to create a node */
    {
      client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints"); /* when we create the node we are going to create a client */
      /* you can create also all the publisher , subscriber  other services etc here too*/
    }

    void callAddTwoInts(int a, int b) /* we are going to call a function*/
    {
      while(!client_ ->wait_for_service(1s)) /* wait until the service be up*/
      {
        RCLCPP_WARN(this->get_logger(), "Waiting for the server...");
      }

      /* Then here we send the request for the service */
      auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
      request->a = a;
      request->b = b;

      /* here we register a call back */
      client_->async_send_request(
        request, std::bind(&AddTwoIntsClientNode::callbackAddTwoInts, this, _1));
    }

  private:
    /* Then when we spin the node and when the server replies we're going to get the response here */
    void callbackAddTwoInts(rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedFuture future)
    {
      auto response = future.get();
      RCLCPP_INFO(this->get_logger(), "Sum: %d", (int) response->sum);
    }

    rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;

};

int main(int argc, char **argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<AddTwoIntsClientNode>();
  node-> callAddTwoInts(10,5);
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;

}