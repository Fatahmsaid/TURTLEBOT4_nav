#!/usr/bin/env python3
import rclpy
from rclpy.lifecycle import LifecycleNode
from rclpy.lifecycle import TransitionCallbackReturn

from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist


class JoyTeleopLifecycle(LifecycleNode):

    def __init__(self):
        super().__init__('teleop_bot3_lifecycle_node')

        self.linear_scale = 0.5
        self.angular_scale = 1.0

        self.pub = None
        self.sub = None

        self.active = False  

        self.get_logger().info("JoyTeleop Lifecycle node créé")

    # ================= LIFECYCLE =================

    def on_configure(self, state):
        self.get_logger().info("on_configure()")

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(Joy, '/joy', self.com, 10)

        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state):
        self.get_logger().info("on_activate()")

        self.pub.on_activate()
        self.active = True

        return TransitionCallbackReturn.SUCCESS

    def on_deactivate(self, state):
        self.get_logger().info("on_deactivate()")

        self.active = False
        self.pub.on_deactivate()

        return TransitionCallbackReturn.SUCCESS

    def on_cleanup(self, state):
        self.get_logger().info("on_cleanup()")

        self.destroy_publisher(self.pub)
        self.destroy_subscription(self.sub)

        self.pub = None
        self.sub = None

        return TransitionCallbackReturn.SUCCESS

    # ================= CALLBACK =================

    def com(self, msg):
        if not self.active:
            return

        if abs(msg.axes[0]) < 0.001 and abs(msg.axes[1]) < 0.001:
            return

        twist = Twist()
        twist.linear.x = msg.axes[1] * self.linear_scale
        twist.angular.z = msg.axes[0] * self.angular_scale

        self.pub.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = JoyTeleopLifecycle()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
