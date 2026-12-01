// generated from rosidl_typesupport_cpp/resource/idl__type_support.cpp.em
// with input from my_robot_interfaces:srv/SetLedPanel.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "my_robot_interfaces/srv/detail/set_led_panel__functions.h"
#include "my_robot_interfaces/srv/detail/set_led_panel__struct.hpp"
#include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
#include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace my_robot_interfaces
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _SetLedPanel_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _SetLedPanel_Request_type_support_ids_t;

static const _SetLedPanel_Request_type_support_ids_t _SetLedPanel_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _SetLedPanel_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _SetLedPanel_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _SetLedPanel_Request_type_support_symbol_names_t _SetLedPanel_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, my_robot_interfaces, srv, SetLedPanel_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, my_robot_interfaces, srv, SetLedPanel_Request)),
  }
};

typedef struct _SetLedPanel_Request_type_support_data_t
{
  void * data[2];
} _SetLedPanel_Request_type_support_data_t;

static _SetLedPanel_Request_type_support_data_t _SetLedPanel_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _SetLedPanel_Request_message_typesupport_map = {
  2,
  "my_robot_interfaces",
  &_SetLedPanel_Request_message_typesupport_ids.typesupport_identifier[0],
  &_SetLedPanel_Request_message_typesupport_symbol_names.symbol_name[0],
  &_SetLedPanel_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t SetLedPanel_Request_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_SetLedPanel_Request_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &my_robot_interfaces__srv__SetLedPanel_Request__get_type_hash,
  &my_robot_interfaces__srv__SetLedPanel_Request__get_type_description,
  &my_robot_interfaces__srv__SetLedPanel_Request__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace my_robot_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Request>()
{
  return &::my_robot_interfaces::srv::rosidl_typesupport_cpp::SetLedPanel_Request_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, my_robot_interfaces, srv, SetLedPanel_Request)() {
  return get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Request>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "my_robot_interfaces/srv/detail/set_led_panel__functions.h"
// already included above
// #include "my_robot_interfaces/srv/detail/set_led_panel__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace my_robot_interfaces
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _SetLedPanel_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _SetLedPanel_Response_type_support_ids_t;

static const _SetLedPanel_Response_type_support_ids_t _SetLedPanel_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _SetLedPanel_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _SetLedPanel_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _SetLedPanel_Response_type_support_symbol_names_t _SetLedPanel_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, my_robot_interfaces, srv, SetLedPanel_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, my_robot_interfaces, srv, SetLedPanel_Response)),
  }
};

typedef struct _SetLedPanel_Response_type_support_data_t
{
  void * data[2];
} _SetLedPanel_Response_type_support_data_t;

static _SetLedPanel_Response_type_support_data_t _SetLedPanel_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _SetLedPanel_Response_message_typesupport_map = {
  2,
  "my_robot_interfaces",
  &_SetLedPanel_Response_message_typesupport_ids.typesupport_identifier[0],
  &_SetLedPanel_Response_message_typesupport_symbol_names.symbol_name[0],
  &_SetLedPanel_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t SetLedPanel_Response_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_SetLedPanel_Response_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &my_robot_interfaces__srv__SetLedPanel_Response__get_type_hash,
  &my_robot_interfaces__srv__SetLedPanel_Response__get_type_description,
  &my_robot_interfaces__srv__SetLedPanel_Response__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace my_robot_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Response>()
{
  return &::my_robot_interfaces::srv::rosidl_typesupport_cpp::SetLedPanel_Response_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, my_robot_interfaces, srv, SetLedPanel_Response)() {
  return get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Response>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "my_robot_interfaces/srv/detail/set_led_panel__functions.h"
// already included above
// #include "my_robot_interfaces/srv/detail/set_led_panel__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace my_robot_interfaces
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _SetLedPanel_Event_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _SetLedPanel_Event_type_support_ids_t;

static const _SetLedPanel_Event_type_support_ids_t _SetLedPanel_Event_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _SetLedPanel_Event_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _SetLedPanel_Event_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _SetLedPanel_Event_type_support_symbol_names_t _SetLedPanel_Event_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, my_robot_interfaces, srv, SetLedPanel_Event)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, my_robot_interfaces, srv, SetLedPanel_Event)),
  }
};

typedef struct _SetLedPanel_Event_type_support_data_t
{
  void * data[2];
} _SetLedPanel_Event_type_support_data_t;

static _SetLedPanel_Event_type_support_data_t _SetLedPanel_Event_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _SetLedPanel_Event_message_typesupport_map = {
  2,
  "my_robot_interfaces",
  &_SetLedPanel_Event_message_typesupport_ids.typesupport_identifier[0],
  &_SetLedPanel_Event_message_typesupport_symbol_names.symbol_name[0],
  &_SetLedPanel_Event_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t SetLedPanel_Event_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_SetLedPanel_Event_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
  &my_robot_interfaces__srv__SetLedPanel_Event__get_type_hash,
  &my_robot_interfaces__srv__SetLedPanel_Event__get_type_description,
  &my_robot_interfaces__srv__SetLedPanel_Event__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace my_robot_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Event>()
{
  return &::my_robot_interfaces::srv::rosidl_typesupport_cpp::SetLedPanel_Event_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, my_robot_interfaces, srv, SetLedPanel_Event)() {
  return get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Event>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "my_robot_interfaces/srv/detail/set_led_panel__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/service_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace my_robot_interfaces
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _SetLedPanel_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _SetLedPanel_type_support_ids_t;

static const _SetLedPanel_type_support_ids_t _SetLedPanel_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _SetLedPanel_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _SetLedPanel_type_support_symbol_names_t;
#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _SetLedPanel_type_support_symbol_names_t _SetLedPanel_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, my_robot_interfaces, srv, SetLedPanel)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, my_robot_interfaces, srv, SetLedPanel)),
  }
};

typedef struct _SetLedPanel_type_support_data_t
{
  void * data[2];
} _SetLedPanel_type_support_data_t;

static _SetLedPanel_type_support_data_t _SetLedPanel_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _SetLedPanel_service_typesupport_map = {
  2,
  "my_robot_interfaces",
  &_SetLedPanel_service_typesupport_ids.typesupport_identifier[0],
  &_SetLedPanel_service_typesupport_symbol_names.symbol_name[0],
  &_SetLedPanel_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t SetLedPanel_service_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_SetLedPanel_service_typesupport_map),
  ::rosidl_typesupport_cpp::get_service_typesupport_handle_function,
  ::rosidl_typesupport_cpp::get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Request>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Response>(),
  ::rosidl_typesupport_cpp::get_message_type_support_handle<my_robot_interfaces::srv::SetLedPanel_Event>(),
  &::rosidl_typesupport_cpp::service_create_event_message<my_robot_interfaces::srv::SetLedPanel>,
  &::rosidl_typesupport_cpp::service_destroy_event_message<my_robot_interfaces::srv::SetLedPanel>,
  &my_robot_interfaces__srv__SetLedPanel__get_type_hash,
  &my_robot_interfaces__srv__SetLedPanel__get_type_description,
  &my_robot_interfaces__srv__SetLedPanel__get_type_description_sources,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace my_robot_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<my_robot_interfaces::srv::SetLedPanel>()
{
  return &::my_robot_interfaces::srv::rosidl_typesupport_cpp::SetLedPanel_service_type_support_handle;
}

}  // namespace rosidl_typesupport_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_cpp, my_robot_interfaces, srv, SetLedPanel)() {
  return ::rosidl_typesupport_cpp::get_service_type_support_handle<my_robot_interfaces::srv::SetLedPanel>();
}

#ifdef __cplusplus
}
#endif
