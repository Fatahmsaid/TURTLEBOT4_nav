#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float32MultiArray  # On peut également utiliser un message "Point"

from cv_bridge import CvBridge
import cv2
import numpy as np

#à rajouter dans la simulation
from sensor_msgs.msg import CameraInfo

# Paramètres de la cam en var glb 
# fx, fy, cx, cy = None, None, None, None
#fx : distance focale en pixels sur l'axe horizontal (x).
#fy : distance focale en pixels sur l'axe vertical (y)

# cx : coordonnée du centre optique sur l'axe horizontal (x).
# cy : coordonnée du centre optique sur l'axe vertical (y).

class ArucoDetector(Node):
    def __init__(self):
        super().__init__('aruco_detector')
        self.bridge = CvBridge()

    
        self.image_publisher = self.create_publisher(Image, '/image_aruco', 10)
        self.data_publisher = self.create_publisher(Float32MultiArray, '/donnee_image_1', 10)


        # Abonnement au topic de l'image de la caméra, à voir si on peut pas set la cam à une résolution max
<<<<<<< Updated upstream
        self.image_subscription = self.create_subscription(Image, '/notre_camera', self.listener_callback, 10)
=======
        #self.image_subscription = self.create_subscription(Image, '/notre_camera', self.listener_callback, 10)
        self.image_subscription = self.create_subscription(Image, '/oakd/rgb/preview/image_raw', self.listener_callback, 10)

        # ros2 launch turtlebot4_bringup oakd.launch.py
        # ssh ubuntu@192.168.42.50

