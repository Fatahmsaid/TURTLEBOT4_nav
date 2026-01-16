
# - Récupère la carte SLAM (/map)
# - Récupère la position actuelle du robot (/odom)
# - Applique un algorithme A* codé "maison"
# - Publie le chemin sous forme de nav_msgs/Path


import rclpy
from rclpy.node import Node

import numpy as np            
import math                   
import heapq                  # Pour la file de priorité (A*)

from nav_msgs.msg import OccupancyGrid, Path, Odometry
from geometry_msgs.msg import PoseStamped

from tf2_ros import Buffer, TransformListener
from tf2_geometry_msgs import PoseStamped

import time



class ResolPath(Node):

    def __init__(self):
        super().__init__('resol_path')

        # Abonnement à la carte générée par slam-toolbox
        self.create_subscription(OccupancyGrid,'/map',self.map_callback,10)

        # Abonnement à l'odométrie du robot (position actuelle)
        # self.create_subscription(Odometry,'/odom',self.odom_callback,10)

        # Abonnement à la position souhaité du robot (goal)
        self.create_subscription(PoseStamped, '/move_base_simple/goal', self.goal_callback, 10)




        # Publication du chemin calculé par A*
        self.path_pub = self.create_publisher(Path,'/a_star_path',10)

        # Publication de la carte avec obstacles agrandis
        self.inflated_obstacles = self.create_publisher(OccupancyGrid,'/inflated_obstacles',10)





        self.map = None                 # Carte sous forme de matrice 2D
        self.map_info = None            # Infos de la carte (résolution, origine)
        self.robot_pose = None          # Position actuelle du robot (x, y)
        self.path_computed = False      # Pour éviter de recalculer en boucle




        # Position d'arrivée en coordonnées map (mètres)
        self.goal_world = None

        # Buffer pour stcojer les transformations TF
        self.tf_buffer = Buffer()
        # Remplir le buffer ci-dessus
        self.tf_listener = TransformListener(self.tf_buffer, self)



        self.get_logger().info("Node resol_path lancé")


    def update_robot_pose_from_tf(self):
        try:
            transform = self.tf_buffer.lookup_transform( # récupérer la transformation entre deux repères
                'map',        # cible
                'base_link',  # source
                rclpy.time.Time()
            )

            x = transform.transform.translation.x
            y = transform.transform.translation.y
            self.robot_pose = (x, y)

        except Exception as e:
            self.get_logger().warn(f"TF map->base_link indisponible: {e}")
            self.robot_pose = None


    # CALLBACK CARTE : /map
    def map_callback(self, msg):

        # On ne stocke la carte qu'une seule fois
        # if self.map is None:
        #     self.map_info = msg.info

        #     # Conversion du tableau 1D en matrice 2D (hauteur x largeur)
        #     self.map = np.array(msg.data).reshape(msg.info.height,msg.info.width)

        #     self.get_logger().info("Carte reçue")

        self.map_info = msg.info
        self.map = np.array(msg.data).reshape(msg.info.height,msg.info.width)



    # # CALLBACK ODOMÉTRIE : /odom
    # def odom_callback(self, msg):

    #     # Récupération de la position actuelle du robot
    #     self.robot_pose = (msg.pose.pose.position.x,msg.pose.pose.position.y)



    # CALLBACK GOAL : /move_base_simple/goal
    def goal_callback(self, msg):

        # Extraire la position selon le type de message reçu
        x = y = None
        # Odometry: msg.pose.pose.position
        if hasattr(msg, 'pose') and hasattr(msg.pose, 'pose') and hasattr(msg.pose.pose, 'position'):
            x = msg.pose.pose.position.x
            y = msg.pose.pose.position.y
        # PoseStamped: msg.pose.position
        elif hasattr(msg, 'pose') and hasattr(msg.pose, 'position'):
            x = msg.pose.position.x
            y = msg.pose.position.y
        # Pose: msg.position
        elif hasattr(msg, 'position'):
            x = msg.position.x
            y = msg.position.y
        else:
            self.get_logger().warning("Format du message goal non reconnu")
            return

        new_goal = (x, y)

        # Ne recalculer que si le goal a réellement changé (tolérance)
        EPS = 1e-3
        if self.goal_world is not None:
            dx = new_goal[0] - self.goal_world[0]
            dy = new_goal[1] - self.goal_world[1]
            if abs(dx) < EPS and abs(dy) < EPS:
                self.get_logger().info(f"Goal identique : {new_goal}, pas de recalcul")
                return

        # Goal modifié -> mettre à jour et autoriser recalcul
        self.goal_world = new_goal
        self.path_computed = False

        # Lancer A* si la carte et la position du robot sont disponibles
        if self.map is not None and self.robot_pose is not None:
            self.compute_and_publish_path()




    # CONVERSIONS MONDE (metres) <-> GRILLE (pixels)
    def world_to_map(self, x, y):

        mx = int((x - self.map_info.origin.position.x ) / self.map_info.resolution) # car exprimé dans le remère odom et non pas le repère map
        my = int((y - self.map_info.origin.position.y ) / self.map_info.resolution)


        return (mx, my)

    def map_to_world(self, mx, my):

        x = mx * self.map_info.resolution + self.map_info.origin.position.x 
        y = my * self.map_info.resolution + self.map_info.origin.position.y


        return (x, y)
    


    # TEST CELLULE LIBRE
    def is_free(self, x, y):

        # Hors limites de la carte
        if x < 0 or y < 0 or x >= self.map_info.width or y >= self.map_info.height:
            return False

        # Valeurs OccupancyGrid :
        #  0  -> libre
        # 100 -> obstacle
        # -1  -> inconnu

        # Valeurs avec .pgm et open CV
        # [0, 205, 254]
        #  0  -> libre
        # 254 -> obstacle
        # 205  -> inconnu

        return self.map[y][x] >= 0 and self.map[y][x] < 95

    # # ALGORITHME A* - 4 connecté 
    # def astar(self, start, goal):
    #     """
    #     Implémentation simple de l'algorithme A*
    #     """

    #     # File de priorité des nœuds à explorer
    #     open_set = []
    #     heapq.heappush(open_set, (0, start))

    #     # Pour reconstruire le chemin
    #     came_from = {}

    #     # Coût réel depuis le départ
    #     g_cost = {start: 0}

    #     while open_set:
    #         _, current = heapq.heappop(open_set)

    #         # Objectif atteint → reconstruction du chemin
    #         if current == goal:
    #             path = []
    #             while current in came_from:
    #                 path.append(current)
    #                 current = came_from[current]
    #             path.append(start)
    #             return path[::-1]

    #         # Voisinage 4-connecté
    #         for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
    #             nx, ny = current[0] + dx, current[1] + dy
    #             neighbor = (nx, ny)

    #             # Ignore obstacles et cellules invalides
    #             if not self.is_free(nx, ny):
    #                 continue

    #             # Coût pour atteindre ce voisin
    #             new_cost = g_cost[current] + 1

    #             if neighbor not in g_cost or new_cost < g_cost[neighbor]:
    #                 g_cost[neighbor] = new_cost

    #                 # Heuristique : distance euclidienne
    #                 h = math.dist(neighbor, goal)
    #                 f = new_cost + h

    #                 heapq.heappush(open_set, (f, neighbor))
    #                 came_from[neighbor] = current

    #     # Aucun chemin trouvé
    #     return None
    

    # ALGORITHME A* - 8 connecté 
    def astar(self, start, goal):


        # File de priorité (f_cost, cellule)
        open_set = []
        heapq.heappush(open_set, (0.0, start))

        # Dict pour renstruire le chemin depuis le début
        came_from = {}

        # Dict pour stocker le coût réel depuis le départ
        g_cost = {start: 0.0}

        # Voisins 8-connectés : tuple (dx, dy, coût)
        neighbors = [
            (1, 0, 1.0), (-1, 0, 1.0),
            (0, 1, 1.0), (0, -1, 1.0),
            (1, 1, math.sqrt(2)), (-1, 1, math.sqrt(2)),
            (1, -1, math.sqrt(2)), (-1, -1, math.sqrt(2))
        ]

        while open_set:
            _, current = heapq.heappop(open_set)

            # Objectif atteint -> reconstruction du chemin
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[::-1]
            
            # Exploration des voisins
            for dx, dy, cost in neighbors:
                nx = current[0] + dx
                ny = current[1] + dy
                neighbor = (nx, ny)

                # Cellule valide et libre
                if not self.is_free(nx, ny):
                    continue

                # Interdire le passage en diagonale si obstacle adjacent
                if abs(dx) == 1 and abs(dy) == 1:
                    if not self.is_free(current[0] + dx, current[1]) or \
                    not self.is_free(current[0], current[1] + dy):
                        continue

                # Nouveau coût réel
                new_cost = g_cost[current] + cost

                # Si nouvelle route plus courte -> mise à jour
                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost

                    # Heuristique (distance euclidienne)
                    h = math.dist(neighbor, goal)
                    f = new_cost + h

                    heapq.heappush(open_set, (f, neighbor))
                    came_from[neighbor] = current


        return None






    # CALCUL ET PUBLICATION DU CHEMIN
    def compute_and_publish_path(self):


        # Mettre à jour la position actuelle du robot via TF de /odom à map
        self.update_robot_pose_from_tf()

        # S'assurer que la position du robot est connue
        if self.robot_pose is None:
            self.get_logger().warning("Position du robot inconnue, impossible de calculer le chemin")
            return

        # S'assurer qu'un goal a été reçu
        if self.goal_world is None:
            self.get_logger().warning("Aucun goal reçu, impossible de calculer le chemin")
            return


        start = self.world_to_map(*self.robot_pose) # l'étoile décompose le tuple

        #start = (start1[0] + 39, start1[1] + 11) # ajustement ***

        goal = self.world_to_map(*self.goal_world)



        # Vérifier que start et goal sont valides et libres
        if not self.is_free(*start):
              self.get_logger().warning(f"Start invalide ou occupé: {start}")
              return
        if not self.is_free(*goal):
            self.get_logger().warning(f"Goal invalide ou occupé: {goal}")
            return

        self.get_logger().info(f"Start (map) : {start}")
        self.get_logger().info(f"Goal  (map) : {goal}")

        # Calcul du chemin A*
        path_cells = self.astar(start, goal)

        if path_cells is None:
            self.get_logger().warning("Aucun chemin trouvé")
            return

        # Construction du message Path
        path_msg = Path()
        path_msg.header.frame_id = "map"
        path_msg.header.stamp = self.get_clock().now().to_msg()

        for mx, my in path_cells:
            pose = PoseStamped()
            pose.header.frame_id = "map"

            # Conversion grille -> monde pour RViz
            pose.pose.position.x, pose.pose.position.y = self.map_to_world(mx, my)

            pose.pose.orientation.w = 1.0
            path_msg.poses.append(pose)

        # Publication du chemin
        self.path_pub.publish(path_msg)
        self.path_computed = True

        self.get_logger().info("Chemin A* publié")






