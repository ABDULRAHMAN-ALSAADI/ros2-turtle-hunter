// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from turtle_hunter_interfaces:srv/CatchTurtle.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "turtle_hunter_interfaces/srv/catch_turtle.hpp"


#ifndef TURTLE_HUNTER_INTERFACES__SRV__DETAIL__CATCH_TURTLE__BUILDER_HPP_
#define TURTLE_HUNTER_INTERFACES__SRV__DETAIL__CATCH_TURTLE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "turtle_hunter_interfaces/srv/detail/catch_turtle__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace turtle_hunter_interfaces
{

namespace srv
{

namespace builder
{

class Init_CatchTurtle_Request_name
{
public:
  Init_CatchTurtle_Request_name()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::turtle_hunter_interfaces::srv::CatchTurtle_Request name(::turtle_hunter_interfaces::srv::CatchTurtle_Request::_name_type arg)
  {
    msg_.name = std::move(arg);
    return std::move(msg_);
  }

private:
  ::turtle_hunter_interfaces::srv::CatchTurtle_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::turtle_hunter_interfaces::srv::CatchTurtle_Request>()
{
  return turtle_hunter_interfaces::srv::builder::Init_CatchTurtle_Request_name();
}

}  // namespace turtle_hunter_interfaces


namespace turtle_hunter_interfaces
{

namespace srv
{

namespace builder
{

class Init_CatchTurtle_Response_accepted
{
public:
  Init_CatchTurtle_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::turtle_hunter_interfaces::srv::CatchTurtle_Response accepted(::turtle_hunter_interfaces::srv::CatchTurtle_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return std::move(msg_);
  }

private:
  ::turtle_hunter_interfaces::srv::CatchTurtle_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::turtle_hunter_interfaces::srv::CatchTurtle_Response>()
{
  return turtle_hunter_interfaces::srv::builder::Init_CatchTurtle_Response_accepted();
}

}  // namespace turtle_hunter_interfaces


namespace turtle_hunter_interfaces
{

namespace srv
{

namespace builder
{

class Init_CatchTurtle_Event_response
{
public:
  explicit Init_CatchTurtle_Event_response(::turtle_hunter_interfaces::srv::CatchTurtle_Event & msg)
  : msg_(msg)
  {}
  ::turtle_hunter_interfaces::srv::CatchTurtle_Event response(::turtle_hunter_interfaces::srv::CatchTurtle_Event::_response_type arg)
  {
    msg_.response = std::move(arg);
    return std::move(msg_);
  }

private:
  ::turtle_hunter_interfaces::srv::CatchTurtle_Event msg_;
};

class Init_CatchTurtle_Event_request
{
public:
  explicit Init_CatchTurtle_Event_request(::turtle_hunter_interfaces::srv::CatchTurtle_Event & msg)
  : msg_(msg)
  {}
  Init_CatchTurtle_Event_response request(::turtle_hunter_interfaces::srv::CatchTurtle_Event::_request_type arg)
  {
    msg_.request = std::move(arg);
    return Init_CatchTurtle_Event_response(msg_);
  }

private:
  ::turtle_hunter_interfaces::srv::CatchTurtle_Event msg_;
};

class Init_CatchTurtle_Event_info
{
public:
  Init_CatchTurtle_Event_info()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_CatchTurtle_Event_request info(::turtle_hunter_interfaces::srv::CatchTurtle_Event::_info_type arg)
  {
    msg_.info = std::move(arg);
    return Init_CatchTurtle_Event_request(msg_);
  }

private:
  ::turtle_hunter_interfaces::srv::CatchTurtle_Event msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::turtle_hunter_interfaces::srv::CatchTurtle_Event>()
{
  return turtle_hunter_interfaces::srv::builder::Init_CatchTurtle_Event_info();
}

}  // namespace turtle_hunter_interfaces

#endif  // TURTLE_HUNTER_INTERFACES__SRV__DETAIL__CATCH_TURTLE__BUILDER_HPP_
