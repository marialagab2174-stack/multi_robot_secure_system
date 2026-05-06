FROM ros:jazzy-ros-base
RUN apt-get update && apt-get install -y python3-flask ros-jazzy-rosbridge-server
COPY . /ros2_ws/src/multi_robot_secure_system
WORKDIR /ros2_ws
RUN . /opt/ros/jazzy/setup.sh && colcon build
CMD ["bash"]
