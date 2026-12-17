#!/bin/bash

# Lex ROS2 Workspace Setup Script
# Install all required ROS2 Humble + Gazebo Fortress + Nav2 packages
#
# Usage:
#     chmod +x setup_ros2.sh
#     ./setup_ros2.sh
#
# Then build the workspace:
#     cd ~/ros2_home/ws_lexxpluss
#     source /opt/ros/humble/setup.bash
#     colcon build
#     source install/setup.bash

set -e

echo "Installing ROS2 Humble + Gazebo Fortress + Nav2 + ros2_control packages..."

# ROS2 Humble base (desktop) and the gz / ros2_control / nav2 stack
sudo apt update
sudo apt install -y \
    ros-humble-desktop \
    ros-humble-ros-gz \
    ros-humble-ros-gz-bridge \
    ros-humble-ros-gz-sim \
    ros-humble-ros-gz-interfaces \
    ros-humble-gz-ros2-control \
    ros-humble-ros2-control \
    ros-humble-ros2-controllers \
    ros-humble-controller-manager \
    ros-humble-ros2controlcli \
    ros-humble-nav2-bringup \
    ros-humble-nav2-amcl \
    ros-humble-slam-toolbox \
    ros-humble-robot-localization \
    ros-humble-robot-state-publisher \
    ros-humble-joint-state-publisher \
    ros-humble-joint-state-publisher-gui \
    ros-humble-xacro \
    ros-humble-rviz2 \
    ros-humble-rviz-common \
    ros-humble-teleop-twist-keyboard \
    ros-humble-twist-mux \
    ros-humble-nav2-explore \
    ros-humble-rmw-cyclonedds-cpp

# System deps (gz Fortress related)
sudo apt install -y \
    ignition-fortress \
    || true

echo ""
echo "Installation complete!"
echo ""
echo "To build the workspace:"
echo "    cd ~/ros2_home/ws_lexxpluss"
echo "    source /opt/ros/humble/setup.bash"
echo "    colcon build"
echo "    source install/setup.bash"
echo ""
echo "To launch sim + nav:"
echo "    ros2 launch lex_bringup gazebo_navigation.launch.py"
echo ""
echo "To drive around (separate terminal):"
echo "    ros2 run teleop_twist_keyboard teleop_twist_keyboard"
