from geometry_msgs.msg import Twist
from std_msgs.msg import Float32MultiArray
import rclpy
from rclpy.node import Node


class JoyTeleop(Node):
    def __init__(self):
        super().__init__('teleop_aruco')

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        #self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(Float32MultiArray,'/donnee_image_1',self.com,10)

        self.x_center = 125  # centre image
        self.deadband_px = 20

        self.linear_gain = 1.5
        self.angular_gain = 1.5

    def com(self, data):
        twist = Twist()

        # Sécurité : message invalide
        if len(data.data) < 3 or data.data[0] < 0:
            # self.get_logger().warn("Aruco non détecté -> arrêt robot")
            self.stop_robot()
            return

        cx = data.data[0]
        depth = data.data[2]  


        if 0.2 < abs(depth) < 0.45 or abs(depth) > 0.8:
            twist.linear.x = 0.0
        elif abs(depth) < 0.2 :
            twist.linear.x = -depth * self.linear_gain
        else:
            twist.linear.x = depth * self.linear_gain


        offset_lateral = cx - self.x_center

        if abs(offset_lateral) < self.deadband_px:
            twist.angular.z = 0.0
        else:
            twist.angular.z = - (offset_lateral / self.x_center) * self.angular_gain

        self.pub.publish(twist)

    def stop_robot(self):
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.pub.publish(twist)


def main():
    rclpy.init()
    node = JoyTeleop()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
