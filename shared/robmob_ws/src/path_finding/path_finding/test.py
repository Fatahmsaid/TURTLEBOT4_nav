import cv2
import numpy as np

# Charger l'image PGM en niveaux de gris
map_img = cv2.imread('my_map.pgm', cv2.IMREAD_GRAYSCALE)

if map_img is None:
    raise IOError("Impossible de charger le fichier my_map.pgm")

# Récupérer les valeurs différentes
valeurs_uniques = np.unique(map_img)

# Convertir en liste Python si besoin
valeurs_uniques = valeurs_uniques.tolist()

print(valeurs_uniques)
