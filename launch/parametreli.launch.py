from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim',
             executable='turtlesim_node'),
        Node(package='launch_py',
             executable='daire_param',
             name='clean_node',
             output='screen',
             parameters=[{'linear_x': 0.8,
                          'angular_z': 0.9}]),
    ])
