# TurtleBot 4 Autonomous Exploration and Navigation

ROS 2 packages and a Docker-based development environment for SLAM, autonomous exploration, path finding, and dynamic obstacle handling with TurtleBot 4. A TurtleBot 3 Gazebo simulation is also provided for development without the physical robot.

![System architecture](media/global_architecture.png)

## Project features

- **Mapping and localization** using the TurtleBot 4 navigation stack and SLAM Toolbox.
- **Exploration and obstacle handling** with custom ROS 2 nodes that use occupancy-grid maps and laser scans.
- **Path finding and navigation** packages, joystick teleoperation, and launch files for simulation and the real robot.
- **Simulation demos** using TurtleBot 3 in Gazebo.

The custom ROS 2 packages are in [`shared/robmob_ws/src`](shared/robmob_ws/src). The integrated TurtleBot 4 launch file is `launcher/lanceur_3_reel.launch.py`; the TurtleBot 3 Gazebo launch file is `launcher/lanceur_3.launch.py`.

## Demos

### TurtleBot 4 autonomous exploration in simulation
![TurtleBot 4 autonomous exploration in simulation](media/in_sim_area_exploration-ezgif.com-video-to-gif-converter.gif)

### Real-world dynamic obstacle avoidance
![Real-world dynamic obstacle avoidance demo](media/in_real_dynamic_exploration_and_exploitataion1.gif)


## Requirements

- Ubuntu LTS
- Docker Engine and the Docker Compose plugin
- An X11 desktop session to run RViz and Gazebo from the container

## Quick start

Run these commands from the repository root:

```bash
# Build the ROS 2 Humble image and fetch the TurtleBot 3 simulation dependencies
./bash_scripts/install_turtlebot4_docker.bash

# Start the container
./bash_scripts/start_docker.bash
```

Open another terminal in the running container with:

```bash
./bash_scripts/join_docker.bash
```

Build the project workspace inside the container:

```bash
cd ~/robmob_ws
colcon build --symlink-install
source install/setup.bash
```

The container uses host networking and privileged device access for ROS discovery, robot hardware, and graphical applications. Review `docker-compose.yaml` and `bash_scripts/start_docker.bash` before running it.

## Run on a TurtleBot 4

Connect to the robot using the network and access details provided for your TurtleBot 4. Do not commit robot credentials or network-specific values to the repository.

Set the ROS domain to match the robot. If your setup uses a Fast DDS Discovery Server, also set its address:

```bash
export ROS_DOMAIN_ID=<robot-domain-id>
export ROS_DISCOVERY_SERVER=<robot-ip>:11811
ros_turtle
ros2 daemon stop
ros2 daemon start
```

Check that the robot topics are visible, then start the integrated launch:

```bash
ros2 topic list
ros2 launch launcher lanceur_3_reel.launch.py
```

The launch starts TurtleBot 4 SLAM and visualization, joystick teleoperation, path finding, and navigation. For SLAM alone, use the upstream launch files:

```bash
ros2 launch turtlebot4_navigation slam.launch.py
ros2 launch turtlebot4_viz view_robot.launch.py
```

## Run the Gazebo simulation

The setup script fetches the TurtleBot 3 simulation repositories into `~/simulation_ws/src`. Build them in the container, then start the integrated simulation:

```bash
cd ~/simulation_ws
colcon build --symlink-install
source install/setup.bash
ros2 launch launcher lanceur_3.launch.py
```

See [SIMULATION_README.md](SIMULATION_README.md) for standalone simulation, SLAM, visualization, and map-saving commands.

## Save a map

After SLAM has generated a map, save it with:

```bash
ros2 run nav2_map_server map_saver_cli -f map_name
```

This creates `map_name.pgm` and `map_name.yaml` in the current directory.

## Demos

### TurtleBot 4 autonomous exploration in simulation
![TurtleBot 4 autonomous exploration in simulation](media/in_sim_area_exploration-ezgif.com-video-to-gif-converter.gif)

### Real-world dynamic obstacle avoidance
![Real-world dynamic obstacle avoidance demo](media/in_real_dynamic_exploration_and_exploitataion1.gif)

## References

- [TurtleBot 4 User Manual](https://turtlebot.github.io/turtlebot4-user-manual/)
- [ROS 2 Humble documentation](https://docs.ros.org/en/humble/)
