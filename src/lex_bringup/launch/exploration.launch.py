"""Sim + nav + exploration, with the warehouse world by default.

Port of lex_bringup/launch/exploration.launch.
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
                'use_exploration': 'true',
                'world_name': os.path.join(
                    lex_simulation_share, 'worlds', 'warehouse.sdf'
                ),
            }.items(),
        ),
    ])
