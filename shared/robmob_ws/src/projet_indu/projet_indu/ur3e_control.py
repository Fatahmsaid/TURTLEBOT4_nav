#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from sensor_msgs.msg import Joy


class SimpleTwistPublisher(Node):
    def __init__(self):
        super().__init__('ur3e_control')

        self.publisher_ = self.create_publisher(TwistStamped,'/servo_node/delta_twist_cmds',10)

        self.subscription = self.create_subscription(Joy,'/joy',self.joy_callback,10)

        self.timer = self.create_timer(0.01, self.publish_twist)

        self.x_1 = 0.0
        self.y_1 = 0.0
        self.z_f = 0.0
        self.r_x = 0.0
        self.r_y = 0.0
        self.r_z = 0.0

        self.get_logger().info("Le robot est prêt")

    def joy_callback(self, msg):
        # Translation
        self.x_1 = msg.axes[4]        # joystick droit avant/arrière
        self.y_1 = msg.axes[3]        # joystick droit gauche/droite

        # Triggers
        z_up = max(0.0, 1.0 - msg.axes[5])   # R2
        z_down = max(0.0, 1.0 - msg.axes[2]) # L2
        self.z_f = z_up - z_down

        # Rotation
        self.r_y = msg.axes[1]
        self.r_x = msg.axes[0]
        self.r_z = msg.axes[6]

    def publish_twist(self):
        twist_msg = TwistStamped()
        twist_msg.header.stamp = self.get_clock().now().to_msg()
        twist_msg.header.frame_id = "flange"

        twist_msg.twist.linear.x = self.x_1
        twist_msg.twist.linear.y = self.y_1
        twist_msg.twist.linear.z = self.z_f

        twist_msg.twist.angular.x = self.r_x
        twist_msg.twist.angular.y = self.r_y
        twist_msg.twist.angular.z = self.r_z

        self.publisher_.publish(twist_msg)
        self.get_logger().debug(f"Twist publié: {twist_msg}")


def main(args=None):
    rclpy.init(args=args)
    node = SimpleTwistPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
