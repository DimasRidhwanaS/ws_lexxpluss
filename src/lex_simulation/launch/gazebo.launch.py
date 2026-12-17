"""Gazebo Fortress + URDF + ros2_control + controller spawners.

Port of lex_simulation/launch/gazebo.launch from ROS1.
ROS2 changes:
  - gazebo_ros/empty_world.launch  -> ros_gz_sim/gz_sim.launch.py
  - gazebo_ros spawn_model         -> ros_gz_sim create (ExecuteProcess)
  - controller_manager spawner     -> ros2 run controller_manager spawner
  - transmission_hw_interface      -> ros2_control controllers in YAML
  - libgazebo_ros_* plugins        -> Gazebo SDF sensor blocks; topics
                                      forwarded by ros_gz_bridge
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription, LaunchContext
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    IncludeLaunchDescription,
    OpaqueFunction,
    RegisterEventHandler,
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import (
    Command,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
)
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def _spawn_robot(context: LaunchContext):
    """Run ros_gz_sim create to insert the robot once gz is up."""
    world_name = LaunchConfiguration('world_name').perform(context)
    urdf_path = os.path.join(
        get_package_share_directory('lex_simulation'),
        'urdf',
        'lex_base',
        'lex_top.urdf.xacro',
    )
    cmd_xacro = Command(['xacro ', urdf_path]).perform(context)
    spawn = ExecuteProcess(
        cmd=[
            'ros2', 'run', 'ros_gz_sim', 'create',
            '-world', world_name,
            '-string', cmd_xacro,
            '-name', 'lex_robot',
            '-z', '0.1',
        ],
        output='screen',
    )
    return [spawn]


def generate_launch_description() -> LaunchDescription:
    lex_simulation_share = get_package_share_directory('lex_simulation')

    # --- Launch args ----------------------------------------------------------
    declare_world_name = DeclareLaunchArgument(
        'world_name',
        default_value=os.path.join(lex_simulation_share, 'worlds', 'empty.sdf'),
        description='Gazebo Fortress world file (.sdf).',
    )
    declare_paused = DeclareLaunchArgument('paused', default_value='false')
    declare_use_sim_time = DeclareLaunchArgument('use_sim_time', default_value='true')
    declare_gui = DeclareLaunchArgument('gui', default_value='true')
    declare_headless = DeclareLaunchArgument('headless', default_value='false')

    # --- robot_description via xacro ----------------------------------------
    urdf_path = os.path.join(
        lex_simulation_share, 'urdf', 'lex_base', 'lex_top.urdf.xacro'
    )
    robot_description_content = Command([FindExecutable(name='xacro'), ' ', urdf_path])

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description_content,
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
    )

    # --- ros_gz_sim gz_sim (Gazebo Fortress) ---------------------------------
    gz_sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py',
            )
        ),
        launch_arguments={
            'gz_args': [
                LaunchConfiguration('world_name'),
                ' -r -v 1',  # -r: start running; -v 1: verbose
                ' -p ', LaunchConfiguration('paused'),
            ],
        }.items(),
    )

    # --- ros_gz_bridge: clock + scan + imu + odometry topics ----------------
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        output='screen',
        parameters=[{
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'config_file': os.path.join(
                lex_simulation_share, 'config', 'ros_gz_bridge.yaml'
            ),
        }],
    )

    # --- ros2_control_node (loads controller_manager YAML) ------------------
    controller_manager_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[
            os.path.join(lex_simulation_share, 'config', 'diff_drive_controller.yaml'),
            {'use_sim_time': LaunchConfiguration('use_sim_time')},
        ],
        output='screen',
    )

    # --- spawners: joint_state_broadcaster, then diff_drive_controller -------
    spawn_jsb = ExecuteProcess(
        cmd=[
            'ros2', 'run', 'controller_manager', 'spawner',
            'joint_state_broadcaster',
            '--controller-manager', '/controller_manager',
        ],
        output='screen',
    )

    spawn_ddc = ExecuteProcess(
        cmd=[
            'ros2', 'run', 'controller_manager', 'spawner',
            'diff_drive_controller',
            '--controller-manager', '/controller_manager',
        ],
        output='screen',
    )

    # --- deferred robot spawn (waits for gz to be ready) --------------------
    spawn_robot_on_start = OpaqueFunction(function=_spawn_robot)

    # --- ordering: spawn joint_state_broadcaster, then diff_drive -----------
    jsb_then_ddc = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=spawn_jsb,
            on_exit=[spawn_ddc],
        )
    )

    return LaunchDescription([
        declare_world_name,
        declare_paused,
        declare_use_sim_time,
        declare_gui,
        declare_headless,
        gz_sim_launch,
        bridge,
        robot_state_publisher,
        controller_manager_node,
        spawn_robot_on_start,
        spawn_jsb,
        jsb_then_ddc,
    ])