def main():
    rclpy.init()
    node = ResolPath()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()






# robot simulé dans gazebo
# ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# robot réel dans gazebo
# ros2 launch turtlebot3_bringup robot.launch.py

# ros2 topic list 

# Rviz avec SLAM_toolbox ou peut etre une autre commande
# ros2 launch slam_setup_tutorial start_slam_toolbox.launch.py
# rviz2 -d ~/robmob_ws/slam_toolbox_rviz_config.rviz





# Rviz avec Cartographer
# ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True

# Lancer notre nœud de résolution de chemin
# ros2 run my_teleop_joy resol_path


# slam-toolbox -> /map (OccupancyGrid) -> A* node (+ augmentation des obstacles) -> /a_star_path (nav_msgs/Path) -> RViz

# Données importantes : 
# resolution        → taille cellule (m/cellule)
# width / height    → taille grille
# origin.position   → origine carte (monde)
# data[]            → valeurs (-1 : inconnu, 0 : libre, 100 : obstacle)





# x. Afficher chemin sur rviz : Add → Path, Topic : /a_star_path, Color : rouge, Line width : 0.05

# y. Fournir start / goal via RViz  : Cliquer deux points dans RViz (Pose Estimate + Goal), Créer deux topics /start /goal ==
# à creuser



# Debug A* : 

    # Ajouter une cost map : 
        # ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True
        # /global_costmap/costmap

    # voir la position actuelle du robot : 
        # ros2 topic echo /odom --field pose.pose.position.x

    # Publish Point (Position) dans la gui Rviz : 
        # ros2 topic echo /clickedoint
    # 2D Goal Pose (Position + Orientation) dans la gui Rviz : 
        # ros2 topic echo /move_base_simple/goal
    # 2D Pose Estimate (Position + Orientation + Covariance) dans la gui Rviz : 
        # ros2 topic echo /initialpose


    # Piloter turtlebot3 avec le key board 
        # ros2 run turtlebot3_teleop teleop_keyboard


    # voir les tf
        # ros2 run tf2_tools view_frames.py



# Envoie le robot à une position donnée (x, y, theta) en mètre et radian
# ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
# ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True autostart:=True
# ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True












######### Comparer avec les résultats A* par défaut : 

# robot simulé dans gazebo
# ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# robot réel dans gazebo
# ros2 launch turtlebot3_bringup robot.launch.py

# ros2 topic list 

# Rviz avec toolbox
# ros2 launch turtlebot3_slam turtlebot3_slam.launch.py

# Lancr NAV2 en mode SLAM
# ros2 launch turtlebot3_navigation2 navigation2.launch.py slam:=True

# Vérifier que A* est bien utitisé
# turtlebot3_navigation2/param/nav2_params.yaml


# Envoyer une destination depuis le bouton NAV2 our depuis le terminal
# ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose \
# "{pose: {header: {frame_id: 'map'}, pose: {position: {x: 1.5, y: 0.0}, orientation: {w: 1.0}}}}"


# Sauvegarer la map
# ros2 run nav2_map_server map_saver_cli -f ~/map
#ros2 run nav2_map_server map_saver_cli -f ~/map_turtlebot3