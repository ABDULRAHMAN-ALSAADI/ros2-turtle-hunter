#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/msg/int64.hpp"
#include "example_interfaces/srv/set_bool.hpp"

using namespace std::placeholders;
using namespace std::chrono_literals;

class number_counter : public rclcpp::Node
{
  public:
    number_counter() : Node("number_counter") , counter_(0)
    {
      subscriber_ =this->create_subscription<example_interfaces::msg::Int64>("number", 10,
        std::bind(&number_counter::callbackNumber, this, _1));

        RCLCPP_INFO(this->get_logger(), "The number counting has been started...");

        /* This is the pub code */
      publisher_ = this->create_publisher<example_interfaces::msg::Int64>("number_count", 10);
      timer_ = this->create_wall_timer(0.5s, std::bind(&number_counter::publishCount, this));
      RCLCPP_INFO(this->get_logger(), "The counter of the number has started here...");

      server_= this->create_service<example_interfaces::srv::SetBool>(
        "reset_counter",
          std::bind(&number_counter::callbackServiceServer, this, _1, _2));

    }

  private:
    void callbackNumber(const example_interfaces::msg::Int64::SharedPtr msg)
    {
      RCLCPP_INFO(this->get_logger(), "Data: %ld", msg->data);
      counter_ +=2;
    }
    void publishCount()
    {
      auto msg = example_interfaces::msg::Int64();
      msg.data = counter_;
      publisher_->publish(msg);
    }
    void callbackServiceServer(const example_interfaces::srv::SetBool::Request::SharedPtr request,
                                const example_interfaces::srv::SetBool::Response::SharedPtr response)
    {
      if (request->data)
      {
        counter_ = 0;
        response->success=true;
        response->message = "Done the counter has been reset...";
      }
      else
      {
        response->success = false;
        response->message = "Counter has not been reset...";
      }
    }
    rclcpp::Subscription<example_interfaces::msg::Int64>::SharedPtr subscriber_;
    rclcpp::Publisher<example_interfaces::msg::Int64>::SharedPtr publisher_;
    rclcpp::Service<example_interfaces::srv::SetBool>::SharedPtr server_;
    rclcpp::TimerBase::SharedPtr timer_;
    int counter_;

};

int main (int argc, char **argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<number_counter>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}