// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from turtle_hunter_interfaces:msg/TurtleArray.idl
// generated code does not contain a copyright notice

#include "turtle_hunter_interfaces/msg/detail/turtle_array__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_turtle_hunter_interfaces
const rosidl_type_hash_t *
turtle_hunter_interfaces__msg__TurtleArray__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0x88, 0xc6, 0x1d, 0x12, 0xde, 0x93, 0xee, 0x6c,
      0x9b, 0xa6, 0xa1, 0xe0, 0x6a, 0xd1, 0xcd, 0x65,
      0x0c, 0xd5, 0x10, 0x76, 0x03, 0x13, 0x70, 0xa2,
      0xe6, 0x54, 0xa2, 0x14, 0xa3, 0xa8, 0x8e, 0x63,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types
#include "turtle_hunter_interfaces/msg/detail/turtle__functions.h"

// Hashes for external referenced types
#ifndef NDEBUG
static const rosidl_type_hash_t turtle_hunter_interfaces__msg__Turtle__EXPECTED_HASH = {1, {
    0xd4, 0x93, 0xa8, 0xab, 0xbc, 0xb2, 0xc1, 0x37,
    0xab, 0x0d, 0x14, 0x26, 0xa7, 0xf4, 0xce, 0x9b,
    0x0e, 0x9b, 0x9c, 0xf1, 0x7e, 0x60, 0x97, 0x92,
    0x31, 0x4b, 0x58, 0x55, 0xe0, 0x55, 0x54, 0x24,
  }};
#endif

static char turtle_hunter_interfaces__msg__TurtleArray__TYPE_NAME[] = "turtle_hunter_interfaces/msg/TurtleArray";
static char turtle_hunter_interfaces__msg__Turtle__TYPE_NAME[] = "turtle_hunter_interfaces/msg/Turtle";

// Define type names, field names, and default values
static char turtle_hunter_interfaces__msg__TurtleArray__FIELD_NAME__turtles[] = "turtles";

static rosidl_runtime_c__type_description__Field turtle_hunter_interfaces__msg__TurtleArray__FIELDS[] = {
  {
    {turtle_hunter_interfaces__msg__TurtleArray__FIELD_NAME__turtles, 7, 7},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE_UNBOUNDED_SEQUENCE,
      0,
      0,
      {turtle_hunter_interfaces__msg__Turtle__TYPE_NAME, 35, 35},
    },
    {NULL, 0, 0},
  },
};

static rosidl_runtime_c__type_description__IndividualTypeDescription turtle_hunter_interfaces__msg__TurtleArray__REFERENCED_TYPE_DESCRIPTIONS[] = {
  {
    {turtle_hunter_interfaces__msg__Turtle__TYPE_NAME, 35, 35},
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
turtle_hunter_interfaces__msg__TurtleArray__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {turtle_hunter_interfaces__msg__TurtleArray__TYPE_NAME, 40, 40},
      {turtle_hunter_interfaces__msg__TurtleArray__FIELDS, 1, 1},
    },
    {turtle_hunter_interfaces__msg__TurtleArray__REFERENCED_TYPE_DESCRIPTIONS, 1, 1},
  };
  if (!constructed) {
    assert(0 == memcmp(&turtle_hunter_interfaces__msg__Turtle__EXPECTED_HASH, turtle_hunter_interfaces__msg__Turtle__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[0].fields = turtle_hunter_interfaces__msg__Turtle__get_type_description(NULL)->type_description.fields;
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "Turtle[] turtles";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
turtle_hunter_interfaces__msg__TurtleArray__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {turtle_hunter_interfaces__msg__TurtleArray__TYPE_NAME, 40, 40},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 16, 16},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
turtle_hunter_interfaces__msg__TurtleArray__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[2];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 2, 2};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *turtle_hunter_interfaces__msg__TurtleArray__get_individual_type_description_source(NULL),
    sources[1] = *turtle_hunter_interfaces__msg__Turtle__get_individual_type_description_source(NULL);
    constructed = true;
  }
  return &source_sequence;
}
