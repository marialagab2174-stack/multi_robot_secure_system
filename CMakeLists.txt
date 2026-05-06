cmake_minimum_required(VERSION 3.8)
project(multi_robot_secure_system)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config launch scripts dashboard
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
