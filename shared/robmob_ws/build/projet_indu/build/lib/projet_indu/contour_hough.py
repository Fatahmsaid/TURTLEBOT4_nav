#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
from collections import deque


class StableRingDetector(Node):
    def __init__(self):
        super().__init__('stable_ring_detector')
        self.bridge = CvBridge()

        # Tampons pour lisser le centre et le rayon du cercle interne
        self.center_buffer = deque(maxlen=10)
        self.radius_buffer = deque(maxlen=10)

        # Seuil pour ignorer les petits cercles
        self.min_radius_threshold = 50  # Rayon minimum (ajustez selon la taille de la pièce)

        # Abonnement au topic de l'image de la caméra
        self.image_subscription = self.create_subscription(
            Image, '/camera/camera/color/image_rect_raw', self.listener_callback, 10
        )
        self.get_logger().info("Node started, detecting the ring center...")

    def listener_callback(self, msg):
        # Convertir l'image ROS en image OpenCV
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        image_tmp = self.bridge.imgmsg_to_cv2(msg)

        # Prétraitement : conversion en niveaux de gris et flou
        gray_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        blurred_image = cv2.GaussianBlur(gray_image, (15, 15), 0)

        cv2.imshow("Rblurred image", blurred_image)

        hsv = cv2.cvtColor(image_tmp, cv2.COLOR_BGR2HSV)
        v = hsv[:, :, 2]  # Canal de luminance (V)
        _, binary = cv2.threshold(v, 150, 255, cv2.THRESH_BINARY)

        cv2.imshow("Rimage_binarisee", binary)


        # Détection des contours pour isoler les formes circulaires
        _, thresh = cv2.threshold(blurred_image, 50, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # Créer un masque pour conserver uniquement les objets circulaires
        circular_mask = np.zeros_like(gray_image)

        for contour in contours:
            # Approximons le contour pour éliminer les irrégularités
            perimeter = cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

            # Vérifier la circularité en comparant l'aire et le périmètre
            area = cv2.contourArea(contour)
            if perimeter > 0:  # Éviter la division par zéro
                circularity = 4 * np.pi * (area / (perimeter ** 2))
            else:
                circularity = 0

            # Définir un seuil de circularité (proche de 1 pour les cercles parfaits)
            if 0.7 < circularity <= 1.2 and area > 500:  # Ajustez `area` selon la taille attendue
                cv2.drawContours(circular_mask, [contour], -1, 255, -1)  # Conserver ce contour

        # Afficher l'image binaire filtrée (uniquement avec les objets circulaires)
        cv2.imshow("Filtered Binary Image (Circular Objects Only)", circular_mask)

        # Appliquer le masque circulaire à l'image d'origine
        filtered_image = cv2.bitwise_and(blurred_image, circular_mask)

        # Détection des cercles avec HoughCircles
        circles = cv2.HoughCircles(
            filtered_image,
            cv2.HOUGH_GRADIENT,
            dp=1.2,
            minDist=50,
            param1=100,
            param2=30,
            minRadius=20,
            maxRadius=200
        )

        if circles is not None:
            circles = np.uint16(np.around(circles))
            for circle in circles[0, :]:
                center = (circle[0], circle[1])  # Coordonnées du centre
                radius = circle[2]  # Rayon du cercle

                # Filtrer les petits cercles
                if radius < self.min_radius_threshold:
                    self.get_logger().info(f"Ignoring small circle with radius: {radius}")
                    continue

                # Ajouter le centre et le rayon au tampon pour le lissage
                self.center_buffer.append(center)
                self.radius_buffer.append(radius)

            # Si des cercles valides ont été détectés
            if len(self.center_buffer) > 0 and len(self.radius_buffer) > 0:
                # Calculer le centre et le rayon moyens
                avg_center = tuple(np.mean(self.center_buffer, axis=0).astype(int))
                avg_radius = int(np.mean(self.radius_buffer))

                # Dessiner le cercle détecté (lissé)
                cv2.circle(cv_image, avg_center, avg_radius, (255, 0, 0), 2)  # Grand cercle en bleu
                cv2.circle(cv_image, avg_center, 5, (0, 0, 255), -1)  # Centre du cercle en rouge

                self.get_logger().info(f"Ring center: {avg_center}, Radius: {avg_radius}")
            else:
                self.get_logger().info("No valid circles detected")
        else:
            self.get_logger().info("No circles detected")

        # Afficher l'image finale avec les cercles détectés
        cv2.imshow("Ring Detection", cv_image)
        cv2.waitKey(1)


def main(args=None):
    rclpy.init(args=args)
    node = StableRingDetector()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
