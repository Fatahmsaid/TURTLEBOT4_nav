clear
ros2 topic echo /odom --once
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 topic echo /map
ros2 topic echo /map --once
info.origin.position --once
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 topic echo /odom
ros2 topic echo /odom --field pose.pose.position --once
ros2 topic echo /clicked_point 
ros2 topic echo /clicked_point --field point
ros2 run turtlebot3_teleop teleop_keyboard
ros2 run my_teleop_joy resol_path 
clear
ros2 run my_teleop_joy resol_path 
ros2 run turtlebot3_teleop teleop_keyboard
ros2 topic echo
ros2 topic echo /map
ros2 topic echo /map --once
clear
ros2 topic echo /map --once
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 topic list
ros2 service list
rviz2
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 run my_teleop_joy teleop_bot3_node 
ros2 run my_teleop_joy resol_path 
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros2 run my_teleop_joy resol_path 
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 run my_teleop_joy resol_path 
terminator
cd robmob_ws/
colcon build
source install/setup.bash
terminator
cd src/
ls
ros2 pkg create slam_setup_tutorial
cd slam_setup_tutorial
mkdir launch
mkdir params
cd
cd robmob_ws/
colcon build
source install/setup.bash
ls
cd src/
cd slam_setup_tutorial/
cd params/
touch slam_toolbox_params.yaml
cd..
cd ..
cd launch
touch start_slam_toolbox.launch.py
cd
cd robmob_ws/
colcon build --symlink-install
source install/setup.bash
colcon build --symlink-install
source install/setup.bash
terminator
colcon build
source /install.setup
source /install/setup.bash
source install/setup.bash
clear
terminator
colcon build
terminator
source installl/setup.bash
source install/setup.bash
terminator
source installl/setup.bash
colcon build
source installl/setup.bash
source install/setup.bash
terminator
colcon build
source install/setup.bash
terminator
colcon build
source install/setup.bash
terminator
colcon build
source install/setup.bash
terminator
join_docker.bash
cd
ls
colcon build
clear
cd robmob_ws/
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
source install/setup.bash 
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
colcon build
source install/setup.bash 
colcon build
source install/setup.bash 
terminator
colcon build
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
exit
ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 1.5
      y: -0.5
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.5
      y: 0.5
      z: 0.0
    orientation:
      w: 1.0
"
clear
ros2 lifecycle list
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.5
      y: 0.5
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.5
      y: 0.5
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 1.0
      y: 0.5
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.0
      y: 0.5
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.0
      y: 0.3
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 0.0
      y: 0.0
      z: 0.0
    orientation:
      w: 1.0
"
ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
pose:
  header:
    frame_id: map
  pose:
    position:
      x: 2.0
      y: 0.0
      z: 0.0
    orientation:
      w: 1.0
