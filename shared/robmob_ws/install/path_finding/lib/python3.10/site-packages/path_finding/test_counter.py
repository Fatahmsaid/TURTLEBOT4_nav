import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid

class MapAnalyzer(Node):
    def __init__(self):
        super().__init__('test_counter')

        # Stocker le dernier message de chaque topic
        self.last_map = None
        self.last_inflated = None

        self.create_subscription(OccupancyGrid, '/map', self.map_callback, 10)
        self.create_subscription(OccupancyGrid, '/inflated_obstacles', self.inflated_callback, 10)

    def map_callback(self, msg):
        self.last_map = msg

    def inflated_callback(self, msg):
        self.last_inflated = msg

    def count_map(self, seuil):
        if self.last_map:
            data = self.last_map.data
            count = sum(1 for v in data if v > seuil)
            print(f"[map] Cells > {seuil}: {count}")
        else:
            print("[map] Pas de donnée reçue encore.")

    def count_inflated(self, seuil):
        if self.last_inflated:
            data = self.last_inflated.data
            count = sum(1 for v in data if v > seuil)
            print(f"[inflated] Cells > {seuil}: {count}")
        else:
            print("[inflated] Pas de donnée reçue encore.")


def main():
    rclpy.init()
    node = MapAnalyzer()

    try:
        while rclpy.ok():
            # Vérifie les callbacks ROS en arrière-plan
            rclpy.spin_once(node, timeout_sec=0.1)

            # Demande à l'utilisateur
            cmd = input("Tape 1 pour /map, 2 pour /inflated_obstacles, q pour quitter : ").strip()
            if cmd == "1":
                try:
                    seuil = int(input("Taper le seuil (>0 et <=100) : ").strip())
                    node.count_map(seuil)
                except ValueError:
                    print("Seuil invalide !")
            elif cmd == "2":
                try:
                    seuil = int(input("Taper le seuil (>0 et <=100) : ").strip())
                    node.count_inflated(seuil)
                except ValueError:
                    print("Seuil invalide !")
            elif cmd.lower() == "q":
                break
            else:
                print("Commande non reconnue.")

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
