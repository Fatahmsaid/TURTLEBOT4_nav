import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.lines import Line2D  
import pandas as pd

# Générer une sphère de rayon 2mm
u = np.linspace(0, 2 * np.pi, 100)
v = np.linspace(0, np.pi, 100)
x = 2 * np.outer(np.cos(u), np.sin(v))
y = 2 * np.outer(np.sin(u), np.sin(v))
z = 2 * np.outer(np.ones(np.size(u)), np.cos(v))

# Valeurs obtenues au pied à coulisse : Précision : 0.02 mm
test_grande_bride = np.array([
    [0.61, -0.72, -0.70], 
    [0.41, -1.42, -0.71],  
    [-0.11, -0.63, -0.85], 
    [0.25, -0.99, -0.49], 
    [0.12, -0.64, -0.40], 
])

test_moyenne_bride = np.array([
    [-2.23, 0.42, -0.66],  
    [-1.11, -0.63, -0.71], 
    [1.99, -3.51, -0.81],
    [-1.11, -0.42, -0.71],
    [-0.92, -0.63, -0.92],
])

test_petite_bride = np.array([
    [0.91, -1.3, -0.62], 
    [1.25, -1.12, -0.71], 
    [0.65, -1.53, -0.85], 
    [1.02, -0.82, -0.56], 
    [-2.25, 2.12, -0.71], 
])

all_data = np.vstack([test_grande_bride, test_moyenne_bride, test_petite_bride])

mean_all = np.mean(all_data, axis=0)
median_all = np.median(all_data, axis=0)
std_all = np.std(all_data, axis=0)
var_all = np.var(all_data, axis=0)

summary_all = pd.DataFrame({
    "Axe": ["X", "Y", "Z"],
    "Moyenne": mean_all,
    "Médiane": median_all,
    "Écart-type": std_all,
    "Variance": var_all
})

print(summary_all.round(3)) # des valeur utiles

# Calculer la distance des points à l'origine
distances_grande = np.linalg.norm(test_grande_bride, axis=1)
distances_moyenne = np.linalg.norm(test_moyenne_bride, axis=1)
distances_petite = np.linalg.norm(test_petite_bride, axis=1)

# Création de la figure avec 3 sous-graphes
fig = plt.figure(figsize=(18, 6))

# Subplot pour la grande bride
ax1 = fig.add_subplot(131, projection='3d')
# Dessiner la sphère et ajouter un label à la sphère bleue
sphere = ax1.plot_surface(x, y, z, color='b', alpha=0.15)
# Utiliser Line2D pour la légende de la sphère
sphere_line = Line2D([0], [0], marker='o', color='b', linestyle='None', markersize=10, label="zone zdmessible")

# Création des objets Line2D pour la légende des points verts et rouges
green_point = Line2D([0], [0], marker='o', color='g', linestyle='None', markersize=10, label="À l'intérieur")
red_point = Line2D([0], [0], marker='o', color='r', linestyle='None', markersize=10, label="À l'extérieur")

# Affichage des points
for point, dist in zip(test_grande_bride, distances_grande):
    color = 'g' if dist <= 2 else 'r'
    ax1.scatter(point[0], point[1], point[2], color=color)

ax1.set_title('Grande Bride')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.set_zlabel('Z')

# Subplot pour la moyenne bride
ax2 = fig.add_subplot(132, projection='3d')
# Dessiner la sphère et ajouter un label à la sphère bleue
sphere = ax2.plot_surface(x, y, z, color='b', alpha=0.15)
# Utiliser Line2D pour la légende de la sphère
sphere_line = Line2D([0], [0], marker='o', color='b', linestyle='None', markersize=10, label="zone admessible")

# Affichage des points
for point, dist in zip(test_moyenne_bride, distances_moyenne):
    color = 'g' if dist <= 2 else 'r'
    ax2.scatter(point[0], point[1], point[2], color=color)

ax2.set_title('Moyenne Bride')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_zlabel('Z')

# Subplot pour la petite bride
ax3 = fig.add_subplot(133, projection='3d')
# Dessiner la sphère et ajouter un label à la sphère bleue
sphere = ax3.plot_surface(x, y, z, color='b', alpha=0.15)
# Utiliser Line2D pour la légende de la sphère
sphere_line = Line2D([0], [0], marker='o', color='b', linestyle='None', markersize=10, label="zone zdmessible")

# Affichage des points
for point, dist in zip(test_petite_bride, distances_petite):
    color = 'g' if dist <= 2 else 'r'
    ax3.scatter(point[0], point[1], point[2], color=color)

ax3.set_title('Petite Bride')
ax3.set_xlabel('X')
ax3.set_ylabel('Y')
ax3.set_zlabel('Z')

# Ajouter une légende avec les nouveaux éléments (zone, points verts et rouges)
ax1.legend(handles=[sphere_line, green_point, red_point], loc='upper left')
ax2.legend(handles=[sphere_line, green_point, red_point], loc='upper left')
ax3.legend(handles=[sphere_line, green_point, red_point], loc='upper left')

# Afficher les graphes
plt.tight_layout()
plt.show()
