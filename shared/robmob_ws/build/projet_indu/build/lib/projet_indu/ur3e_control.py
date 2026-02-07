#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from std_msgs.msg import Float32MultiArray
import time

class SimpleTwistPublisher(Node):
    def __init__(self):
        super().__init__('ur3e_control')

        self.publisher_ = self.create_publisher(TwistStamped, '/servo_node/delta_twist_cmds', 10)
        self.subscription = self.create_subscription(
            Float32MultiArray,
            '/donnee_image_1',
            self.image_callback,
            10
        )

        self.timer = self.create_timer(0.001, self.publish_twist)  
        self.latest_data = None  

        self.state = 1
        self.state_rot = 1   

        # Variables pour vérifier si x_1 est inférieur à 0 pendant plus de 2 secondes
        self.x_1_below_zero_start_time = None  # Temps de début
        self.waiting_time = 1.0  # Temps à attendre avant d'arrêter le robot (en secondes)

        self.get_logger().info("Le nœud est lancé")

    def image_callback(self, msg):
        """ Réception des données de la caméra sur /donnee_image_1 """

        if len(msg.data) >= 6:
            x_1, y_1, z_1, r_x,r_z,r_y= msg.data[:6]
            self.get_logger().info(f"\nDonnées reçues: x={x_1}, y={y_1}, z={z_1}, r_x={r_x}, r_z={r_z}, r_y={r_y}")
            self.latest_data = (x_1, y_1, z_1, r_x, r_z, r_y)
            self.allow = True
        else:
            self.get_logger().warn("\nLe message n'est pas bon : manque des éléments")
            self.allow = False

    def publish_twist(self):
        """Publication des vitesses en fonction de l'état"""

        if self.latest_data is None:
            return 


        x_1, y_1, z_1, r_x, r_z, r_y = self.latest_data  

        if x_1 < 0: # si pas de aruco detecté : Cf code "image_aruco.py"
            if self.x_1_below_zero_start_time is None:
                # Enregistrer le moment où x_1 devient inférieur à 0
                self.x_1_below_zero_start_time = time.perf_counter()
            elif time.perf_counter() - self.x_1_below_zero_start_time >= self.waiting_time:
                # Si x_1 est inférieur à 0 pendant plus de 1 secondes, arrêter le robot
                self.get_logger().warn(f"Pas de detection pendant plus de  {self.waiting_time} secondes.")
                self.get_logger().warn("Arret du robot. Mettez les codes aruco dans le champ visuel pour que le code remmarche")
                self.stop_robot()
        else:
            # Si x_1 est supérieur ou égal à 0, réinitialiser le compteur de temps
            self.x_1_below_zero_start_time = None
            

            if (-1.0 <= r_y <= 1.0) and (-1.0<= r_x <= 1.0) and (-1.0 <= r_z <= 1.0) and (422 < x_1 < 426) and (238 < y_1 < 242) and (0.0805 < z_1 < 0.081) :
                self.stop_robot()
                self.get_logger().info("\033[32mBride localisée, arreter le noeud avant d'enlever les codes aruco.\033[0m")




            else : 
             
            
                twist_msg = TwistStamped()
                twist_msg.header.stamp = self.get_clock().now().to_msg()
                twist_msg.header.frame_id = "flange"



                ## début bloc 1
                if self.state_rot == 1:
                    if r_z <= -1.0:
                        twist_msg.twist.angular.x = -0.3
                    elif r_z >= 1.0:
                        twist_msg.twist.angular.x = 0.3
                    else:
                        twist_msg.twist.angular.x = 0.0

        
                    if r_y <= -1.0:
                        twist_msg.twist.angular.z = -0.3
                    elif r_y >= 1.0:
                        twist_msg.twist.angular.z = 0.3
                    else:
                        twist_msg.twist.angular.z = 0.0


                    if r_x <= -1.0:
                        twist_msg.twist.angular.y = -0.3
                    elif r_x >= 1.0:
                        twist_msg.twist.angular.y = 0.3
                    else:
                        twist_msg.twist.angular.y = 0.0

                    if -1.0 <= r_y <= 1.0 and -1.0<= r_x <= 1.0 and -1.0 <= r_z <= 1.0:
                        self.state_rot = 2
                        self.get_logger().info("Bloc 1 terminé, passage au bloc 2.")

        ## fin bloc 1





        # debut bloc 2

                if self.state_rot == 2:
                    if x_1 <= 350:
                        twist_msg.twist.linear.y = -0.15 
                    elif 350 <= x_1 < 400:
                        twist_msg.twist.linear.y = -0.05
                    elif 400 <= x_1 <= 422:
                        twist_msg.twist.linear.y = -0.015

                    elif 426 <= x_1 <= 448:
                        twist_msg.twist.linear.y = 0.015
                    elif 448 < x_1 <= 498:
                        twist_msg.twist.linear.y = 0.05
                    elif  x_1 > 498:
                        twist_msg.twist.linear.y = 0.15
              
                    else:
                        twist_msg.twist.linear.y = 0.0


        # Calcul de la vitesse linéaire en z en fonction de y_1 avec des paliers
                    if y_1 <= 170:
                        twist_msg.twist.linear.z = -0.15  
                    elif 170 < y_1 <= 210:
                        twist_msg.twist.linear.z = -0.05  
                    elif 210 < y_1 <= 238:
                        twist_msg.twist.linear.z = -0.015  

                    elif 242 <= y_1 <= 260:
                        twist_msg.twist.linear.z = 0.015  
                    elif 260 <= y_1 <= 300:
                        twist_msg.twist.linear.z = 0.05  
                    elif y_1 >= 300:
                        twist_msg.twist.linear.z = 0.15  

                    else:
                        twist_msg.twist.linear.z = 0.0  


                    if z_1 >= 0.15:
                        twist_msg.twist.linear.x = 0.2 

                    elif 0.15 > z_1 > 0.11: # 0.08 ou 0.065
                        twist_msg.twist.linear.x = 0.1

                    elif 0.11 >= z_1 > 0.081: # 0.081 ou 0.059
                        twist_msg.twist.linear.x = 0.015

                    elif 0.0805 > z_1 > 0.04:  # 0.0805 ou 0.056
                        twist_msg.twist.linear.x = -0.015

                    else:
                        twist_msg.twist.linear.x = 0.0

                    if (422 < x_1 < 426) and (238 < y_1 < 242) and (0.0805 < z_1 < 0.081):
                        self.state_rot = 1  # Réinitialisation pour recommencer le bloc 1
                        self.get_logger().info("Bloc 2 terminé, retour au bloc 1.")

            # fin bloc 2


                

            


                self.publisher_.publish(twist_msg)
                self.get_logger().info(f"\n\nPosition : x={x_1}, y={y_1}, z={z_1}, \n Rotation : r_x={r_x}, r_z={r_z}, r_y={r_y}")
                self.get_logger().info(f"\n\nOn publie TwistStamped: {twist_msg}")



    def stop_robot(self):
        """Arrêter le robot en publiant des vitesses nulles"""
        twist_msg = TwistStamped()
        twist_msg.header.stamp = self.get_clock().now().to_msg()
        twist_msg.header.frame_id = "flange"
        twist_msg.twist.linear.x = 0.0
        twist_msg.twist.linear.y = 0.0
        twist_msg.twist.linear.z = 0.0
        twist_msg.twist.angular.x = 0.0
        twist_msg.twist.angular.y = 0.0
        twist_msg.twist.angular.z = 0.0

        self.publisher_.publish(twist_msg)
        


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
