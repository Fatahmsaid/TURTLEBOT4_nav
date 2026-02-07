from launch import LaunchDescription
from launch.actions import TimerAction, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([


        # turtlebot3 gazebo dans world
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                FindPackageShare('turtlebot3_gazebo'),
                '/launch/turtlebot3_world.launch.py'
            ])
        ),


        # cartographer avec rviz
        TimerAction(
            period=10.0,
            actions=[
                IncludeLaunchDescription(
                    PythonLaunchDescriptionSource([
                        FindPackageShare('turtlebot3_cartographer'),
                        '/launch/cartographer.launch.py'
                    ]),
                    launch_arguments={
                        'use_sim_time': 'True',
                        'use_rviz': 'False'
                    }.items()
                )
            ]
        ),


        TimerAction(
            period=15.0,
            actions=[
                Node(
                    package='projet_indu',
                    executable='camera_publisher',
                    name='camera_publisher',
                    output='screen'
                )
            ]
        ),


        TimerAction(
            period=20.0,
            actions=[
                Node(
                    package='projet_indu',
                    executable='image_aruco',
                    name='image_aruco',
                    output='screen'
                )
            ]
        ),


        TimerAction(
            period=25.0,
            actions=[
                Node(
                    package='projet_indu',
                    executable='teleop_aruco',
                    name='teleop_aruco',
                    output='screen'
                )
            ]
        ),

        
        
    ])
    
    
    
    
    
