"""Composable full-navigation launcher (port of lex_navigation/launch/full_navigation.launch).

Selects which of mapping, AMCL, navigation, and exploration to launch via
`use_mapping` / `use_amcl` / `use_exploration` arguments.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description() -> LaunchDescription:
    lex_navigation_share = get_package_share_directory('lex_navigation')

    declare_use_mapping = DeclareLaunchArgument('use_mapping', default_value='false')
    declare_use_amcl = DeclareLaunchArgument('use_amcl', default_value='false')
    declare_use_exploration = DeclareLaunchArgument('use_exploration', default_value='false')
    declare_map = DeclareLaunchArgument('map', default_value='')

    mapping_group = GroupAction(
        condition=IfCondition(LaunchConfiguration('use_mapping')),
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(lex_navigation_share, 'launch', 'mapping.launch.py')
                ),
                launch_arguments={'use_sim_time': 'true'}.items(),
            ),
        ],
    )

    amcl_group = GroupAction(
        condition=IfCondition(LaunchConfiguration('use_amcl')),
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(lex_navigation_share, 'launch', 'localization.launch.py')
                ),
                launch_arguments={
                    'use_sim_time': 'true',
                    'map': LaunchConfiguration('map'),
                }.items(),
            ),
        ],
    )

    nav_group = GroupAction(
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(lex_navigation_share, 'launch', 'navigation.launch.py')
                ),
                launch_arguments={
                    'use_sim_time': 'true',
                    'map': LaunchConfiguration('map'),
                }.items(),
            ),
        ],
    )

    explore_group = GroupAction(
        condition=IfCondition(LaunchConfiguration('use_exploration')),
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(lex_navigation_share, 'launch', 'exploration.launch.py')
                ),
                launch_arguments={'use_sim_time': 'true'}.items(),
            ),
        ],
    )

    return LaunchDescription([
        declare_use_mapping,
        declare_use_amcl,
        declare_use_exploration,
        declare_map,
        mapping_group,
        amcl_group,
        nav_group,
        explore_group,
    ])
