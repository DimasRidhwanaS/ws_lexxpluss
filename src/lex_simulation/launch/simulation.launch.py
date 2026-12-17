"""Top-level simulation launch (Gazebo Fortress + RViz).

Port of lex_simulation/launch/simulation.launch from ROS1.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description() -> LaunchDescription:
    lex_simulation_share = get_package_share_directory('lex_simulation')

    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lex_simulation_share, 'launch', 'gazebo.launch.py')
        )
    )

    rviz_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lex_simulation_share, 'launch', 'rviz.launch.py')
        )
    )

    return LaunchDescription([
        gazebo_launch,
        rviz_launch,
    ])
