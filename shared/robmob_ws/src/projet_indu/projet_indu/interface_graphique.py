import tkinter as tk
import subprocess
import webbrowser


# Liste pour stocker les processus des terminaux lancés
processus_terminaux = []
def lancer_commande(cmd):
    """
    Ouvre un terminal dans le répertoire ~/ros2_ws et exécute la commande donnée.
    Le terminal reste ouvert après l'exécution.
    """
    process = subprocess.Popen(['gnome-terminal', '--', 'bash', '-c', f"cd ~/ros2_ws; source install/setup.bash; {cmd}; exec bash"])
    processus_terminaux.append(process)

def fermer_tous_les_terminaux():
    """Ferme tous les terminaux ouverts."""
    for process in processus_terminaux:
        process.terminate()  # Essaye d'arrêter proprement
    subprocess.run("pkill gnome-terminal", shell=True)  # Force la fermeture
    root.quit()

def ouvrir_lien():
    webbrowser.open("https://www.linkedin.com/in/fatah-m-said-156840237/")


def executer_selection(value):  # pou le menu déroulant
    commandes = {
        "depart_position_1": "ros2 run projet_indu ur3e_home_position 1",
        "depart_position_2": "ros2 run projet_indu ur3e_home_position 2",
        "depart_position_3": "ros2 run projet_indu ur3e_home_position 3",
        "depart_position_4": "ros2 run projet_indu ur3e_home_position 4",
        "home_position": "ros2 run projet_indu ur3e_home_position 5",
        "entrez_une_position": "ros2 run projet_indu ur3e_home_position 6",
        "position_actuelle": "ros2 run projet_indu ur3e_home_position 7",
    }
    if value in commandes:
        lancer_commande(commandes[value])




# fenêtre principale
root = tk.Tk()
root.title("Projet Industriel")
root.geometry("900x600") # sa taille 
root.config(bg="#D3D3D3") # couleur du fond


title_label = tk.Label(root, text="Bienvenue cher utilisateur", font=("Helvetica", 18, "bold"), bg="#D3D3D3", fg="black") # le titre
title_label.pack(pady=20)

# Conteneur principal 
main_frame = tk.Frame(root, bg="#D3D3D3")
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# Frame pour les boutons de gauche
left_frame = tk.Frame(main_frame, bg="#D3D3D3")
left_frame.pack(side="left", padx=20, pady=20)

lancer_rviz = tk.Button(left_frame, text="1. Lancer Rviz ur3e", 
                          command=lambda: lancer_commande("ros2 launch ur_robot_driver ur_control.launch.py launch_rviz:=true ur_type:=ur3e robot_ip:=192.168.56.2"),
                          font=("Helvetica", 12, "bold"), bg="#2D3142", fg="white", relief="raised", width=20, height=2)
lancer_rviz.pack(pady=10)

lancer_moveit = tk.Button(left_frame, text="2.Lancer MoveIt", 
                          command=lambda: lancer_commande("ros2 launch ur_moveit_config ur_moveit.launch.py ur_type:=ur3e robot_ip:=192.168.56.2 use_fake_hardware:=false"),
                          font=("Helvetica", 14, "bold"), bg="#2D3142", fg="white", relief="raised", width=20, height=2)
lancer_moveit.pack(pady=10)

lancer_servonode = tk.Button(left_frame, text="3.Activer servo_node", 
                          command=lambda: lancer_commande("ros2 service call /servo_node/start_servo std_srvs/srv/Trigger"),
                          font=("Helvetica", 14, "bold"), bg="#2D3142", fg="white", relief="raised", width=20, height=2)
lancer_servonode.pack(pady=10)


options_1 = ["depart_position_1","depart_position_2","depart_position_3","depart_position_4","home_position","entrez_une_position","position_actuelle"]
selected_option_1 = tk.StringVar()
selected_option_1.set(options_1[0])  # Option par défaut

dropdown_menu_1 = tk.OptionMenu(left_frame, selected_option_1, *options_1, command=executer_selection)
dropdown_menu_1.config(font=("Helvetica", 14, "bold"), bg="#4F5D75", fg="white", width=20, height=2)
dropdown_menu_1.pack(pady=10)



lancer_controller = tk.Button(left_frame, text="7.lancer le robot", 
                          command=lambda: lancer_commande("ros2 run projet_indu ur3e_control"),
                          font=("Helvetica", 14,"bold"), bg="#4CAF50", fg="black", relief="raised", width=20, height=2)
lancer_controller.pack(pady=30)




# Frame pour les boutons de droite
right_frame = tk.Frame(main_frame, bg="#D3D3D3")
right_frame.pack(side="right", padx=20, pady=20)

button_ros2_launch = tk.Button(right_frame, text="5.Lancer la caméra", 
                               command=lambda: lancer_commande("ros2 launch realsense2_camera rs_launch.py"),
                               font=("Helvetica", 14, "bold"), bg="#2D3142", fg="white", relief="groove", width=20, height=2)
button_ros2_launch.pack(pady=10)

# button_contour_bride = tk.Button(right_frame, text="Contour Bride Profondeur", 
#                                  command=lambda: lancer_commande("ros2 run projet_indu contour_bride_profondeur"),
#                                  font=("Helvetica", 14), bg="#FF9800", fg="white", relief="raised", width=20, height=2)
# button_contour_bride.pack(pady=10)

button_detecteur_aruco = tk.Button(right_frame, text="6.Lancer detection Aruco", 
                                   command=lambda: lancer_commande("ros2 run projet_indu image_aruco"),
                                   font=("Helvetica", 14, "bold"), bg="#2D3142", fg="white", relief="raised", width=20, height=2)
button_detecteur_aruco.pack(pady=10)



# Bouton pour quitter 
button_quit = tk.Button(right_frame, text="Quitter", command=fermer_tous_les_terminaux, 
                        font=("Helvetica", 14, "bold"), bg="#FF5733", fg="white", relief="raised", width=10, height=2)
#button_quit.pack(side="right", padx=50, pady=100)
button_quit.pack(side="right", padx=50, pady=100)


# Ajout du bouton Info
# info = tk.Button(right_frame, text="info", 
#                           command=lambda: lancer_commande("evince /home/fatah/ros2_ws/src/projet_indu/resource/Certificat.pdf"),
#                           font=("Helvetica", 14), bg="#4CAF50", fg="white", relief="raised", width=20, height=2)
# info.pack(pady=10)


# Ajout du bouton Info pour ouvrir un lien dans le navigateur
info = tk.Button(right_frame, text="Info", 
                 command=ouvrir_lien,  # Action : ouvrir le lien
                 font=("Helvetica", 14, "bold"), bg="#2D3142", fg="white", relief="raised", width=20, height=2)
info.pack(side="right",pady=30)


root.mainloop()
