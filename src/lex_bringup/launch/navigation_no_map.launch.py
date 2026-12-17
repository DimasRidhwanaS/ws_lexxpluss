"""Sim + nav without a static map. Uses slam_toolbox in online async mode.

Port of lex_bringup/launch/navigation_no_map.launch.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description() -> LaunchDescription:
    lex_simulation_share = get_package_share_directory('lex_simulation')
    lex_bringup_share = get_package_share_directory('lex_bringup')

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(lex_bringup_share, 'launch', 'gazebo_navigation.launch.py')
            ),
            launch_arguments={
                'use_exploration': 'false',
                'use_mapping': 'true',
                'use_amcl': 'false',
                'map': '',
                'world_name': os.path.join(
                    lex_simulation_share, 'worlds', 'warehouse.sdf'
                ),
            }.items(),
        ),
    ])
