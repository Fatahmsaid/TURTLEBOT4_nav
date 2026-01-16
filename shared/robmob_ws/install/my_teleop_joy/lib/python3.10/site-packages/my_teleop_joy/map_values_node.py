# import rclpy
# from rclpy.node import Node
# from nav_msgs.msg import OccupancyGrid
# import numpy as np

# class MapValuesNode(Node):
#     def __init__(self):
#         super().__init__('map_values_node')

#         # Création du subscriber pour /map
#         self.subscription = self.create_subscription(OccupancyGrid,'/map',self.map_callback,10)
#         self.subscription  # éviter l'avertissement de variable inutilisée

#         self.get_logger().info("MapValuesNode démarré et en attente de /map ...")

#     def map_callback(self, msg: OccupancyGrid):
#         # Récupérer la data sous forme de liste
#         data = np.array(msg.data, dtype=int)

#         # Récupérer les valeurs uniques
#         valeurs_uniques = np.unique(data)

#         # Afficher les valeurs uniques
#         self.get_logger().info(f"Valeurs uniques dans la map : {valeurs_uniques}")

# def main(args=None):
#     rclpy.init(args=args)
#     node = MapValuesNode()
#     try:
#         rclpy.spin(node)
#     except KeyboardInterrupt:
#         pass
#     finally:
#         node.destroy_node()
#         rclpy.shutdown()

# if __name__ == '__main__':
#     main()





#!/usr/bin/env python3
"""
Ce script ROS 2 permet de :
- s'abonner au topic /global_costmap/costmap
- lire une costmap Nav2 (nav_msgs/OccupancyGrid)
- convertir cette costmap en image PNG
- sauvegarder l'image sur le disque

Usage typique :
- Debug
- Rapport
- Visualisation offline
"""

# ===== IMPORTS ROS 2 =====
import rclpy                          # Client library ROS 2 pour Python
from rclpy.node import Node           # Classe de base pour créer un node ROS 2

# Message utilisé par les costmaps Nav2
from nav_msgs.msg import OccupancyGrid

# ===== IMPORTS PYTHON CLASSIQUES =====
import numpy as np                    # Pour manipuler efficacement des tableaux
from PIL import Image                 # Pour créer et sauvegarder une image PNG


class CostmapSaver(Node):
    """
    Node ROS 2 qui écoute une costmap et la sauvegarde en image.
    """

    def __init__(self):
        # Initialisation du node avec un nom
        super().__init__('map_values_node')

        # Création d’un abonnement au topic /global_costmap/costmap
        # - OccupancyGrid : type du message
        # - callback : fonction appelée à chaque message reçu
        # - 10 : taille de la queue QoS
        self.subscription = self.create_subscription(
            OccupancyGrid,
            '/global_costmap/costmap',
            self.costmap_callback,
            10
        )

        # Variable pour s'assurer qu'on sauvegarde UNE SEULE fois
        self.saved = False

        self.get_logger().info('Costmap saver node started.')

    def costmap_callback(self, msg: OccupancyGrid):
        """
        Callback appelée à chaque réception d'une costmap.
        """

        # Si la costmap a déjà été sauvegardée, on ne fait rien
        if self.saved:
            return

        self.get_logger().info('Costmap reçue, conversion en image...')

        # ===== INFORMATIONS SUR LA COSTMAP =====

        # Largeur de la costmap (en cellules)
        width = msg.info.width

        # Hauteur de la costmap (en cellules)
        height = msg.info.height

        # Résolution (mètres par cellule)
        resolution = msg.info.resolution

        self.get_logger().info(
            f'Costmap size: {width} x {height}, resolution: {resolution} m/cell'
        )

        # ===== DONNÉES BRUTES =====

        # On convertit cette liste en tableau NumPy
        data = np.array(msg.data, dtype=np.int8)

        # On redimensionne en matrice 2D (hauteur x largeur)
        data = data.reshape((height, width))

        # ===== CONVERSION EN NIVEAUX DE GRIS =====
        # Mapping choisi :
        #   -1  (inconnu) -> 205 (gris moyen)
        #    0  (libre)   -> 254 (presque blanc)
        #  1..99 (valeurs intermédiaires) → interpolation
        #  100 (obstacle)-> 0   (noir)
        # On produit une image uint8 en mode 'L' (grayscale)

        arr = data.astype(np.int16)

        # Préparer tableau image
        img_arr = np.zeros_like(arr, dtype=np.uint8)

        # Masques
        unknown_mask = (arr == -1)
        known_mask = (arr >= 0)

        # Unknown
        img_arr[unknown_mask] = 205

        # Known values: interpolation linéaire entre 254 (free) et 0 (obstacle)
        if np.any(known_mask):
            known_vals = arr[known_mask].astype(np.float32)
            mapped = np.clip(np.round((100.0 - known_vals) * 254.0 / 100.0), 0, 254).astype(np.uint8)
            img_arr[known_mask] = mapped

        # Inverser verticalement pour correspondre à la convention image (optionnel)
        img_arr = np.flipud(img_arr)

        # Créer l'image PIL en niveaux de gris
        img = Image.fromarray(img_arr, mode='L')




    

        # # ===== SAUVEGARDE EN PNG =====

        # # Conversion du tableau NumPy en image PIL
        # img = Image.fromarray(image, mode='L')

        # Sauvegarde sur disque
        filename = 'global_costmap.png'
        img.save(filename)

        self.get_logger().info(f'Costmap sauvegardée dans {filename}')

        # On empêche toute sauvegarde future
        self.saved = True


def main(args=None):
    """
    Fonction principale ROS 2.
    """

    # Initialisation du système ROS 2
    rclpy.init(args=args)

    # Création du node
    node = CostmapSaver()

    # Boucle ROS : le node attend les messages
    rclpy.spin(node)

    # Nettoyage à la fermeture
    node.destroy_node()
    rclpy.shutdown()


# Point d'entrée du script
if __name__ == '__main__':
    main()
