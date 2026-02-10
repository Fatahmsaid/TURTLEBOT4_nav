#!/usr/bin/env python3
import rclpy
from rclpy.lifecycle import LifecycleNode
from rclpy.lifecycle import TransitionCallbackReturn

from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class MyTeleopJoyLifecycle(LifecycleNode):

    def __init__(self):
        super().__init__('my_teleop_joy_lifecycle_node')

        self.linear_speed = 2.0
        self.angular_speed = 2.0

        self.pub_cmd_vel = None
        self.sub_joy = None

        self.active = False  

        self.get_logger().info("Lifecycle teleop joy créé")

    # ================= LIFECYCLE =================

    def on_configure(self, state):
        self.get_logger().info("on_configure()")

        self.pub_cmd_vel = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10
        )

        self.sub_joy = self.create_subscription(
            Joy, '/joy', self.joy_callback, 10
        )

        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state):
        self.get_logger().info("on_activate()")

        self.pub_cmd_vel.on_activate()
        self.active = True   

        return TransitionCallbackReturn.SUCCESS

    def on_deactivate(self, state):
        self.get_logger().info("on_deactivate()")

        self.active = False  
        self.pub_cmd_vel.on_deactivate()

        return TransitionCallbackReturn.SUCCESS

    def on_cleanup(self, state):
        self.get_logger().info("on_cleanup()")

        self.destroy_publisher(self.pub_cmd_vel)
        self.destroy_subscription(self.sub_joy)

        self.pub_cmd_vel = None
        self.sub_joy = None

        return TransitionCallbackReturn.SUCCESS

    # ================= CALLBACK =================

    def joy_callback(self, msg):
        if not self.active:
            return

        twist = Twist()
        twist.linear.x = msg.axes[1] * self.linear_speed
        twist.angular.z = msg.axes[0] * self.angular_speed

        self.pub_cmd_vel.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = MyTeleopJoyLifecycle()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
