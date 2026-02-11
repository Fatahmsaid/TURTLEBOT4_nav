#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

import cv2
from cv_bridge import CvBridge

from sensor_msgs.msg import Image


class CameraPublisher(Node):
    def __init__(self):
        super().__init__('camera_publisher')

<<<<<<< Updated upstream
        self.publisher_ = self.create_publisher(
            Image,
            '/notre_camera',
            10
        )
=======
        self.publisher_ = self.create_publisher(Image,'/notre_camera',10)
>>>>>>> Stashed changes

        self.bridge = CvBridge()

        # Ouvre la webcam (0 = caméra par défaut)
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            self.get_logger().error("Impossible d'ouvrir la caméra")
            rclpy.shutdown()
            return

        # Optionnel : régler la résolution
        #self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        #self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        self.timer = self.create_timer(
            1.0 / 30.0,   # 30 FPS
            self.timer_callback
        )

        self.get_logger().info("Camera publisher Python started")

    def timer_callback(self):
        ret, frame = self.cap.read()

        if not ret or frame is None:
            self.get_logger().warn("Frame vide")
            return

        height, width, channels = frame.shape

        # Affichage taille image dans le terminal
        self.get_logger().info(f"Image size: {width} x {height} | Channels: {channels}")

        msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "camera_color_frame"

        self.publisher_.publish(msg)

    def destroy_node(self):
        self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = CameraPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()



# Ajout de : 


# * Dans start_docker : 
# --device=/dev/video0 \
# --device=/dev/video1 \
# --group-add video \

# * Retour a une version prédécente de Numpy 
# python3 -m pip install --user "numpy<2"
# python3 -c "import numpy; print(numpy.__version__)"