"
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
terminator
exit
ls
cd robmob_ws/
ls
cd src/
ls
ros2 pkg create path_finding --build-type ament_python --dependencies rclpy
exit
clear
cd robmob_ws/
colcon build
exit
cd robmob_ws/
colcon build
git status
cd
exit
cd robmob_ws/
colcon build
cd
exit
ros2 run my_teleop_joy resol_path
ros2 run path_finding resol_path
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
cd robmob_ws/
ros2 launch launcher lanceur_2.launch.py 
source install/setup.bash
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash
terminator
exit
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
ros2 run tf2_tools view_frames.py
ros2 run tf2_tools view_frames
cd robmob_ws/
colcon build
source install/setup.bash
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
colcon build
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
terminator
exit
ros2 topic list | grep inflated_obstacles
ros2 topic echo /inflated_obstacles
rviz2
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True
ls
ros2 run nav2_map_server map_saver_cli   -f ~/map   --ros-args -p topic:=/map
ls
ros2 run nav2_map_server map_saver_cli   -f ~/map_inflated   --ros-args -p topic:=/inflated_obstacles
ros2 launch launcher lanceur_3.launch.py 
ros2 topic echo /map
ros2 topic echo /map --once
clear
ros2 launch launcher lanceur_3.launch.py 
ros2 topic echo /map
clear
ros2 run path_finding test_counter 
ros2 launch launcher lanceur_3.launch.py 
cd robmob_ws/
ls
colcon build
source ./install/setup.bash 
terminator
colcon build
terminator
source install/setup.bash 
terminator 
colcon build
source install/setup.bash 
terminator 
colcon build
source install/setup.bash 
terminator 
clear
colcon build
source install/setup.bash 
terminator 
exit
cd robmob_ws/
source install/setup.
source install/setup.bash 
clear
ros2 launch launcher lanceur_3.launch.py 
terminator
exit
ros2 run navigation raliement_points
ros2 launch launcher lanceur_3.launch.py 
ros2 run navigation raliement_points 
cd robmob_ws/
cd src/
ls
ros2 pkg create navigation   --build-type ament_cmake   --dependencies rclcpp geometry_msgs nav_msgs tf2 tf2_ros tf2_geometry_msgs
cd ..
colcon build --packages-select raliement_points
source install/setup.bash 
clear
terminator
colcon build --packages-select navigation
source install/setup.bash 
terminator
exit
ros_turtle
ros_daemon_restart
ros2 topic list
clear
ros2 launch launcher lanceur_3_reel
cd install/launcher/share/launcher
ls
clear
cd
cd robmob_ws/
ros2 launch launcher lanceur_3_reel
ros2 pkg prefix launcher
cd install/launcher
ls
cd share/
ls
cd launcher/
ls
exit
ssh ubuntu@IP_TURTLEBOT
ssh ubuntu@192.168.42.10
ros_turtle
clear
ros_deamon_restart
ros_daemon_restart
clear
ros2 topic list
clear
ros2 launch launcher lanceur_3_reel.launch.py
ros2 topic list | grep map
ros_turtle
ros2 topic list
ssh ubuntu@192.168.42.10
cd robmob_ws/
colcon build
source install/setup.bash 
terminator 
colcon build
source install/setup.bash 
terminator 
clear
ros launch launcher lanceur_3
source /opt/ros/humble/setup.bash 
ros launch launcher lanceur_3
ros2 launch launcher lanceur_3
ros2 launch launcher lanceur_3.launch.py
clear
terminator
colcon build
source /opt/ros/humble/setup.bash 
terminator
exit
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 run path_finding resol_path_inflated
ros_turtle
ros_daemon_restart
ros2 topic list | grep goal 
ros2 topic echo /move_base_simple/goal
ros2 launch turtlebot4_navigation slam.launch.py
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros2 launch launcher lanceur_3_reel.launch.py
ros_turtle
ros_daemon_restart
ros2 launch launcher lanceur_3_reel.launch.py
clear
ros2 topic list
ssh ubuntu@192.168.42.10
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2 launch launcher lanceur_3_reel_cartographer.launch.py
ros2 launch launcher lanceur_3_reel_cartographer.py
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
zviz2
rviz2
clear
ros_turtle
ros_daemon_restart
ros2 topic list
ros2 topic echo /move_base_simple/goal
ros2 topic e info move_base_simple/goal
ros2 topic e info /move_base_simple/goal
ros2 topic info /move_base_simple/goal
ros2 topic echo /move_base_simple/goal
ros2 topic list | grep goal
ros2 topic info /move_base_simple/goal
ros2 topic echo /move_base_simple/goal
ros2 topic list | grep goal
ros2 topic echo /move_base_simple/goal
clear
ros2 run navigation raliement_points 
ros_turtle
ros_daemon_restart
clear
ros2 launch launcher lanceur_3_reel_cartographer.launch.py
ros2 launch launcher launceur_3_reel_cartographer.launch.py
clear
ros2 launch launcher launceur_3_reel.launch.py
ros2 launch launcher lanceur_3_reel.launch.py
ssh ubuntu@192.168.42.10
ros2 launch launcher lanceur_3_reel.launch.py
ssh ubuntu@192.168.42.10
ros_turtle
ros_daemon_restart
clear
ros2 topic list
ros_turtle
ros_daemon_restart
clear
ros2 run navigation raliement_points 
ros_turtle
ros_daemon_restart
clear
ros2 launch launcher lanceur_3_reel.launch.py
clear
ros2 topic list
ros2 topic echo /battery_state
ros2 launch launcher lanceur_3_reel.launch.py
cd robmob_ws/
colcon build
terminator 
colcon build
source install/setup.bash 
clear
terminator
source install/setup.bash 
colcon build
source install/setup.bash 
terminator 
colcon build
source install/setup.bash 
terminator 
exit
ssh ubuntu@192.168.42.20
terminator 
exit
ros_turtle
ros_daemon_restart
ros2 topic info //a_star_path
ros2 topic info /a_star_path
ros2 topic echo /a_star_path
ros_turtle
ros_daemon_restart
ros2 topic list
ros2 run navigation raliement_points 
ros_turtle
ros_daemon_restart
ros2 launch launcher lanceur_3_reel.launch.py
ssh ubuntu@192.168.42.20
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ssh ubuntu@192.168.42.20
ros_turtle
ros_daemon_restart
ros2 topic list
terminator 
cd robmob_ws/
colcon build
source install/setup.bash 
terminator 
who
last
w
exit
ros_turtle
ros_daemon_restart
ros2 topic list
clear
ros2 node list
ps aux | grep /jot_node
kill 529
ps aux | grep /joy_node
kill 428
kill 531
ros2 topic list
ros2 topic list | move_base
ros2 topic list |grep  move_base
ps aux | grep /joy_node
kill 617
ros_turtle
ros_daemon_restart
ros2 launch launcher lanceur_3_reel.launch.py
ros_turtle
ros_daemon_restart
ros2 run navigation raliement_points 
ssh ubuntu@192.168.42.10
cd robmob_ws/
colcon build
source install/setup.
source install/setup.bash 
terminator 
exit
cd robmob_ws/
colcon build
source install/setup.bash 
exit
ros2 launch launcher lanceur_3.launch.py
ros2 topic echo /move_base_simple/goal
ros2 topic list | grep goal
ros2 topic echo /move_base_simple/goal
source /opt/ros/humble/setup.bash 
ros2 topic echo /move_base_simple/goal
ros2 install/setup.bash 
source  install/setup.bash 
ros2 topic echo /move_base_simple/goal
ros2 run navigation raliement_points 
ros2 topic list
ros2 topic proto /move_base_simple/goal
ros2 interface  proto /move_base_simple/goal
ros2 topic pub /move_base_simple/goal geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'map'},
  pose: {
    position: {x: 0.0, y: 0.0, z: 0.0},
    orientation: {x: 0.0, y: 0.0, z: 0.0, w: 1.0}
  }
}"
ros2 launch launcher lanceur_3.launch.py
ros2 topic list | grep goal
ros2 topic echo /move_base_simple/goal
cd robmob_ws/
colcon build
source install/setup.bash 
terminator
colcon build
source install/setup.bash 
terminator
colcon buildA
source install/setup.bash 
terminator
exit
ros2 topic list
ros2 topic echo /odom
ros2 topic info /odom
ros2 topic echo /odom
ros2 launch launcher lanceur_3.launch.py
ros2 topic echo /move_base_simple/goal
source /opt/ros/humble/setup.bash
unset PYTHONPATH
ros2 topic echo /move_base_simple/goal
ros2 topic info /move_base_simple/goal
ros2 run navigation raliement_points
terminator
clear
exit
ros2 topic echo /encodeur
ros2 topic list | grep goal
ros2 topic echo /move_base_simple/goal
rviz2
ros2 topic pub --once /move_base_simple/goal geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'map'},
  pose: {position: {x: 1.0, y: 0.0, z: 0.0}, orientation: {w: 1.0}}
}" --once
ros2 topic pub /move_base_simple/goal geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'map'},
  pose: {
    position: {x: 0.5, y: 0.5, z: 0.0},
    orientation: {x: 0.0, y: 0.0, z: 0.0, w: 0.0}
  }
}"
ros2 topic pub /move_base_simple/goal geometry_msgs/msg/PoseStamped "{
  header: {frame_id: 'map'},
  pose: {
    position: {x: 1.0, y: 1.2, z: 0.0},
    orientation: {x: 0.0, y: 0.0, z: 0.0, w: 0.0}
  }
}" --once
ros2 launch launcher lanceur_3.launch.py
ros2 run navigation raliement_points
cd robmob_ws/
source install/setup.bash 
terminator
exit
cd robmob_ws/
ros2 pkg create exploration --build-type ament_cmake --dependencies rclcpp nav_msgs geometry_msgs
exit
source install/setup.bash 
ros2 run my_teleop_joy start_point_return_node 
source install/setup.bash 
ros2 run navigation raliement_points 
ros2 topic list
ros2 topic echo /move_base_simple/goal
ros2 topic echo /movecmd_vel
ros2 topic echo /cmd_vel
ros2 topic echo /move_base_simple/goal
ros2 node list
ros2 node kill /teleop_bot3_node
ps aux | grep teleop
ps aux | grep teleop_bot3_node
kill 1918
kill 1413
ros2 topic list
ros2 node list
source install/setup.bash 
ros2 launch launcher lanceur_3.launch.py 
ls
cd robmob_ws/
ls
rm -rf exploration/
cd src/
ros2 pkg create exploration --build-type ament_cmake --dependencies rclcpp nav_msgs geometry_msgs
cd ..
source install/setup.bash 
colcon build --packages-select my_teleop_joy
source install/setup.bash 
terminator
exit
ros2 run navigation raliement_points 
clear
ros launch launcher lanceur_3.launch.py
source /opt/ros/humble/setup.bash 
ros launch launcher lanceur_3.launch.py
ros2 launch launcher lanceur_3.launch.py
ros2 run navigation raliement_points 
ros2 run my_teleop_joy start_point_return_node 
ros2 launch launcher lanceur_3.launch.py 
ros2 run navigation exploration_node
ros2 run navigation raliement_points 
ros run my_teleop_joy start_point_return
ros2 run my_teleop_joy start_point_return
ros2 run my_teleop_joy start_point_return_node 
terminator 
cd robmob_ws/
source install/setup.bash 
terminator 
colcon build --packages-select navigation
source install/setup.bash 
terminator
colcon build --packages-select my_teleop_joy
colcon build --packages-select exploration
source install/setup.bash 
terminator
colcon build --packages-select exploration
exit
ros2 topic echo /move_base_simple/goal
clear
ros2 topic echo /move_base_simple/goal
clear
ros2 topic echo /move_base_simple/goal
ros2 topic echo /m/move_base_simple/goal
ros2 topic echo /move_base_simple/goal
clear
ros2 run my_teleop_joy start_point_return_node 
ros2 pkg prefix turtlebot3_cartographer
ls /home/fatah/simulation_ws/install/turtlebot3_cartographer/share/turtlebot3_cartographer/config
pwd
cd ..
cd simulation_ws/
ls
find . -type f -name "*.rviz"
gedit src/turtlebot3/turtlebot3_cartographer/rviz/tb3_cartographer.rviz
ros2 pkg list
ros2 run navigation raliement_points 
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
colcon build --packages-select exploration
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node
colcon build --packages-select exploration
source install/setup.bash 
colcon build --packages-select exploration
ros2 run exploration exploration_node
colcon build --packages-select launcher
source install/setup.bash 
rviz2
ros2 launch launcher lanceur_3.launch.py 
coclon build --packages-select path_finding
colcon build --packages-select path_finding
source install/setup.bash 
colcon build --packages-select path_finding
source install/setup.bash 
colcon build --packages-select path_finding
ros2 launch launcher lanceur_3.launch.py 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 launch launcher lanceur_3.launch.py 
colcon build --pakcages-select launcher
colcon build --packages-select launcher
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
ros2 launch launcher lanceur_2.launch.py
source install/setup.
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
colcon build --packages-select launcher
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
colcon build --packages-select launcher
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
cd robmob_ws/
colcon build --pachages-select navigation
colcon build --packages-select navigation
source install/
source install/setup.bash 
clear
terminator
exit
source install/setup.bash 
ros2 run turtlebot3_teleop teleop_keyboard
ros2 topic list
ros2 topic list /cmd_vel
ros2 topic echo /cmd_vel
ros topic list
ros2 topic list
ros2 topic echo /cmd_vel
ros2 topic echo /cmd_vel --qos-reliability reliable
echo $ROS_DOMAIN_ID
echo $ROS_LOCALHOST_ONLY
ros2 topic echo /cmd_vel
ros2 topic echo /cmd_vel --qos-reliability reliable
ros2 topic ecinfo cmd_vel
ros2 topic ecinfo /cmd_vel
ros2 topic info /cmd_vel
ros2 topic echo /cmd_vel --qos-reliability reliable
ros2 topic c info /cmd_vel
ros2 topic info /cmd_vel
rqtgraph
rqt_graph
ros2 topic info /cmd_vel
ros2 topic echo /cmd_vel
ros2 topic info /cmd_vel
ros2 topic echo /cmd_vel --qos-reliability reliable
clear
ros2 topic echo /cmd_vel --qos-reliability reliable
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist --rate 10 "{linear: {x: 0.1}, angular: {z: 0.0}}"
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist --rate 10 '{"linear": {"x": 0.1}, "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{"linear": {"x": 0.1}, "angular": {"z": 0.0}}'
ros2 topic echo /cmd_vel
ros2 topic list
ros2 topic pub /cmd_vel_bridge geometry_msgs/msg/Twist '{"linear": {"x": 0.1}, "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel_beometry_msgs/msg/Twist '{"linear": {"x": 0.1}, "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{"linear": {"x": 0.1}, "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{"linear": {"x": 0.1}0 "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{"linear": {"x": 0.0} "angular": {"z": 0.0}}'
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist '{"linear": {"x": 0.0}, "angular": {"z": 0.0}}'
echo $ROS_DOMAIN_ID
souce install/setup.bash 
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
cd robmob_ws/
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
terminator
cd
cd ros2_ws/
source install/setup.bash 
cd
echo RMW_IMPLEMENTATION
echo $RMW_IMPLEMENTATION
ros2 doctor --report
echo $ROS_DOMAIN_ID
cd robmob_ws/
terminator 
exirt
exit
ros2 run projet_indu camera_publisher 
source install/setup.bash 
ros2 run projet_indu camera_publisher 
cd robmob_ws/
colcon build --packages-select projet_indu
source install/setup.bash 
terminator 
rm -rf build install log
colcon build --packages-select projet_indu
source install/setup.bash 
terminator 
numpy
python3 -c "import numpy; print(numpy.__version__)"
pip show numpy
python3 -c "import numpy; print(numpy.__version__)"
pip uninstall -y numpy
sudo pip uninstall -y numpy
docker exec -it -u root turtlebot4 bash
docker exec -it -user root turtlebot4 bash
exit
docker exec -it --user root turtlebot4 bash
python3 -m pip install --user "numpy<2"
python3 -c "import numpy; print(numpy.__version__)"
cd robmob_ws/
source install/setup.bash 
ros2 run projet_indu camera_publisher 
exit
python3 -c "import numpy; print(numpy.__version__)"
ls -l /dev/video*
exit
source install/setup.bash 
cd robmob_ws/
source install/setup.bash 
ros2 run projet_indu camera_publisher 
ls -l /dev/video*
chmod 666 /dev/video0 /dev/video1
sudo chmod 666 /dev/video0 /dev/video1
exit
source install/setup.bash
source install/setup.bash
source install/setup.bash
source install/setup.bash
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
ros2 run projet_indu image_aruco 
ros2 topic list
ros2 run projet_indu camera_publisher 
ros2 launch launcher lanceur_2.launch.py 
ros2 run projet_indu camera_publisher 
ros2 run projet_indu image_aruco 
ros2 run projet_indu camera_publisher 
ros2 run projet_indu image_aruco 
ros2 run projet_indu camera_publisher 
ros2 run projet_indu image_aruco 
ros2 run projet_indu camera_publisher 
ros2 run projet_indu image_aruco 
ros2 launch launcher lanceur_2.launch.py 
ros2 run projet_indu camera_publisher 
ros2 run projet_indu teleop_aruco 
ros2 launch launcher lanceur_aruco_sim.launch.py 
ros2 topic list
ros2 topic echo /joy
ros2 topic echo /cmd_vel --qos-reliability reliable
ros2 topic echo /joy --qos-reliability reliable
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
cd robmob_ws/
source install/setup.bash 
ros2 run projet_indu camera_publisher 
terminator 
colcon build --executor sequential
source install/setup.bash 
terminator 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu image_aruco 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
source install/setup.bash 
terminator
colcon build --packages-select projet_indu
colcon build --packages-select launcher
source install/setup.bash 
terminator
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
terminator 
exit
ros2 launch launcher lanceur_3.launch.py 
find . -type d -name "turtlebot3_cartographer"
cd robmob_ws/
colcon build --executor-sequential
source /opt/ros/humble/setup.bash 
colcon build --executor-sequential
colcon build --executor sequential
souce install/setup.bash 
source install/setup.bash 
terminator 
find . -type d -name "turtlebot3_cartographer"
exit
cd robmob_ws/
ros2 launch launcher lanceur_3.launch.py 
cd ..
cd simulation_ws/
colcon build --packages-select turtlebot3_cartographer
source install/setup.bash 
cd ..
cd robmob_ws/
source install/setup.bash 
ros2 launch launcher lanceur_3.launch.py 
cd ..
cd simulation_ws/
colcon build --packages-select turtlebot3_cartographer
source install/setup.bash 
cd ..
cd robmob_ws/
source install/setup.bash 
colcon build --packages-select turtlebot3_cartographer
ros2 launch launcher lanceur_3.launch.py 
exit
<<<<<<< Updated upstream
=======
cd robmob_ws/
ros2 launch launcher lancuer_2
source install/setup.bash 
ros2 launch launcher lancuer_2.launch.py
ros2 launch launcher lanceur_2.launch.py -
ros2 launch launcher lanceur_2.launch.py
ros2 launch launcher lanceur_3.launch.py
ros2 topic list
ros2 topic echo /initialpose 
ros2 topic echo /scan
clear
ros2 topic info /scan
ros2 interface show sensor_msgs/msg/LaserScan
ros2 interface proto sensor_msgs/msg/LaserScan
ros2 interface show sensor_msgs/msg/LaserScan
ros2 topic list
terminator 
cd robmob_ws/
colcon build --executor sequential
source install/setup.bash 
terminator 
colcon build --packaeges-select navigation
colcon build --packages-select navigation
cd src/
cd navigation/
ls
cd src/
ls
cd 
cd robmob_ws/
colcon build --packages-select navigation
source install/setup.bash 
colcon build --packages-select navigation
colcon build --packages-select exploration
cd ~/robmob_ws
rm -rf build install log
colcon build --packages-select exploration
colcon build --executor sequential
source install/setup.bash 
exit
ros_turtle
ros_daemon_restart
clear
ros2 run projet_indu image_aruco 
ros2 topic echo /initialpose 
ros2 topic ecinfo initialpose 
ros2 topic ecinfo /initialpose 
ros2 topic info /initialpose 
ros2 topic info /jot
ros2 topic info /joy
ros2 node list
ros2 lifecycle deactivate /teleop_twist_joy_node
ros2 lifecycle list
ros2 lifecycle nodes
ros2 lifecycle get /teleop_twist_joy_node
pkill -f /teleop_twist_joy_node
pkill -f "/teleop_twist_joy_node"
ros2 node list
ps aux | grep /teleop_twist_joy_node
kill -9 971
kill -9 4032
kill -9 2304
kill 971
ps aux | grep /teleop_twist_joy_node
kill -9 973
ps aux | grep /teleop_twist_joy_node
ps aux | grep /joy_linux_node
kill -9 986
kill  986
ps aux | grep /joy_linux_node
kill 988
pgrep -f /teleop_twist_joy_node
clear
ros2 run projet_indu image_aruco 
ros_turtle
ros_daemon_restart
ros2 run projet_indu teleop_aruco 
ssh ubuntu@192.168.42.50
ros2 run projet_indu teleop_aruco 
ros_turtle
ros_daemon_restart
clear
ros2 run teleop_twist_keyboard teleop_twist_keyboard
clear
ros2 run projet_indu camera_publisher 
ros2 topic list -
ros2 topic list
ros2 echo /battery_state
ros2 topic echo /battery_state
ros2 topic list
ros2 node list | grep joy
clear
ros2 run projet_indu camera_publisher 
source install/setup.bash 
clear
ros_daemon_restart
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros_daemon_restart
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_viz view_robot.launch.py
cd robmob_ws/
source install/setup.bash 
terminator 
ros_turtle
ros_daemon_restart
terminator 
exit
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros2 topic list
ros2 topic info /scan
ros_turtle
ros_daemon_restart
cmear
clear
ros2 topic info /closest_obstacle
ros2 topic echo /closest_obstacle
ros_turtle
ros_daemon_restart
ros2 topic list
clear
ros2 run exploration scan_detect 
source install/setup.bash 
clear
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash 
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash 
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
source install/setup.bash 
clear
ros2 lifecycle get /my_teleop_joy_lifecycle
ros2 lifecycle set /my_teleop_joy_lifecycle configure
ros2 lifecycle set /my_teleop_joy_lifecycle activate
/my_teleop_joy_liflifecycle
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros2 topic list
clear
ros2 run exploration exploration_node 
clear
ros2 run turtlesim turtlesim_node
clear
ros2 lifecycle get /teleop_bot3_lifecycle_node
ros2 lifecycle set /teleop_bot3_lifecycle_node
ros2 lifecycle set /teleop_bot3_lifecycle_node configure
ros2 lifecycle set /teleop_bot3_lifecycle_node activate
ros2 lifecycle get /teleop_bot3_lifecycle_node
ros2 lifecycle set /teleop_bot3_lifecycle_node configure
ros2 lifecycle get /teleop_bot3_lifecycle_node
ros2 lifecycle set /teleop_bot3_lifecycle_node activate
ros2 lifecycle get /teleop_bot3_lifecycle_node
clear
ros_turtle
ros_daemon_restart
clear
ros2 topic lsit
ros2 topic list
ros2 run navigation raliement_points
clear
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
clear
ros2 run my_teleop_joy teleop_bot3_lifecycle_node 
clear
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=False use_rvie:=True
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True  use_rvie:=True
ros2 launch turtlebot3_cartographer cartographer.launch.py use_rvie:=True
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True  use_rvie:=True
source install/setup.bash
ros2 lifecycle get /my_teleop_joy_lifecycle_node
source install/setup.bash
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
source install/setup.bash
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle get /my_teleop_joy_lifecycle_node
source install/setup.bash 
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle get /my_teleop_joy_lifecycle_node
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
ros2 topic list
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 topic list
ros2 lifecycle set /my_teleop_joy_lifecycle_node configure
ros2 lifecycle set /my_teleop_joy_lifecycle_node activate
clear
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
clear
ros_turtle
ros_daemon_restart
ros2 topic list
clear
ros2 run path_finding resol_path_inflated 
clear
ros2 topic list
ros2 echo /battery_state
ros2 topic echo /battery_state
colcon build --packages-select my_teleop_joy
source install/setup.bv
source install/setup.bash 
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
source install/setup.bv
colcon build --packages-select my_teleop_joy
source install/setup.bv
source install/setup.bash 
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
source install/setup.bv
colcon build --packages-select my_teleop_joy
source install/setup.bv
source install/setup.bash
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash
ros2 run my_teleop_joy my_teleop_joy_lifecycle_node 
colcon build --packages-select my_teleop_joy
source install/setup.bash
clear
ros2 launch launcher launceur_2.launch.py 
ros2 launch launcher lanceur_2.launch.py 
clear
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 topic list
ros2 topic type /oakd/rgb/preview/image_raw
ros2 topic list
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
source install/setup.bash 
ros2 run projet_indu camera_publisher 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
colcon build --âckages select projet_indu
colcon build --packages select projet_indu
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu image_aruco 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu image_aruco 
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros_turtle
ros_daemon_restart
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros_turtle
ros_daemon_restart
ros2 topic list
ros2 topic echo /battery_state 
ros2 topic list
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros2 run navigation raliement_points
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros2 launch turtlebot4_viz view_robot.launch.py0
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
clear
ros2 run navigation raliement_points
colcon build --packages-select navigation
source install/setup.bash 
ros_turtle
ros_daemon_restart
ros2 run exploration exploration_node 
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle
ros_daemon_restart
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros2 topic list
ros2 launch turtlebot4_navigation slam.launch.py
ros2 topic list
ros2 topic echo /battery_state 
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
clear
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros_daemon_restart
ros2 topic list
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros2 run exploration exploration_node 
ros_turtle
ros_daemon_restart
clear
ros2 run navigation raliement_points
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle
ros_daemon_restart
clear
ros2 run path_finding resol_path_inflated
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restar
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2_turtle
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
clear
ros2 run exploration exploration_node 
ros_turtle
ros_daemon_restart
ssh ubuntu@192.168.42.50
ros_turtle
ros_daemon_restart
cleaf
clear
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
clear
ros2 run navigation raliement_points
ros_turtle
ros_daemon_restart
clear
ros_turtle
ros_daemon_restart
clear
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
clear
ros2 run exploration exploration_node 
ros_turtle
ros_daemon_restart
ros2 launch lanceur_2.launch.py
source install/setup.bash 
ros2 launch lanceur_2.launch.py
ros2 launch launcher lanceur_2.launch.py
colcon build --packages-select launcher
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
celar
clear
ros2 run navigation raliement_points
ros_turtle
ros_daemon_restart
clear
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros2 run exploration exploration_node 
ros2 run navigation raliement_points
ros2 run path_finding resol_path_inflated 
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
ros2 run navigation raliement_points
colcon build --packages-select navigation
source install/setup.bash 
colcon build --packages-select navigation
ros2 run navigation raliement_points
colcon build --packages-select navigation
source install/setup.bash 
colcon build --packages-select navigation
ros2 run navigation raliement_points
colcon build --packages-select navigation
source install/setup.bash 
ros2 run navigation raliement_points
ros2 run navigation raliement_points_autonome
colcon build --packages-select navigation
source install/setup.bash 
colcon build --packages-select navigation
source install/setup.bash 
ros2 run navigation raliement_points_autonome
ros2 run path_finding resol_path_inflated 
rviz2
clear
ros2 run my_teleop_joy start_point_return_node 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
ros2 run exploration dynamic_exploration_node 
source install/setup.bash 
ros2 launch launcher lanceur_2.launch.py 
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros2 run my_teleop_joy teleop_bot3_node 
ros2 run exploration scan_detect 
ros2 topic echo /closest_obstacle
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
ros2 run path_finding resol_path_inflated 
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 run navigation raliement_points_autonome 
ros2 topic info /map -v
ros2 run navigation raliement_points_autonome 
colcon build --packages-select navigation
source install/setup.bash 
ros_turtle
ros_daemon_restart
ros2 run exploration dynamic_exploration_node 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select explorati
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
ros_turtle
ros_daemon_restart
ros2 run exploration scan_detect 
ros2 run projet_indu image_aruco 
ros_daemon_restart
ros2 run projet_indu image_aruco 
ros_turtle
ros_daemon_restart
ros2 topic info /inflated_obstacles -v
ros2 topic list
ros2 topic info /inflated_obstacles -v
ros topic echo /oakd/rgb/preview/image_raw
ros2 topic echo /oakd/rgb/preview/image_raw
ros_turtle
ros_daemon_restart
ros2 topic echo /closest_obstacle
ros2 ropic list
ros2 topic list
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros2 run teleop_twist_keyboard teleop_twist_keyboard
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros2 run projet_indu image_aruco 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
clea
clear
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle
ros_daemon_restart
ros2 run projet_indu image_aruco 
ros2 topic list
ros2 run projet_indu camera_publisher 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu camera_publisher 
ros_turtle
ros_daemon_restart
colcon build --packages-select projet_indu 
source install/setup.bash 
colcon build --packages-select projet_indu 
source install/setup.bash 
cd robmob_ws/
source install/setup.b
source install/setup.ba
source install/setup.bash 
terminator 
exit
c robmob_ws
cd robmob_ws/
cd robmob_ws/
ros_turtle 
ros_daemon_restart 
clear
colcon build --packages-select navigation
source install/setup.bash 
clear
ros2 run navigation raliement_points_autonome 
colcon build --packages-select navigation
source install/setup.bash 
ros_turtle
ros_daemon_restart
clear
ros2 launch turtlebot4_viz view_robot.launch.py
clear
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
sourc install/setup.bash 
source install/setup.bash 
ros2 run projet_indu image_aruco 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu image_aruco 
ssh ubuntu@192.168.42.50
ros_turtle
ros_deamon_restart
ros_daemon_restart
ros2 launch turtlebot4_bringup robot.launch.py
clear
ros2 launch turtlebot4_bringup robot.launch.py
ros2 launch turtlebot4_bringup oakd.launch.py
source /opt/ros/humble/setup.bash 
ros2 launch turtlebot4_bringup oakd.launch.py
cd ..
cd simulation_ws/
source install/setup.bash 
source /opt/ros/humble/setup.bash 
ros2 launch turtlebot4_bringup robot.launch.py
clear
ros2 topic list
ros2 topic echo /oakd/rgb/preview/image_raw
ros2 launch turtlebot4_bringup oakd.launch.py enable_rgb:=true
ros2 topic echo /oakd/rgb/preview/image_raw
ros2 launch turtlebot4_bringup oakd.launch.py enable_rgb:=true
ros2 run rqt_image_view rqt_image_view
ros2 topic list
cd
cd robmob_ws/
ros2 topic echo /oakd/rgb/preview/camera_info
ros2 topic type /oakd/rgb/preview
ros2 launch turtlebot4_viz view_diagnostics.launch.py
ros2 node list
ros2 topic list
ros2 node list
ros2 topic list
ros2 topic info /oakd/rgb/preview/image_raw
ros2 topic list
clar
clear
source install/setup.bash 
clear
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
clear
source install/setup.
source install/setup.bash 
clear
ros2 run exploration dynamic_exploration_node 
ros_turtle
ros_daemon_restart
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 topiclist
ros2 topic list
ros2 run projet_indu camera_publisher 
clear
ssh ubuntu@192.168.42.50
ros_turtle
ros_daemon_restart
ros2 run projet_indu camera_publisher 
ssh ubuntu@192.168.42.50
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros2 launch turtlebot4_navigation slam.launch.py sync:=false
ros2 launch turtlebot4_navigation slam.launch.py
clear
ros2 launch turtlebot4_navigation slam.launch.py
clear
ros2 launch turtlebot4_navigation slam.launch.py
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
clear
colcon build --packages-select exploration 
colcon build --packages-select path_finding
source install/setup.bash 
clear
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros2 run path_finding resol_path_inflated 
ros_daemon_restart
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated_partial 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated_partial 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run path_finding resol_path_inflated_partial 
ros_turtle
ros2 run navigation raliement_points_autonome 
colcon build --packages-select path_finding
source install/setup.bash 
ros2 run navigation raliement_points_autonome 
ros_daemon_restart
ros2 run navigation raliement_points_autonome 
colcon build --packages-select navigation 
source install/setup.bash 
ros2 run navigation raliement_points_autonome 
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_daemon_restart
clear
colcon build --packages-select exploration
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros_daemon_restart
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploration_node 
ros_turtle
ros_daemon_restart
ros2 topic list
/closest_obstacle
source install/setup.bash 
ros2 topic echo /closest_obstacle
ros_turtle
ros_daemon_restart
ros2_turtle
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle
ros2_turtle
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle 
ros_daemon_restart 
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros_turtle 
ros_daemon_restart 
source install/setup.bash 
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle 
ros_daemon_restart 
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
clear
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 topic list
ros_turtle
exit
ros_turtle 
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
clear
colcon build --packages-select projet_indu
source install/setup.bash
ros_turtle
ros_daemon_restart
ros2 topic list
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ssh ubuntu@192.168.42.50
ros_turtle 
ros_daemon_restart 
ros2 topic list
clear
ros2 run projet_indu image_aruco 
r
os_turtle
ros_turtle 
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle
ros_daemon_restart
ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
ros2 topic list
ros2 topic list | grep donnee_image_1
ros_turtle 
ros_daemon_restart 
ros2 topic list
ros2 run projet_indu image_aruco 
ros_turtle 
ros_daemon_restart 
exit
ros_turtle
ros_daemon_restart
ros2 topic list
exit
ros_turtle
ros_daemon_restart
ros2 topic list
ros_turtle
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2 run navigation raliement_points_autonome 
ros_turtle
ros_daemon_restart
ros2 run path_finding resol_path_inflated_partial 
ros_turtle
ros_daemon_restartThe
ros_daemon_restart
ros2 run my_teleop_joy teleop_bot3_node 
ros_turtle
ros_daemon_restart
colcon build --packages-select exploration
source install/setup.bash 
ros2 run exploration dynamic_exploitation_node 
ros2 run projet_indu image_aruco 
ros_daemon_restart
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_navigation slam.launch.py
ros_turtle
ros_daemon_restart
ros2 run path_finding resol_path_inflated_partial 
ros_turtle
ros_daemon_restart
ros2 run my_teleop_joy start_point_return_node 
ros2 topic list
ros2 run projet_indu teleop_aruco_bot3 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu teleop_aruco_bot3 
colcon build --packages-select projet_indu
source install/setup.bash 
ros2 run projet_indu teleop_aruco_bot3 
ros_turtle
ros_daemon_restart
ros2 run navigation raliement_points_autonome 
ros_turtle
ros_daemon_restart
ros2 launch turtlebot4_viz view_robot.launch.py
terminator 
source install/setup.bash 
terminator 
cd robmob_ws/
terminator 
colcon build --packages-select exploration
source install/setup.bash 
terminator 
exit
>>>>>>> Stashed changes
