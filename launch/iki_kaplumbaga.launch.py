import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory('launch_py')
    params_file = os.path.join(pkg_share, 'config', 'params.yaml')

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.5',
        description='kt1 namespace icindeki daire_param dugumu icin hiz'
    )

    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.5',
        description='kt2 namespace icindeki daire_param dugumu icin hiz'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    turtle1_sim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim1',
        output='screen'
    )

    daire1_node = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        parameters=[
            params_file,
            {'hiz': hiz1}
        ],
        output='screen'
    )

    turtle2_sim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim2',
        output='screen'
    )

    daire2_node = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        parameters=[
            params_file,
            {'hiz': hiz2}
        ],
        remappings=[
            ('turtle1/cmd_vel', '/kt2/turtle1/cmd_vel'),
        ],
        output='screen'
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        turtle1_sim,
        daire1_node,
        turtle2_sim,
        daire2_node,
    ])
