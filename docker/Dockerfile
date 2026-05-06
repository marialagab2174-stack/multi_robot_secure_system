FROM ros:jazzy-ros-base
ENV ROS_SECURITY_ENABLE=true
ENV ROS_SECURITY_STRATEGY=Mandatory

RUN apt-get update && apt-get install -y     python3-flask     ros-jazzy-sros2     ros-jazzy-rosbridge-server     && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws
COPY . src/multi_robot_secure_system
RUN . /opt/ros/jazzy/setup.sh && colcon build
