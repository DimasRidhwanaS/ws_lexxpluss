# ws_lexxpluss (ROS2 Humble + Gazebo Fortress)

ROS2 port of the original `ws_lexxpluss` Noetic workspace. Same robot (a custom
differential-drive base called `lex_robot` with a 2D lidar, an IMU, and a
Livox Mid-360 3D lidar), rebuilt on:

- **ROS2 Humble** (Desktop)
- **Gazebo Fortress** via `ros_gz` + `gz_ros2_control`
- **ros2_control** (`diff_drive_controller` + `joint_state_broadcaster`)
- **Nav2** (`controller_server` / `planner_server` / `bt_navigator` /
  `behavior_server` / `amcl` / `map_server`)
- **slam_toolbox** for mapping
- **robot_localization** EKF for sensor fusion

## Quickstart

```bash
# 1. Install deps (one-time)
chmod +x setup_ros2.sh
./setup_ros2.sh

# 2. Build
cd ~/ros2_home/ws_lexxpluss
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash

# 3. Sim only (Gazebo + RViz)
ros2 launch lex_simulation simulation.launch.py

# 4. Sim + Nav2
ros2 launch lex_bringup gazebo_navigation.launch.py

# 5. Drive (separate terminal)
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

## Packages

| Package          | Purpose                                                                |
|------------------|------------------------------------------------------------------------|
| `lex_simulation` | Gazebo Fortress sim, URDF/xacro, diff-drive controller, RViz config    |
| `lex_navigation` | Nav2 params, slam_toolbox params, EKF config, nav/exploration launchers |
| `lex_bringup`    | Top-level launchers that compose sim + nav                            |

## Launch entry points

| Command                                                                | What it does                                            |
|------------------------------------------------------------------------|---------------------------------------------------------|
| `ros2 launch lex_simulation simulation.launch.py`                     | Gazebo + RViz (no nav)                                  |
| `ros2 launch lex_bringup gazebo_navigation.launch.py`                 | Gazebo + EKF + Nav2                                     |
| `ros2 launch lex_bringup gazebo_navigation.launch.py use_exploration:=true` | Same + nav2_explore frontier exploration                |
| `ros2 launch lex_navigation mapping.launch.py`                         | Just slam_toolbox for generating a map                  |
| `ros2 launch lex_navigation localization.launch.py`                    | Just AMCL + map_server + EKF                            |
| `ros2 launch lex_navigation exploration.launch.py`                    | Just nav2_explore (assumes sim already running)         |

## What's dropped from the ROS1 version (and why)

| ROS1 element                          | v1 ROS2 status          | Why                                          |
|---------------------------------------|-------------------------|----------------------------------------------|
| `universal_robot` (UR3e + MoveIt)    | Dropped                 | UR driver not vendored; v1 is base-only      |
| UR3e arm URDF + ros_control wiring    | Dropped                 | Depends on the UR driver; deferred to v2     |
| `gazebo_models_worlds_collection`     | Dropped                 | Using gz-fuel at launch                      |
| `warehouse.pgm` / `warehouse.yaml`    | Skipped                 | Generate a fresh map with slam_toolbox       |
| Legacy `rosbag1` (`.bag`)             | Skipped                 | Format changed; record a new rosbag2        |
| `explore_lite`                        | Replaced with `nav2_explore` | Native Nav2 in Humble                  |

## Frame / topic conventions

- `map` → `odom` (static or AMCL-published)
- `odom` → `base_footprint` (EKF)
- `base_footprint` → `base_link` (URDF fixed)
- `base_link` → `lidar_link`, `imu_link`, `livox_frame` (URDF fixed)
- `/cmd_vel` (input) — `geometry_msgs/Twist`
- `/odom` (output) — `nav_msgs/Odometry`
- `/scan` (2D lidar) — `sensor_msgs/LaserScan`
- `/livox/lidar` (3D lidar) — `sensor_msgs/PointCloud2`
- `/imu/data` — `sensor_msgs/Imu`

## See also

- `/home/ridhwana/ros_home/ws_lexxpluss` — the original ROS1 source (read-only
  reference; not modified by this port)
