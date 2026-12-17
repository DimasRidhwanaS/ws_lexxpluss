"""Composable: Gazebo sim + EKF + (mapping | localization | nav) + optional explore.

Port of lex_bringup/launch/gazebo_navigation.launch. Argument `use_exploration`
turns on nav2_explore; argument `use_mapping` chooses slam_toolbox over AMCL.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description() -> LaunchDescription:
    lex_simulation_share = get_package_share_directory('lex_simulation')
    lex_navigation_share = get_package_share_directory('lex_navigation')

    declare_world_name = DeclareLaunchArgument(
        'world_name',
        default_value=os.path.join(lex_simulation_share, 'worlds', 'empty.sdf'),
        description='Gazebo Fortress world file',
    )
    declare_use_exploration = DeclareLaunchArgument('use_exploration', default_value='false')
    declare_use_mapping = DeclareLaunchArgument('use_mapping', default_value='true')
    declare_use_amcl = DeclareLaunchArgument('use_amcl', default_value='false')
    declare_map = DeclareLaunchArgument(
        'map',
        default_value='',
        description='Map yaml for AMCL. Ignored if use_mapping:=true.',
    )

    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lex_simulation_share, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={
            'world_name': LaunchConfiguration('world_name'),
            'use_sim_time': 'true',
        }.items(),
    )

    rviz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lex_simulation_share, 'launch', 'rviz.launch.py')
        ),
        launch_arguments={'use_sim_time': 'true'}.items(),
    )

    full_navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lex_navigation_share, 'launch', 'full_navigation.launch.py')
        ),
        launch_arguments={
            'use_sim_time': 'true',
            'use_mapping': LaunchConfiguration('use_mapping'),
            'use_amcl': LaunchConfiguration('use_amcl'),
            'use_exploration': LaunchConfiguration('use_exploration'),
            'map': LaunchConfiguration('map'),
        }.items(),
    )

    return LaunchDescription([
        declare_world_name,
        declare_use_exploration,
        declare_use_mapping,
        declare_use_amcl,
        declare_map,
        gazebo_launch,
        rviz_launch,
        full_navigation,
    ])
