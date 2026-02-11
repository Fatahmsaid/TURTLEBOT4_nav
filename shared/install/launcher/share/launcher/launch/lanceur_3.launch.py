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
                        'use_rviz': 'True'
                    }.items()
                )
            ]
        ),


        # le noued joy_stick
        TimerAction(
            period=15.0,
            actions=[
                Node(
                    package='joy',
                    executable='joy_node',
                    name='joy_node',
                    parameters=[{"device": "/dev/input/js1"}],  
                    output='screen'
                )
            ]
        ),


        # le noeud de teloperation
        TimerAction(
            period=20.0,
            actions=[
                Node(
                    package='my_teleop_joy',
                    executable='teleop_bot3_node',
                    name='teleop_bot3_node',
                    output='screen'
                )
            ]
        ),
        
        
        # le noeud de path finding
        TimerAction(
            period=25.0,
            actions=[
                Node(
                    package='path_finding',
                    executable='resol_path_inflated',
                    name='resol_path_inflated',
                    output='screen'
                )
            ]
        ),



        # # le noeud de navigation
        # TimerAction(
        #     period=30.0,
        #     actions=[
        #         Node(
        #             package='navigation',
        #             executable='raliement_points',
        #             name='raliement_points',
        #             output='screen'
        #         )
        #     ]
        # ),
        
        
    ])
    
    
    
    
    
