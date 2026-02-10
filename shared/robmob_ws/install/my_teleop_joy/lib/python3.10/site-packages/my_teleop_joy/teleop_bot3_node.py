from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node

class JoyTeleop(Node):
    def __init__(self):
        super().__init__('joy_teleop')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(Joy, '/joy', self.com, 10)
        self.linear_scale = 0.5
        self.angular_scale = 1.0

    def com(self, msg):
        twist = Twist()
        
        if abs(msg.axes[0]) < 0.001 and abs(msg.axes[1]) < 0.001:
            return

    	

        twist.linear.x = msg.axes[1] * self.linear_scale   # partie joy vertical
        twist.angular.z = msg.axes[0] * self.angular_scale # partie joy horizontal
        self.pub.publish(twist)

def main():
    rclpy.init()
    node = JoyTeleop()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()



# lancer les noeuds dans le diao
# on utulise cartographer mais peut etre se renseigner sur slam_toolbox
# ros2 run joy joy_node --ros-args -p device:=/dev/input/js1
# ros2 topic echo /joy --qos-reliability reliable

# docker exec -it -u root turtlebot4 bash


# sauvegarder la map (occupancy grid 2D) : ros2 run nav2_map_server map_saver_cli -f my_map

# sauvegarder map Cartographer interne (les pbstream (trajectoires, submaps, graphe SLAM)): ros2 service call /write_state cartographer_ros_msgs/srv/WriteState "{filename: 'map.pbstream'}"


# ros2 launch cartographer_ros cartographer.launch.py \
   #load_state_filename:=map.pbstream \
   #load_frozen_state:=true


# Transformer la map en COSTMAP 2D (les obstacles sont auromatuiquement augmentés) : ros2 run nav2_costmap_2d costmap_2d_publisher --ros-args -p map_topic:=/map -p costmap_topic:=/costmap -p publish_frequency:=1.0

# sauvegarder la trajectoire : ros2 bag record /tf /tf_static /scan


# la cost map augment automatiquement les obstacles, et elle indispensable pour la navigation autonome



# Explication du prof :
#1. On peut sauvegarder la map en format pgm et yaml avec : ros2 run nav2_map_server map_saver_cli -f my_map
#2. Pour le projet on doit lire dynamiquent la carte dans le service : /slam_toolbox/dynamic_map (voir pour la version de cartographer)
#3. Si on lance un nouveau Rviz et qu'on veut telechger une map pré sauvegarder (voit lanchfile envoyé par le prof) : ros2
# il va mettre cartographer
