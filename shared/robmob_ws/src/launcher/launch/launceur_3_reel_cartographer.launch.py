from launch import LaunchDescription
from launch.actions import TimerAction, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([

        # ==============================
        # 🌍 SIMULATION TURTLEBOT4
        # ==============================
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                FindPackageShare('turtlebot4_ignition_bringup'),
                '/launch/turtlebot4_ignition.launch.py'
            ]),
            launch_arguments={
                'nav2': 'false',
                'slam': 'false',
                'rviz': 'false',
                'world': 'depot'   # tu peux changer le monde
            }.items()
        ),

        # ==============================
        # 🗺️ SLAM (équivalent Cartographer)
        # ==============================
        TimerAction(
            period=10.0,
            actions=[
                IncludeLaunchDescription(
                    PythonLaunchDescriptionSource([
                        FindPackageShare('turtlebot4_navigation'),
                        '/launch/slam.launch.py'
                    ]),
                    launch_arguments={
                        'use_sim_time': 'true'
                    }.items()
                )
            ]
        ),

        # ==============================
        # 🎮 JOYSTICK
        # ==============================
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

        # ==============================
        # 🕹️ TELEOP (adapte ton node)
        # ==============================
        TimerAction(
            period=20.0,
            actions=[
                Node(
                    package='my_teleop_joy',
                    executable='teleop_bot4_node',  # change juste le nom si besoin
                    name='teleop_bot4_node',
                    output='screen'
                )
            ]
        ),

        # ==============================
        # 🧭 PATH FINDING (inchangé)
        # ==============================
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


    ])
