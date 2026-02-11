
# - Récupère la carte SLAM (/map)
# - Récupère la position actuelle du robot (/odom)
# - Applique un algorithme A* codé "maison"
# - Publie le chemin sous forme de nav_msgs/Path

#### sur python l'interpreteur donne les types, et donc ralentis le code. Faut typer toutes les variables (int, float, str....)
#### 


from importlib.resources import path
import queue
from tracemalloc import start
from typing import Optional, Tuple

#from pyparsing import deque
from collections import deque
import rclpy
from rclpy.node import Node

import numpy as np            
import math                   
import heapq                  # Pour la file de priorité (A*)

from nav_msgs.msg import OccupancyGrid, Path, Odometry
from geometry_msgs.msg import PoseStamped


from tf2_ros import Buffer, TransformListener
from tf2_geometry_msgs import PoseStamped


from rclpy.qos import QoSProfile, QoSDurabilityPolicy, QoSReliabilityPolicy


qos = QoSProfile(depth=1)
qos.durability = QoSDurabilityPolicy.TRANSIENT_LOCAL
qos.reliability = QoSReliabilityPolicy.RELIABLE






class ResolPath(Node):

    def __init__(self):
        super().__init__('resol_path_inflated_partial')

        # Abonnement à la carte générée par slam-toolbox
        self.create_subscription(OccupancyGrid,'/map',self.map_callback,10)

        # Abonnement à l'odométrie du robot (position actuelle)
        # self.create_subscription(Odometry,'/odom',self.odom_callback,10)

        # Abonnement à la position souhaité du robot (goal)
        self.create_subscription(PoseStamped, '/move_base_simple/goal', self.goal_callback, 10) # queue courtes toujours par défaut à 1, pour pas cacher les problèmes de flux de données
        # le fait qaue ce soit à 1 aussi ....
        # c'est d'autant le as ici car on a une donnée que à chaque fois qu'on clique dans RViz, pas besoin de stocker les anciennes données



        # Publication du chemin calculé par A*
        self.path_pub = self.create_publisher(Path,'/a_star_path',10)

        # Publication de la carte avec obstacles agrandis
        #self.inflated_obstacles = self.create_publisher(OccupancyGrid,'/inflated_obstacles',10) # pareil ici, faut mettre à 1 

        self.inflated_obstacles = self.create_publisher(OccupancyGrid,'/inflated_obstacles',qos)






        self.raw_map = None          # carte SLAM brute
        self.map = None              # carte inflatée utilisée par A*
        self.map_info = None
        self.robot_pose = None          # Position actuelle du robot (x, y)
        self.path_computed = False      # Pour éviter de recalculer en boucle


        #self.robot_radius = 0.3     # m (robot + marge)
        self.robot_radius = 0.3    # m (robot + marge)

        self.seuil = 65


        # Position d'arrivée en coordonnées map (mètres)
        self.goal_world = None

        # Buffer pour stcojer les transformations TF
        self.tf_buffer = Buffer()
        # Remplir le buffer ci-dessus
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.initial_inflation_done: bool = False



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
            self.robot_pose = None # faut prendre ça en compte



    # CALLBACK CARTE : /map
    def map_callback(self, msg):
        self.map_info = msg.info
        self.raw_map = np.array(msg.data).reshape(msg.info.height, msg.info.width)

####################################################################################
        if not self.initial_inflation_done:
            self.map = self.inflate_map(self.raw_map)
            self.initial_inflation_done = True

            inflated_msg = OccupancyGrid()
            inflated_msg.header.frame_id = "map"
            inflated_msg.header.stamp = self.get_clock().now().to_msg()
            inflated_msg.info = self.map_info
            inflated_msg.data = self.map.flatten().tolist()

            self.inflated_obstacles.publish(inflated_msg)
            self.get_logger().info("Inflation initiale de la carte effectuée")
