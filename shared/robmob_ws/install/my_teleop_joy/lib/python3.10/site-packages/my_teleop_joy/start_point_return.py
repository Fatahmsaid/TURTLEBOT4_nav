import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from tf2_ros import Buffer, TransformListener
import threading


class StartPoseSaver(Node):

    def __init__(self):
        super().__init__('start_pose_saver')

        self.goal_pub = self.create_publisher(PoseStamped,'/move_base_simple/goal',10)

        # TF listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.start_pose = None
        self.pose_saved = False

        # Timer pour essayer de récupérer la pose au démarrage
        self.timer = self.create_timer(1.0, self.try_get_start_pose)

        # Thread pour l'entrée utilisateur (sinon ROS bloque)
        self.input_thread = threading.Thread(target=self.user_prompt)
        self.input_thread.daemon = True
        self.input_thread.start()

        self.get_logger().info("Start Pose Saver node lancé")

    def try_get_start_pose(self):
        if self.pose_saved:
            return

        try:
            transform = self.tf_buffer.lookup_transform('map','base_link',rclpy.time.Time())

            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.pose.position.x = transform.transform.translation.x
            pose.pose.position.y = transform.transform.translation.y
            pose.pose.position.z = transform.transform.translation.z
            pose.pose.orientation = transform.transform.rotation

            self.start_pose = pose
            self.pose_saved = True

            self.get_logger().info(f"Position de départ sauvegardée : "f"x={pose.pose.position.x:.3f}, y={pose.pose.position.y:.3f}")


        except Exception as e:
            self.get_logger().warn(f"TF indisponible: {e}")

    def user_prompt(self):
        while rclpy.ok():
            if not self.pose_saved:
                continue

            cmd = input("\nPublier le point de départ comme goal ? (y/n): ")

            if cmd.lower() == 'y':
                self.publish_start_pose()
            elif cmd.lower() == 'n':
                print("Ok, rien publié.")
            else:
                print("Entrer y ou n.")

    def publish_start_pose(self):
        if self.start_pose is None:
            self.get_logger().warn("Pose de départ non disponible")
            return

        self.start_pose.header.stamp = self.get_clock().now().to_msg()
        self.goal_pub.publish(self.start_pose)
        self.get_logger().info("Point de départ publié sur /move_base_simple/goal")


def main():
    rclpy.init()
    node = StartPoseSaver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
