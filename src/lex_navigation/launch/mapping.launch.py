"""slam_toolbox online_async mapping (port of lex_navigation/launch/mapping.launch)."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    lex_navigation_share = get_package_share_directory('lex_navigation')
    lex_simulation_share = get_package_share_directory('lex_simulation')

    declare_use_sim_time = DeclareLaunchArgument('use_sim_time', default_value='true')
    declare_ekf_params = DeclareLaunchArgument(
        'ekf_params_file',
        default_value=os.path.join(lex_simulation_share, 'config', 'ekf_localization.yaml'),
        description='robot_localization EKF params file',
    )
    declare_slam_params = DeclareLaunchArgument(
        'slam_params_file',
        default_value=os.path.join(lex_navigation_share, 'config', 'slam_toolbox_params.yaml'),
        description='slam_toolbox params file',
    )

    ekf_localization = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_se_odom',
        output='screen',
        parameters=[LaunchConfiguration('ekf_params_file'), {
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
    )

    slam_toolbox = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[LaunchConfiguration('slam_params_file'), {
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
    )

    return LaunchDescription([
        declare_use_sim_time,
        declare_ekf_params,
        declare_slam_params,
        ekf_localization,
        slam_toolbox,
    ])
