from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([

        Node(
            package='joy',
            executable='joy_node',
            name='joy_node',
            parameters=[{"device": "/dev/input/js1"}],  
            output='screen'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim'
        ),

      
        Node(
            package='my_teleop_joy',
            executable='my_teleop_joy_node',
            name='teleop_joy',
            output='screen'
        )
    ])
