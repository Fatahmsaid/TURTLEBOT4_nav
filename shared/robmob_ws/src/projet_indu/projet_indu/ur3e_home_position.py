#!/usr/bin/env python3
import signal
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import subprocess
import re
import sys
import math
import os


class JointTrajectoryPublisher(Node):
    def __init__(self):
        super().__init__('joint_trajectory_publisher')


        if len(sys.argv) > 1:
            choix = sys.argv[1]  # Le premier argument après le script
            self.get_logger().info(f"Choix reçu: {choix}")

            try:
                choix_int = int(choix)  # Tente de convertir en entier
            except ValueError:
                self.get_logger().error("Le choix doit être un ENTIER !!!\nTapez : ros2 run projet_indu ur3e_home_position <choix>\n'choix' : 1, 2, 3, 4, 5, 6 ou 7")
                exit(0)


        else:
            choix = None
            self.get_logger().error("Aucun choix fourni.\n Tapez : ros2 run projet_indu ur3e_home_position <choix>\n 'choix' : 1, 2, 3, 4, 5, 6 ou 7")
            exit(0)
            rclpy.shutdown()

        if choix == '7':
            self.get_logger().info("You have chosen the robot's current position....")
            self.switch_to_forward_position_controller()
            self.get_clock().sleep_for(rclpy.duration.Duration(seconds=5))  # Attente de 3 secondes
            self.get_logger().info("It's done...")

        else :
        
        # Exécuter la commande pour changer de contrôleur
            self.switch_controllers()

        # Créer un éditeur pour publier des messages JointTrajectory
            self.publisher_ = self.create_publisher(JointTrajectory, '/joint_trajectory_controller/joint_trajectory', 10)
        
        # Créer un message JointTrajectory
            self.msg = JointTrajectory()
            self.msg.joint_names = [
            'shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint', 
            'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint'
            ]
        
        # Créer un point de trajectoire avec les positions et le temps
            point = JointTrajectoryPoint()


        
        # Traiter le choix 
            if choix == '1':
                self.get_logger().info("Option 1 sélectionnée.")
                point.positions = [-1.57, -1.57, -1.57, 0.0, 1.57, 0.0]
            elif choix == '2':
                self.get_logger().info("Option 2 sélectionnée.")
                point.positions = [0.0, -1.57, -1.57, 0.0, 1.57, 0.0]
            elif choix == '3':
                self.get_logger().info("Option 3 sélectionnée.")
                point.positions = [1.57, -1.57, -1.57, 0.0, 1.57, 0.0]
            elif choix == '4':
                self.get_logger().info("Option 4 sélectionnée.")
                point.positions = [3.14, -1.57, -1.57, 0.0, 1.57, 0.0]
            elif choix == '5':
                self.get_logger().info("Option 5 sélectionnée.")
                point.positions = [0.0, -1.57, 0.0, -1.57, 0.0, 0.0]


            elif choix == '6':      
                self.get_logger().info("Option 6 sélectionnée.")
    
        # Boucle pour redemander les angles si l'entrée est invalide
                while True:
                    try:
                        angles_input = input("Veuillez entrer les angles des 6 joints pour l'option 6 en degrés (séparés par des espaces) : ")
                            # Convertir les valeurs en une liste de float
                        angles_list_deg = [float(angle) for angle in angles_input.split()]
        
                        # Vérifier que l'utilisateur a entré exactement 6 angles
                        if len(angles_list_deg) != 6:
                            self.get_logger().error("Vous devez entrer exactement 6 angles.")
                            continue  # Recommencer la boucle si le nombre d'angles est incorrect
                        else:
                            # Convertir les angles de degrés en radians
                            point.positions = [math.radians(angle) for angle in angles_list_deg]  # Conversion en radians
                            self.get_logger().info(f"Angles saisis en degrés : {angles_list_deg}")
                            self.get_logger().info(f"Angles convertis en radians : {point.positions}")
                            break  # Sortir de la boucle une fois que la saisie est valide
        
                    except ValueError:
                        self.get_logger().error("Entrée invalide. Veuillez entrer des nombres valides séparés par des espaces.")



            point.time_from_start.sec = 10  # Temps en secondes
            point.time_from_start.nanosec = 0  # Pas de nanosecondes
        
            # Ajouter le point à la trajectoire
            self.msg.points.append(point)
        
            # Afficher les points de position avant la publication
            self.get_logger().info("Publishing JointTrajectory message with positions:")
            for i, position in enumerate(point.positions):
                self.get_logger().info(f"Joint {self.msg.joint_names[i]} position: {position}")
        
            # Publier le message sur le topic /joint_trajectory_controller/joint_trajectory
            self.publisher_.publish(self.msg)
            self.get_logger().info("Publishing JointTrajectory message once.")
        
            # Attendre 3 secondes
            self.get_logger().info("Waiting 12 seconds before switching controllers...")
            self.get_clock().sleep_for(rclpy.duration.Duration(seconds=12))  # Attente de 3 secondes
        
            # Exécuter la commande pour changer les contrôleurs après 3 secondes
            self.switch_to_forward_position_controller()

            self.get_logger().info("It's done...")
        


        # Afficher les contrôleurs actifs
        #self.get_active_controllers()
        # Terminer proprement le programme        

    def switch_controllers(self):
        # Vérifier quel contrôleur est actuellement actif
        active_controllers = self.get_active_controllers()

        if "scaled_joint_trajectory_controller" in active_controllers:
            # Si "scaled_joint_trajectory_controller" est actif
            self.get_logger().info("Deactivating 'scaled_joint_trajectory_controller' and activating 'joint_trajectory_controller'...")
            subprocess.run(['ros2', 'control', 'switch_controllers', '--deactivate', 'scaled_joint_trajectory_controller', '--activate', 'joint_trajectory_controller'], check=True)
            self.get_logger().info("Controllers switched successfully (joint_trajectory_controller).")
        else:
            # Si ce n'est pas le cas, on fait une autre commande
            self.get_logger().info("Deactivating 'forward_position_controller' and activating 'joint_trajectory_controller'...")
            subprocess.run(['ros2', 'control', 'switch_controllers', '--deactivate', 'forward_position_controller', '--activate', 'joint_trajectory_controller'], check=True)
            self.get_logger().info("Controllers switched successfully (forward_position_controller).")

    def switch_to_forward_position_controller(self):
        active_controllers = self.get_active_controllers()
        if "scaled_joint_trajectory_controller" in active_controllers:
            # Si "scaled_joint_trajectory_controller" est actif
            self.get_logger().info("Deactivating 'scaled_joint_trajectory_controller' and 'forward_position_controller'...")
            subprocess.run(['ros2', 'control', 'switch_controllers', '--deactivate', 'scaled_joint_trajectory_controller', '--activate', 'forward_position_controller'], check=True)
            self.get_logger().info("Controllers switched successfully (forward_position_controller).")
        else:
            # Si ce n'est pas le cas, on fait une autre commande
            self.get_logger().info("Deactivating 'joint_trajectory_controller' and activating 'forward_position_controller'...")
            subprocess.run(['ros2', 'control', 'switch_controllers', '--deactivate', 'joint_trajectory_controller', '--activate', 'forward_position_controller'], check=True)
            self.get_logger().info("Controllers switched successfully (forward_position_controller).")
    def get_active_controllers(self):
        try:
            # Exécuter la commande ros2 control list_controllers
            result = subprocess.run(
                ['ros2', 'control', 'list_controllers'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True,
                text=True
            )

            # Supprimer les codes de couleurs ANSI de la sortie
            clean_output = re.sub(r'\x1b\[[0-9;]*m', '', result.stdout)
            
            # Convertir la sortie nettoyée en une liste de mots sans espaces
            words_list = clean_output.split()
            
            # Liste des contrôleurs actifs
            active_controllers = []
            
            # Parcourir la liste et chercher le mot "active"
            for i in range(2, len(words_list)):  # On commence à 2 pour s'assurer qu'on ait les éléments précédents
                if words_list[i] == "active":
                    active_controllers.append(words_list[i - 2])  # Ajouter le contrôleur actif (deux éléments avant "active")
            
            if active_controllers:
                self.get_logger().info(f"Active controllers: {', '.join(active_controllers)}")
            else:
                self.get_logger().info("No active controllers found.")
            
            return active_controllers
        
        except subprocess.CalledProcessError as e:
            self.get_logger().error(f"Failed to list controllers: {e}")
            return []
        except Exception as e:
            self.get_logger().error(f"An error occurred: {e}")
            return []

def main(args=None):
    rclpy.init(args=args)
    joint_trajectory_publisher = JointTrajectoryPublisher()

    # Publier une seule fois et arrêter
    rclpy.shutdown()

if __name__ == '__main__':
    main()
