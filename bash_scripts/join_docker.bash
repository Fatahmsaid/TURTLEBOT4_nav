docker exec -it \
--env="DISPLAY" \
--env="QT_X11_NO_MITSHM=1" \
--env="LIBGL_ALWAYS_SOFTWARE=1" \
--privileged \
--workdir="/home/$(id -un)" \
turtlebot4 bash

# Add this line before the "turtlebot4_docker" line to mount another directory
# The directory needs to exist in your host OS
# --mount type=bind,source=/your/dir/path,target=/home/path/in/container \
