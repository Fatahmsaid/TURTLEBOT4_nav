# TurtleBot 3 Gazebo Simulation

This guide covers the TurtleBot 3 simulation included with the Docker development environment. Start the container from the repository root:

```bash
./bash_scripts/start_docker.bash
```

Open another container terminal with `./bash_scripts/join_docker.bash`, then build the simulation workspace. The setup script downloads its source dependencies into `~/simulation_ws/src`.

```bash
cd ~/simulation_ws
colcon build --symlink-install
source install/setup.bash
```

## Start the simulation

Launch the default TurtleBot 3 world:

```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

Other available worlds include:

```bash
ros2 launch turtlebot3_gazebo turtlebot3_dqn_stage2.launch.py
ros2 launch turtlebot3_gazebo turtlebot3_house.launch.py
```

The repository also provides an integrated launch file:

```bash
ros2 launch launcher lanceur_3.launch.py
```

## Run SLAM and visualize the map

Use SLAM Toolbox or Cartographer with simulation time enabled:

```bash
ros2 launch slam_toolbox online_async_launch.py use_sim_time:=True
```

or:

```bash
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
```

To start RViz separately:

```bash
ros2 run rviz2 rviz2
```

Add the `RobotModel`, `LaserScan`, `Map`, and `TF` displays as needed.

## Save a map

Save the generated occupancy grid from the container:

```bash
ros2 run nav2_map_server map_saver_cli -f map_name
```

This creates `map_name.pgm` and `map_name.yaml` in the current directory.
