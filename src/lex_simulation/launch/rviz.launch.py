"""RViz only -- robot_state_publisher + rviz2.

Port of lex_simulation/launch/rviz.launch from ROS1.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, FindExecutable, LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    lex_simulation_share = get_package_share_directory('lex_simulation')

    declare_use_sim_time = DeclareLaunchArgument('use_sim_time', default_value='true')
    declare_rvizconfig = DeclareLaunchArgument(
        'rvizconfig',
        default_value=os.path.join(lex_simulation_share, 'rviz', 'lex_robot.rviz'),
        description='RViz config file',
    )
    declare_model = DeclareLaunchArgument(
        'model',
        default_value=os.path.join(
            lex_simulation_share, 'urdf', 'lex_base', 'lex_top.urdf.xacro'
        ),
        description='URDF/xacro describing the robot',
    )

    robot_description_content = Command(
        [FindExecutable(name='xacro'), ' ', LaunchConfiguration('model')]
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description_content,
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }],
        output='screen',
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', LaunchConfiguration('rvizconfig')],
        parameters=[{'use_sim_time': LaunchConfiguration('use_sim_time')}],
    )

    return LaunchDescription([
        declare_use_sim_time,
        declare_rvizconfig,
        declare_model,
        robot_state_publisher,
        rviz,
    ])
