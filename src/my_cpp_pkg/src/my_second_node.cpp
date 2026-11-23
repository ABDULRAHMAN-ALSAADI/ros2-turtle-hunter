#include "rclcpp/rclcpp.hpp"

class Nodee2 : public rclcpp::Node{

  public:
  Nodee2(): Node("Nodee2"), counter_(0)
  {
    RCLCPP_INFO(this->get_logger(), "BOOOOOMER ");
    timer_ = this->create_wall_timer(std::chrono::seconds(1),
                                       std::bind(&Nodee2::timer_callback, this));
  }
  private:
  void timer_callback()
  {
    RCLCPP_INFO(this->get_logger(), "BOOOOOMER %d", counter_);
    counter_++;
  }
  rclcpp::TimerBase::SharedPtr timer_;
  int counter_;

};



int main (int argc, char **argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<Nodee2>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}