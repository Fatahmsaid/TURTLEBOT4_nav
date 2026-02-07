import cv2
import numpy as np
import os

def generate_aruco_markers(dictionary_type, marker_ids, marker_size, output_folder):
    aruco_dict = cv2.aruco.getPredefinedDictionary(dictionary_type)

    for marker_id in marker_ids:
        marker_image = cv2.aruco.generateImageMarker(aruco_dict, marker_id, marker_size)

        # Sauvegarder le marqueur en tant qu'image dans le dossier actuel
        output_path = os.path.join(output_folder, f"aruco_4*4_{marker_id}.png")
        cv2.imwrite(output_path, marker_image)
        print(f"Marqueur ArUco {marker_id} généré et enregistré dans {output_path}")

dictionary_type = cv2.aruco.DICT_4X4_1000  # Type de dictionnaire (4x4 avec 50 marqueurs)
marker_ids = [10, 20, 30, 40]                # Identifiants des marqueurs à générer
marker_size = 500                               # Taille des marqueurs en pixels
output_folder = "./markers4*4"              # Dossier de sortie

# créer le dossier de sortie s'il n'existe pas
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Générer les marqueurs
generate_aruco_markers(dictionary_type, marker_ids, marker_size, output_folder)
