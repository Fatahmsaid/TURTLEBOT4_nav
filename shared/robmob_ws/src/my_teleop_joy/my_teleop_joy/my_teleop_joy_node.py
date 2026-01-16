#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class MyTeleopJoy(Node):

    def __init__(self):
        super().__init__('my_teleop_joy_node')

        self.pub_cmd_vel = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub_joy = self.create_subscription(Joy, '/joy', self.joy_callback, 10)

        self.linear_speed = 2.0 # modifiable 
        self.angular_speed = 2.0

        self.get_logger().info("c'est ok !!")

    def joy_callback(self, msg):
        twist = Twist()

        twist.linear.x = msg.axes[1] * self.linear_speed
        twist.angular.z = msg.axes[0] * self.angular_speed

        self.pub_cmd_vel.publish(twist)


def main(args=None):
        rclpy.init(args=args)
        node = MyTeleopJoy()
        rclpy.spin(node)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

'''
cd ~/robmob_ws
colcon build
source install/setup.bash
'''
