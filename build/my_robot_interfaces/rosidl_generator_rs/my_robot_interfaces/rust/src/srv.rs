#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to my_robot_interfaces__srv__ComputeRectangleArea_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeRectangleArea_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub length: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub width: f64,

}



impl Default for ComputeRectangleArea_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ComputeRectangleArea_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ComputeRectangleArea_Request {
  type RmwMsg = super::srv::rmw::ComputeRectangleArea_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        length: msg.length,
        width: msg.width,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      length: msg.length,
      width: msg.width,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      length: msg.length,
      width: msg.width,
    }
  }
}


// Corresponds to my_robot_interfaces__srv__ComputeRectangleArea_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeRectangleArea_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub area: f64,

}



impl Default for ComputeRectangleArea_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ComputeRectangleArea_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ComputeRectangleArea_Response {
  type RmwMsg = super::srv::rmw::ComputeRectangleArea_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        area: msg.area,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      area: msg.area,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      area: msg.area,
    }
  }
}


// Corresponds to my_robot_interfaces__srv__SetLed_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetLed_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub led_number: u8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub state: bool,

}



impl Default for SetLed_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetLed_Request::default())
  }
}

impl rosidl_runtime_rs::Message for SetLed_Request {
  type RmwMsg = super::srv::rmw::SetLed_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        led_number: msg.led_number,
        state: msg.state,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      led_number: msg.led_number,
      state: msg.state,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      led_number: msg.led_number,
      state: msg.state,
    }
  }
}


// Corresponds to my_robot_interfaces__srv__SetLed_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetLed_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,

}



impl Default for SetLed_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetLed_Response::default())
  }
}

impl rosidl_runtime_rs::Message for SetLed_Response {
  type RmwMsg = super::srv::rmw::SetLed_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
    }
  }
}


// Corresponds to my_robot_interfaces__srv__SetLedPanel_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetLedPanel_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub led_number: i64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub state: i64,

}



impl Default for SetLedPanel_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetLedPanel_Request::default())
  }
}

impl rosidl_runtime_rs::Message for SetLedPanel_Request {
  type RmwMsg = super::srv::rmw::SetLedPanel_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        led_number: msg.led_number,
        state: msg.state,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      led_number: msg.led_number,
      state: msg.state,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      led_number: msg.led_number,
      state: msg.state,
    }
  }
}


// Corresponds to my_robot_interfaces__srv__SetLedPanel_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetLedPanel_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,

}



impl Default for SetLedPanel_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetLedPanel_Response::default())
  }
}

impl rosidl_runtime_rs::Message for SetLedPanel_Response {
  type RmwMsg = super::srv::rmw::SetLedPanel_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
    }
  }
}






#[link(name = "my_robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__ComputeRectangleArea() -> *const std::ffi::c_void;
}

// Corresponds to my_robot_interfaces__srv__ComputeRectangleArea
#[allow(missing_docs, non_camel_case_types)]
pub struct ComputeRectangleArea;

impl rosidl_runtime_rs::Service for ComputeRectangleArea {
    type Request = ComputeRectangleArea_Request;
    type Response = ComputeRectangleArea_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__ComputeRectangleArea() }
    }
}




#[link(name = "my_robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__SetLed() -> *const std::ffi::c_void;
}

// Corresponds to my_robot_interfaces__srv__SetLed
#[allow(missing_docs, non_camel_case_types)]
pub struct SetLed;

impl rosidl_runtime_rs::Service for SetLed {
    type Request = SetLed_Request;
    type Response = SetLed_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__SetLed() }
    }
}




#[link(name = "my_robot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__SetLedPanel() -> *const std::ffi::c_void;
}

// Corresponds to my_robot_interfaces__srv__SetLedPanel
#[allow(missing_docs, non_camel_case_types)]
pub struct SetLedPanel;

impl rosidl_runtime_rs::Service for SetLedPanel {
    type Request = SetLedPanel_Request;
    type Response = SetLedPanel_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__my_robot_interfaces__srv__SetLedPanel() }
    }
}


