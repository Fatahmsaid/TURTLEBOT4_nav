### Utiliser plutôt la fonction def camera_info_callback(self, msg): du code "controller_lur"###
import pyrealsense2 as rs

# Créez un contexte RealSense
pipeline = rs.pipeline()
config = rs.config()

# Configurez le flux pour le capteur D405
config.enable_stream(rs.stream.color)  # Par exemple, pour le flux couleur

# Lancez le pipeline
pipeline_profile = pipeline.start(config)

# Récupérez le profil du flux
stream_profile = pipeline_profile.get_stream(rs.stream.color)
intrinsics = stream_profile.as_video_stream_profile().get_intrinsics()

# Affichez les paramètres intrinsèques
print("Paramètres intrinsèques :")
print(f"Focale (fx, fy) : ({intrinsics.fx}, {intrinsics.fy})")
print(f"Centre optique (cx, cy) : ({intrinsics.ppx}, {intrinsics.ppy})")
print(f"Distortion Model : {intrinsics.model}")
print(f"Coefficients de distorsion : {intrinsics.coeffs}")

# Arrêtez le pipeline
pipeline.stop()
