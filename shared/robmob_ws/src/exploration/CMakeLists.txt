cmake_minimum_required(VERSION 3.8)
project(exploration)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(tf2_geometry_msgs REQUIRED)


add_executable(exploration_node src/exploration_node.cpp)
<<<<<<< Updated upstream
=======
add_executable(dynamic_exploration_node src/dynamic_exploration_node.cpp)
add_executable(dynamic_exploitation_node src/dynamic_exploitation_node.cpp)
add_executable(scan_detect src/scan_detection.cpp)

>>>>>>> Stashed changes

ament_target_dependencies(exploration_node
  rclcpp
  geometry_msgs
  nav_msgs
  tf2
  tf2_ros
  tf2_geometry_msgs
)

<<<<<<< Updated upstream
install(TARGETS
  exploration_node
=======
ament_target_dependencies(dynamic_exploration_node
  rclcpp
  geometry_msgs
  nav_msgs
  tf2
  tf2_ros
  tf2_geometry_msgs
  sensor_msgs
)

ament_target_dependencies(dynamic_exploitation_node
  rclcpp
  geometry_msgs
  nav_msgs
  tf2
  tf2_ros
  tf2_geometry_msgs
  sensor_msgs
)


ament_target_dependencies(scan_detect
  rclcpp
  sensor_msgs
  std_msgs
)

install(TARGETS
  exploration_node
  dynamic_exploration_node
  dynamic_exploitation_node
  scan_detect
>>>>>>> Stashed changes
  DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
