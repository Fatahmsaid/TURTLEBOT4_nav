import cv2
import yaml
import numpy as np

# Charger le YAML
with open("map.yaml", "r") as f:
    params = yaml.safe_load(f)

resolution = params["resolution"]
origin = params["origin"]
image = cv2.imread("map.pgm", cv2.IMREAD_GRAYSCALE)


# Threshold : dépend de map.yaml
occupancy = image < 50  # True = obstacle


import networkx as nx

G = nx.grid_2d_graph(image.shape[0], image.shape[1])

# Enlever les obstacles
for i in range(image.shape[0]):
    for j in range(image.shape[1]):
        if occupancy[i, j]:
            G.remove_node((i, j))


path = nx.dijkstra_path(G, start, goal)