>>>>>>> Stashed changes
        self.get_logger().info("Node started, detecting ArUco markers...")

        marker_length = 0.043  # en mètres

        self.marker_points = np.array([
        [-marker_length/2,  marker_length/2, 0],
        [ marker_length/2,  marker_length/2, 0],
        [ marker_length/2, -marker_length/2, 0],
        [-marker_length/2, -marker_length/2, 0]
        ], dtype=np.float32)


    def normalize_angle(self, angle):
        """Normalise l'angle pour qu'il soit compris entre -180 et 180 degrés."""
        if angle > 0 :
            angle = angle - 180
        else :
            angle = angle + 180
        return angle
    
    # def camera_info_callback(self, msg):
    #     """ Callback pour recevoir les informations de la caméra, puis on les renseigne dans le code """
    #         self.camera_matrix = np.array(msg.k).reshape(3, 3)
    #         self.dist_coeffs = np.array(msg.d)
    #         self.get_logger().info(f"Camera matrix:\n{self.camera_matrix}")
    #         self.get_logger().info(f"Distortion coeffs:\n{self.dist_coeffs}")
    #         self.get_logger().info("Camera info received and parameters initialized.")

    def listener_callback(self, msg):

        image_tmp = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8') # image ros en open cv
        image_brut = self.bridge.imgmsg_to_cv2(msg) # image ros en open cv

        height, width, channels = image_tmp.shape

        # Affichage taille image dans le terminal
        self.get_logger().info(f"Image size: {width} x {height} | Channels: {channels}")

        # cv2.imshow("image raw 2",image_brut)

        height, width, channels = image_tmp.shape
        #self.get_logger().info(f"Image Size: {width}x{height}, Channels: {channels}") # faut set la cam à sa résolution max

        gray_image = cv2.cvtColor(image_brut, cv2.COLOR_BGR2GRAY)
        median_image = cv2.medianBlur(gray_image, 5)  # Application d'un filtre médian
        
        seuil =  150 # Seuil pour la binarisation
        _, binary_image = cv2.threshold(gray_image, seuil, 255, cv2.THRESH_BINARY)
        _, binary_image_median = cv2.threshold(median_image, seuil, 255, cv2.THRESH_BINARY)

        # cv2.imshow("Binary Image 2", binary_image)
        # cv2.imshow("Binary Image Median 2", binary_image_median)
        # cv2.waitKey(1)  

        seuil = 120  # Seuil pour la binarisation
        _, binary_image_median_bis = cv2.threshold(median_image, seuil, 255, cv2.THRESH_BINARY)

        alpha = 1.5  # contraste 
        beta = 0.5   # luminosité 

        image_contraste = cv2.convertScaleAbs(binary_image_median_bis, alpha=alpha, beta=beta)
        # cv2.imshow("Image contratste 2", image_contraste)

        cv2.waitKey(1)  # rafraichir  les fenêtres 

        #cv_image = cv2.GaussianBlur(binary_image_median, (15, 15), 0)
        #cv_image = binary_image_median
        #cv_image = image_contraste
        cv_image = image_brut


        h, w = cv_image.shape[:2]


        self.camera_matrix = np.array([   # Realsense d405 matrice de calibration pour projeter un point 3d en 2d (matrice de calibration intrinsèque)
                [w, 0, w/2],
                [0, h, h/2],
                [0, 0, 1]
        ])

        self.dist_coeffs = np.zeros((5, 1), dtype=np.float32)

        
        aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_1000) #dictionnaire AruCo
        ####aruco_params = cv2.aruco.DetectorParameters_create()
        aruco_params = cv2.aruco.DetectorParameters()


        # detection des  ArUco
        ####corners, ids, _ = cv2.aruco.detectMarkers(cv_image, aruco_dict, parameters=aruco_params)
        detector = cv2.aruco.ArucoDetector(aruco_dict, aruco_params)
        corners, ids, rejected = detector.detectMarkers(cv_image)

        
        if ids is not None:
            num_markers = len(ids)  # Compter le nombre de marqueurs détectés
            # self.get_logger().info(f"Nombre de marqueurs détectés : {num_markers}")
        else:
            num_markers = 0
            # self.get_logger().info("Aucun marqueur détecté")

        depth_text = "Marqueurs non detectes"
        r1_text = "Rotation 1 non connue"
        r2_text = "Rotation 2 non connue"
        r3_text = "Rotation 3 non connue"
        # allow = 0.0

        if corners and ids is not None:
            all_tvecs = [] # position 3d des marqueurss
            for i, marker_corners in enumerate(corners):

                # rvec c'est la rotation des marqueurs, et tvec sa position 
                ### rvec, tvec, _ = cv2.aruco.estimatePoseSingleMarkers(marker_corners, 0.043, self.camera_matrix, self.dist_coeffs) #0.043 étant la taille des marquerus

                success, rvec, tvec = cv2.solvePnP(
                self.marker_points,
                marker_corners[0],
                self.camera_matrix,
                self.dist_coeffs,
                flags=cv2.SOLVEPNP_IPPE_SQUARE
                )

                # Affichage
                marker_id = ids[i][0]
                ### position = tvec[0][0]
                position = tvec[:, 0]
                rotation = rvec[0][0]

                # rot_matrix, _ = cv2.Rodrigues(rvec[0]) # matrice de rotation

                # roll = np.arctan2(rot_matrix[1][0], rot_matrix[0][0])
                # pitch = np.arctan2(rot_matrix[2][1], rot_matrix[2][2])
                # yaw = np.arctan2(-rot_matrix[2][0], np.sqrt(rot_matrix[2][1]**2 + rot_matrix[2][2]**2))

                # roll_deg = np.degrees(roll)
                # pitch_deg = self.normalize_angle(np.degrees(pitch))
                # yaw_deg = np.degrees(yaw)



                # rotation_x_deg = self.normalize_angle(np.degrees(rotation[0]))
                # rotation_z_deg = np.degrees(rotation[1])
                # rotation_y_deg = np.degrees(rotation[2])



                rot_matrix, _ = cv2.Rodrigues(rvec)

                roll = np.arctan2(rot_matrix[1][0], rot_matrix[0][0])
                pitch = np.arctan2(rot_matrix[2][1], rot_matrix[2][2])
                yaw = np.arctan2(-rot_matrix[2][0],np.sqrt(rot_matrix[2][1]**2 + rot_matrix[2][2]**2))

                roll_deg = np.degrees(roll)
                pitch_deg = self.normalize_angle(np.degrees(pitch))
                yaw_deg = np.degrees(yaw)

                

                # self.get_logger().info(f"Rotation (rvec): {rotation_x_deg:.4f}, {rotation_z_deg:.4f}, {rotation_y_deg:.4f}")

                # self.get_logger().info(f"Rotation: {rotation}")
                # self.get_logger().info(f"Marker ID: {marker_id}, Position: {position}, Depth (z): {position[2]:.4f}m")

                #cv2.aruco.drawDetectedMarkers(cv_image, [marker_corners], ids[i]) # on dessine les cadres
                cv2.aruco.drawDetectedMarkers(image_tmp, [marker_corners], ids[i]) # on dessine les cadres

                #self.draw_axis(cv_image, self.camera_matrix, self.dist_coeffs, rvec[0], tvec[0]) # les axes
                ### self.draw_axis(image_tmp, self.camera_matrix, self.dist_coeffs, rvec[0], tvec[0]) # les axes
                self.draw_axis(image_tmp, self.camera_matrix, self.dist_coeffs, rvec, tvec)


                all_tvecs.append(position) # on ajoute levecteur de translation pour le calcul du centre


            # Calculer le centre 
            if all_tvecs:
                center = np.mean(all_tvecs, axis=0) # on calcule la moyenne avec np.mean
                depth_text = f"Depth: {center[2]:.4f}m" # on affiche la profondeur


                r1_text = f"roll : {roll_deg:.4f}"
                r2_text = f"pitch : {pitch_deg:.4f}"
                r3_text = f"yaw : {yaw_deg:.4f}"
                # allow = 1.0

                # r1_text = f"rotation X : {rotation_x_deg:.4f}"
                # r2_text = f"rotation Z : {rotation_z_deg:.4f}"
                # r3_text = f"rotation Y: {rotation_y_deg:.4f}"


                data_msg = Float32MultiArray() # on stock pour envoyer au robot
                #data_msg.data = [center[0], center[1], center[2]]
                #self.data_publisher.publish(data_msg)

                # Projeter le centre dans l'image 2d
                # voir si il est pertineanr de mettre des coeffs de distorsiin  non nuls
                center_imgpts, _ = cv2.projectPoints(np.array([center]), np.zeros((3, 1)), np.zeros((3, 1)), self.camera_matrix, self.dist_coeffs)
                center_img = tuple(center_imgpts[0][0].astype(int))

                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2]]

                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], roll_deg, yaw_deg, pitch_deg]

                data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], pitch_deg, roll_deg, yaw_deg]

                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], roll_deg, yaw_deg, pitch_deg,allow]
                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], rotation_x_deg, rotation_z_deg, rotation_y_deg]
                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], roll, pitch, yaw]
                #data_msg.data = [center_img[0].astype(float), center_img[1].astype(float), center[2], roll_deg, pitch_deg, yaw_deg]

                self.data_publisher.publish(data_msg)

                # if (422 < center_img[0] < 426) and (238 < center_img[1] < 242) and (0.0805 < center[2] < 0.081) and (-1.0 < roll_deg < 1.0) and (-1.0 < yaw_deg < 1.0) and (-1.0 < pitch_deg < 1.0):
                #     cv2.putText(cv_image, "=> Bride bien localisee !!!",(10,450),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
                #     cv2.putText(image_tmp, "=> Bride bien localisee !!!",(10,450),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)

                #     cv2.putText(cv_image, "arretez le noeud du robot et enlever les arucos",(10,470),cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                #     cv2.putText(image_tmp, "arretez le noeud du robot et enlever les arucos",(10,470),cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

                

                # Dessiner le point central
                #cv2.circle(cv_image, center_img, 5, (0, 255, 255), -1)
                cv2.circle(image_tmp, center_img, 5, (0, 255, 255), -1)
                cv2.circle(image_tmp, (320,240), 5, (0, 0, 255), -1)

                #cv2.putText(cv_image, f"Center: ({center_img[0]}, {center_img[1]})",(center_img[0] + 10, center_img[1] - 10),cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
                cv2.putText(image_tmp, f"Center: ({center_img[0]}, {center_img[1]})",(center_img[0] + 10, center_img[1] - 10),cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

        else :
            data_msg = Float32MultiArray() # on stock pour envoyer au robot
            data_msg.data = [-1.0, -1.0, -1.0, 0.0, 0.0, 0.0]
            print("data = \n",data_msg.data)
            self.data_publisher.publish(data_msg)
        # affichage de la profondeur

        
        # cv2.putText(cv_image, depth_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        # cv2.putText(cv_image, r1_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        # cv2.putText(cv_image, r2_text, (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        # cv2.putText(cv_image, r3_text, (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        cv2.putText(image_tmp, depth_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        cv2.putText(image_tmp, r1_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        cv2.putText(image_tmp, r2_text, (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        cv2.putText(image_tmp, r3_text, (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)

        
        #utile ou pas ?
        # cv_image_color = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2BGR)  # Conversion en couleur
        # ros_image = self.bridge.cv2_to_imgmsg(cv_image_color, encoding='bgr8')
        #self.image_publisher.publish(ros_image)

        # Afficher l'image avec les marqueurs détectés
        # peut être ajouter un affichage en couleur aussi
        # cv2.imshow("ArUco Marker Detection raw", cv_image)
        cv2.imshow("ArUco Marker Detection", image_tmp)
        cv2.waitKey(1)

    def draw_axis(self, img, camera_matrix, dist_coeffs, rvec, tvec, length=0.03):
        """ Dessine les axes X, Y, Z """
        # Définir les points 3D des axes (dans le référentiel de la caméra)
        axis = np.float32([
            [length, 0, 0],  # X
            [0, length, 0],  # Y
            [0, 0, -length],  # Z
            [0, 0, 0]        # Origine
        ]).reshape(-1, 3) # Peut être inutule ici

        # Projetion des pnts 3D sur l'image 2D
        imgpts, _ = cv2.projectPoints(axis, rvec, tvec, camera_matrix, dist_coeffs)

        # Origine des axes
        origin = tuple(imgpts[3].ravel().astype(int))

        # desinn des axes
        cv2.line(img, origin, tuple(imgpts[0].ravel().astype(int)), (0, 0, 255), 2)  # X en rouge
        cv2.line(img, origin, tuple(imgpts[1].ravel().astype(int)), (0, 255, 0), 2)  # Y en vert
        cv2.line(img, origin, tuple(imgpts[2].ravel().astype(int)), (255, 0, 0), 2)  # Z en bleu

        # Noms des axes
        cv2.putText(img, 'X', tuple(imgpts[0].ravel().astype(int)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
        cv2.putText(img, 'Y', tuple(imgpts[1].ravel().astype(int)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        cv2.putText(img, 'Z', tuple(imgpts[2].ravel().astype(int)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

def main(args=None):
    rclpy.init(args=args)
    node = ArucoDetector()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
