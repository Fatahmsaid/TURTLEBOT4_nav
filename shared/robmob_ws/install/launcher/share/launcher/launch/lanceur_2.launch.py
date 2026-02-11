from launch import LaunchDescription
from launch.actions import TimerAction, IncludeLaunchDescription, RegisterEventHandler
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node
from launch.event_handlers import OnProcessExit

from launch.actions import ExecuteProcess

def generate_launch_description():

    exploration_node = Node(
        package='exploration',
        executable='dynamic_exploration_node',
        name='dynamic_exploration_node',
        output='screen'
    )

    exploitation_node = Node(
        package='exploration',
        executable='dynamic_exploitation_node',
        name='dynamic_exploitation_node',
        output='screen'
    )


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

        # le noeud de path finding
        TimerAction(
            period=25.0,
            actions=[
                Node(
                    package='path_finding',
                    executable='resol_path_inflated_partial',
                    name='resol_path_inflated_partial',
                    output='screen'
                )
            ]
        ),


        TimerAction(
            period=35.0,
            actions=[
                Node(
                    package='navigation',
                    executable='raliement_points_autonome',
                    name='raliement_points_autonome',
                    output='screen'
                )
            ]
        ),



        # TimerAction(
        #     period=25.0,
        #     actions=[
        #         ExecuteProcess(
        #             cmd=[
        #             'gnome-terminal', '--',
        #             'bash', '-c',
        #             'bash /home/fatah/turtlebot4_env_docker/bash_scripts/join_docker.bash && source ~/ros2_ws/install/setup.bash && ros2 run my_teleop_joy start_point_return; exec bash'
        #         ],
        #         output='screen'
        #     )
        #     ]
        # ),



        # TimerAction(
        #     period=30.0,
        #     actions=[exploration_node]
        # ),


        # RegisterEventHandler(
        #     OnProcessExit(
        #         target_action=exploration_node,
        #         on_exit=[exploitation_node]
        #     )
        # ),
        

        
        
    ])
    
    
    
    
    