#################
        



    def inflate_map(self, grid):

        inflated = grid.copy()
        h, w = grid.shape

        inflation_cells = int(self.robot_radius / self.map_info.resolution)

        obstacle_cells = np.argwhere(grid >= self.seuil)

        for y, x in obstacle_cells:
            for dy in range(-inflation_cells, inflation_cells + 1):
                for dx in range(-inflation_cells, inflation_cells + 1):

                    nx = x + dx
                    ny = y + dy
                    if nx < 0 or ny < 0 or nx >= w or ny >= h:
                        continue

                    # inflation circulaire
                    if dx*dx + dy*dy <= inflation_cells*inflation_cells:
                        inflated[ny][nx] = 100

        return inflated




    # CALLBACK GOAL : /move_base_simple/goal
    def goal_callback(self, msg):

        x = msg.pose.position.x
        y = msg.pose.position.y


        new_goal = (x, y)

        # Ne recalculer que si le goal a réellement changé (tolérance)
        EPS = 1e-3
        if self.goal_world is not None:
            dx = new_goal[0] - self.goal_world[0]
            dy = new_goal[1] - self.goal_world[1]
            if abs(dx) < EPS and abs(dy) < EPS:
                self.get_logger().info(f"Goal identique : {new_goal}, pas de recalcul")
                #return

        # Goal modifié -> mettre à jour et autoriser recalcul
        self.goal_world = new_goal
        self.path_computed = False

        if self.raw_map is None or self.map_info is None:
            self.get_logger().warning("Carte SLAM non disponible")
            return
        
        self.map = self.inflate_map(self.raw_map)

        inflated_msg = OccupancyGrid()
        inflated_msg.header.frame_id = "map"
        inflated_msg.header.stamp = self.get_clock().now().to_msg()
        inflated_msg.info = self.map_info
        inflated_msg.data = self.map.flatten().tolist()

        self.inflated_obstacles.publish(inflated_msg)
        self.get_logger().info("Carte inflatée publiée")
    # ===============================
    # 7) Lancement du calcul A*
    # ===============================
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

        if self.map is None:
            return False

        if x < 0 or y < 0 or x >= self.map_info.width or y >= self.map_info.height:
            return False
        
        return self.map[y][x] >= 0 and self.map[y][x] < self.seuil
    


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
    



    def partial_astar(self, start: Tuple[int,int], goal: Tuple[int,int]) -> Optional[list]:
        open_set = []
        heapq.heappush(open_set, (0.0, start))
        came_from = {}
        g_cost = {start: 0.0}

        neighbors = [
            (1, 0, 1.0), (-1, 0, 1.0),
            (0, 1, 1.0), (0, -1, 1.0),
            (1, 1, math.sqrt(2)), (-1, 1, math.sqrt(2)),
            (1, -1, math.sqrt(2)), (-1, -1, math.sqrt(2))
        ]

        best_cell = start
        best_h = math.dist(start, goal)

        while open_set:
            _, current = heapq.heappop(open_set)

            # Objectif atteint
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[::-1]
            # Mettre à jour la cellule la plus proche du goal
            h_to_goal = math.dist(current, goal)
            if h_to_goal < best_h:
                best_h = h_to_goal
                best_cell = current

            # Exploration des voisins
            for dx, dy, cost in neighbors:
                nx = current[0] + dx
                ny = current[1] + dy
                neighbor = (nx, ny)

                if not self.is_free(nx, ny):
                    continue

                # Interdire le passage en diagonale si obstacle adjacent
                if abs(dx) == 1 and abs(dy) == 1:
                    if not self.is_free(current[0] + dx, current[1]) or not self.is_free(current[0], current[1] + dy):
                        continue

                new_cost = g_cost[current] + cost

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost
                    f = new_cost + math.dist(neighbor, goal)
                    heapq.heappush(open_set, (f, neighbor))
                    came_from[neighbor] = current
        # Si on arrive ici -> goal inaccessible
        self.get_logger().warn(f"Goal inaccessible, publication du chemin partiel jusqu'à {best_cell}")

        # Reconstruction du chemin partiel
        path = []
        current = best_cell
        while current in came_from:
            path.append(current)
            current = came_from[current]
        path.append(start)
        return path[::-2]

    

##########################################################################"

    
    def find_nearest_free(self, start: Tuple[int, int]) -> Optional[Tuple[int, int]]:
        """
        Cherche la cellule libre la plus proche avec un BFS
        """
        sx: int = start[0]
        sy: int = start[1]

        # Si déjà libre
        if self.is_free(sx, sy):
            return start

        visited = set()
        queue = deque()
        queue.append((sx, sy))
        visited.add((sx, sy))

        # 8 directions
        neighbors = [
            (1,0), (-1,0), (0,1), (0,-1),
            (1,1), (-1,1), (1,-1), (-1,-1)
        ]

        while queue:
            x, y = queue.popleft()

            for dx, dy in neighbors:
                nx: int = x + dx
                ny: int = y + dy

                if (nx, ny) in visited:
                    continue

                visited.add((nx, ny))

                if not (0 <= nx < self.map_info.width and 0 <= ny < self.map_info.height):
                    continue

                # PREMIÈRE cellule libre = solution
                if self.is_free(nx, ny):
                    self.get_logger().warn(
                        f"Start déplacé de {start} vers cellule libre {(nx, ny)}"
                    )
                    return (nx, ny)

                queue.append((nx, ny))

        return None


##########################################################################"




    # CALCUL ET PUBLICATION DU CHEMIN
    def compute_and_publish_path(self):

        if self.map is None:
            self.get_logger().warning("Carte inflatée non disponible")
            return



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
        goal = self.world_to_map(*self.goal_world)


##########################################################################"
        # CORRECTION DU START
        if not self.is_free(*start):
            new_start = self.find_nearest_free(start)

            if new_start is None:
                self.get_logger().error("Impossible de trouver une cellule libre proche du start")
                return

            start = new_start

######################################################################

        # Vérifier que start et goal sont valides et libres
        #if not self.is_free(*start):
          #    self.get_logger().warning(f"Start invalide ou occupé: {start}")
           #   return
        #if not self.is_free(*goal):
         #   self.get_logger().warning(f"Goal invalide ou occupé: {goal}")
          #  return
            
        # if not self.is_free(*goal):
        #     gx: int = goal[0]
        #     gy: int = goal[1]
        #     cell_value: int = int(self.map[gy][gx])
        	
        #     self.get_logger().warning(f"Goal invalide ou occupé: {goal} | valeur cellule = {cell_value}")
        #     return

        self.get_logger().info(f"Start (map) : {start}")
        self.get_logger().info(f"Goal  (map) : {goal}")

        # Calcul du chemin A*
        #path_cells = self.astar(start, goal)
        path_cells = self.partial_astar(start, goal)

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



# robot simulé dans gazebo
# ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Rviz avec Cartographer
# ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True use_rviz:=True

# Lancer notre nœud de résolution de chemin
# ros2 run my_teleop_joy resol_path


# slam-toolbox -> /map (OccupancyGrid) -> A* node (+ augmentation des obstacles) -> /a_star_path (nav_msgs/Path) -> RViz

# Données importantes : 
# resolution        -> taille cellule (m/cellule)
# width / height    -> taille grille
# origin.position   -> origine carte (monde)
# data[]            -> valeurs (-1 : inconnu, 0 : libre, 100 : obstacle)





# x. Afficher chemin sur rviz : Add -> Path, Topic : /a_star_path, Color : rouge, Line width : 0.05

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




# ros2 run nav2_map_server map_saver_cli \
#   -f ~/map_inflated \
#   --ros-args -p topic:=/inflated_obstacles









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
