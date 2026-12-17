"""nav2_explore frontier exploration (port of lex_navigation/launch/exploration.launch)."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    lex_navigation_share = get_package_share_directory('lex_navigation')

    declare_use_sim_time = DeclareLaunchArgument('use_sim_time', default_value='true')
    declare_params_file = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(lex_navigation_share, 'config', 'nav2_params.yaml'),
        description='Nav2 params file (used for explore params under explore: key)',
    )

    explore = Node(
        package='nav2_explore',
        executable='explore',
        name='explore',
        output='screen',
        parameters=[LaunchConfiguration('params_file'), {
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
    )

    return LaunchDescription([
        declare_use_sim_time,
        declare_params_file,
        explore,
    ])
