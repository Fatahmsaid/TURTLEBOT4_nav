#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
from collections import deque


class LargestCircleDepthDetector(Node):
    def __init__(self):
        super().__init__('detcetion_du_cercle')
        self.bridge = CvBridge()

        # Tampons pour stocker les centres et rayons
        self.center_buffer = deque(maxlen=10)
        self.radius_buffer = deque(maxlen=10)

        #on vérfie si les images ont bie reçus
        self.color_image_received = False
        self.depth_image_received = False

        # on sabonne à la cam
        # voir si on peut set la cam à une résolution maximale
        self.color_subscription = self.create_subscription(
            Image, '/camera/camera/color/image_rect_raw', self.color_callback, 10
        )
        self.depth_subscription = self.create_subscription(
            Image, '/camera/camera/depth/image_rect_raw', self.depth_callback, 10
        )

        self.get_logger().info("nNode started")


    #conversion des images recus
    def color_callback(self, msg):
        self.color_image_received = True
        self.color_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        self.process_images()

    def depth_callback(self, msg):
        self.depth_image_received = True
        self.depth_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='16UC1')
        self.process_images()

    def process_images(self):
    
        if not self.color_image_received:
            self.get_logger().warn("Waiting for color image...")
            return

        if not self.depth_image_received:
            self.get_logger().warn("Waiting for depth image...")
            return

        # Cniveaux de gris
        gray_image = cv2.cvtColor(self.color_image, cv2.COLOR_BGR2GRAY)

        # faut mettre des traitemtns d'images plus sophistiqués comme pour les aruco
        blurred_image = cv2.GaussianBlur(gray_image, (15, 15), 0)

        edges = cv2.Canny(blurred_image, 50, 150) # Ddetection des contours avec Canny
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) # cv2.RETR_LIST 

        
        filtered_contours = [cnt for cnt in contours if cv2.contourArea(cnt) > 500] # je supprime les contours iérieurs à 500 pixels

        if filtered_contours:
            largest_contour = max(filtered_contours, key=cv2.contourArea) # on chosit le plus grand

            
            (x, y), radius = cv2.minEnclosingCircle(largest_contour) # on trouve le cecrle correspodant au contour
            center = (int(x), int(y))
            radius = int(radius)

            

            # Ici on lisse les moyennes des contours et rayons
            self.center_buffer.append(center)
            self.radius_buffer.append(radius)

            # centre et le rayon moyens
            avg_center = np.mean(self.center_buffer, axis=0).astype(int)
            avg_radius = int(np.mean(self.radius_buffer))

            # profondeur au centre du cercle
            depth_value = self.depth_image[avg_center[1], avg_center[0]]




            # Dessiner 
            cv2.circle(self.color_image, tuple(avg_center), avg_radius, (255, 255, 0), 2)  # Grand cercle 
            cv2.circle(self.color_image, tuple(avg_center), 5, (0, 0, 255), -1)  # Centre du cercle 
            cv2.putText(
                self.color_image,
                f"Depth: {depth_value:.2f} mm",
                (avg_center[0] + 10, avg_center[1] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2
            )
            cv2.putText(
                self.color_image,
                f"Center: ({avg_center[0]}, {avg_center[1]})",
                (avg_center[0] + 10, avg_center[1] + 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),  # Blanc pour les coordonnées
                2
            )

            self.get_logger().info(
                f"Detected circle center: {avg_center}, Radius: {avg_radius}, Depth: {depth_value:.2f} mm"
            )
        else:
            self.get_logger().info("No valid contours")

        # Afficher l'image avec le cercle détecté
        cv2.imshow("Detection plus grand cercle + profondeur", self.color_image)
        cv2.waitKey(1)  # Nécessaire pour afficher l'image correctement


def main(args=None):
    rclpy.init(args=args)
    node = LargestCircleDepthDetector()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
