"""AMCL + map_server + EKF localization (port of lex_navigation/launch/localization.launch)."""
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
    declare_map_yaml = DeclareLaunchArgument(
        'map',
        default_value='',
        description='Full path to the map yaml file',
    )
    declare_ekf_params = DeclareLaunchArgument(
        'ekf_params_file',
        default_value=os.path.join(lex_simulation_share, 'config', 'ekf_localization.yaml'),
        description='robot_localization EKF params file',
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

    map_server = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'yaml_filename': LaunchConfiguration('map'),
        }],
    )

    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[os.path.join(lex_navigation_share, 'config', 'nav2_params.yaml'), {
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
    )

    return LaunchDescription([
        declare_use_sim_time,
        declare_map_yaml,
        declare_ekf_params,
        ekf_localization,
        map_server,
        amcl,
    ])
