#include "rclcpp/rclcpp.hpp"
#include "my_robot_interfaces/srv/compute_rectangle_area.hpp"

using namespace std::placeholders;

class ComputeRectangleAreaNode : public rclcpp::Node
{
  public:
  ComputeRectangleAreaNode() : Node("rectangle_area")
  {
    server_ = this->create_service<my_robot_interfaces::srv::ComputeRectangleArea>(
      "rectangle_area",
      std::bind(&ComputeRectangleAreaNode::callbackRectangleArea, this, _1, _2));
    RCLCPP_INFO(this->get_logger(), "Rectangle Area Server Has Been Start..");
  }

  private:
  void callbackRectangleArea(const my_robot_interfaces::srv::ComputeRectangleArea::Request::SharedPtr request,
      const my_robot_interfaces::srv::ComputeRectangleArea::Response::SharedPtr response)
  {
    response->area = request->length * request->width;
    RCLCPP_INFO(this->get_logger(), "%f * %f = %f",
      (float)request->length, (float)request->width, (float)response->area);

  }

  rclcpp::Service<my_robot_interfaces::srv::ComputeRectangleArea>::SharedPtr server_;

};

int main(int argc, char **argv)
{
  rclcpp::init(argc,argv);
  auto node = std::make_shared<ComputeRectangleAreaNode>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}