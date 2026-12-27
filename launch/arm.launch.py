import os
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    path = os.path.expanduser('~/ros2_ws/src/arm_draw/urdf/arm.urdf')
    with open(path) as f:
        urdf = f.read()                   # read your arm file
    return LaunchDescription([
        Node(package='robot_state_publisher',   # places the arm parts
             executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
        Node(package='rviz2', executable='rviz2'),
        Node(package='arm_draw', executable='mover'),
    ])