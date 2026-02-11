# ~/.bashrc: executed by bash(1) for non-login shells.
# see /usr/share/doc/bash/examples/startup-files (in the package bash-doc)
# for examples

# If not running interactively, don't do anything
case $- in
    *i*) ;;
      *) return;;
esac

# don't put duplicate lines or lines starting with space in the history.
# See bash(1) for more options
HISTCONTROL=ignoreboth

# append to the history file, don't overwrite it
shopt -s histappend

# for setting history length see HISTSIZE and HISTFILESIZE in bash(1)
HISTSIZE=1000
HISTFILESIZE=2000

# check the window size after each command and, if necessary,
# update the values of LINES and COLUMNS.
shopt -s checkwinsize

# If set, the pattern "**" used in a pathname expansion context will
# match all files and zero or more directories and subdirectories.
#shopt -s globstar

# make less more friendly for non-text input files, see lesspipe(1)
[ -x /usr/bin/lesspipe ] && eval "$(SHELL=/bin/sh lesspipe)"

# set variable identifying the chroot you work in (used in the prompt below)
if [ -z "${debian_chroot:-}" ] && [ -r /etc/debian_chroot ]; then
    debian_chroot=$(cat /etc/debian_chroot)
fi

# set a fancy prompt (non-color, unless we know we "want" color)
case "$TERM" in
    xterm-color|*-256color) color_prompt=yes;;
esac

if [ -n "$TURTLEBOT4_CONTAINER" ]; then
    PS1_CONTAINER_PREFIX='\[\033[01;35m\](turtlebot4)\[\033[00m\] '
else
    PS1_CONTAINER_PREFIX=''
fi

# uncomment for a colored prompt, if the terminal has the capability; turned
# off by default to not distract the user: the focus in a terminal window
# should be on the output of commands, not on the prompt
force_color_prompt=yes

if [ -n "$force_color_prompt" ]; then
    if [ -x /usr/bin/tput ] && tput setaf 1 >&/dev/null; then
	# We have color support; assume it's compliant with Ecma-48
	# (ISO/IEC-6429). (Lack of such support is extremely rare, and such
	# a case would tend to support setf rather than setaf.)
	color_prompt=yes
    else
	color_prompt=
    fi
fi

if [ "$color_prompt" = yes ]; then
    PS1="${PS1_CONTAINER_PREFIX}${debian_chroot:+($debian_chroot)}\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]\$ "
else
    PS1="${PS1_CONTAINER_PREFIX}${debian_chroot:+($debian_chroot)}\u@\h:\w\$ "
fi
unset color_prompt force_color_prompt

# If this is an xterm set the title to user@host:dir
case "$TERM" in
xterm*|rxvt*)
    PS1="\[\e]0;${debian_chroot:+($debian_chroot)}\u@\h: \w\a\]$PS1"
    ;;
*)
    ;;
esac

# enable color support of ls and also add handy aliases
if [ -x /usr/bin/dircolors ]; then
    test -r ~/.dircolors && eval "$(dircolors -b ~/.dircolors)" || eval "$(dircolors -b)"
    alias ls='ls --color=auto'
    #alias dir='dir --color=auto'
    #alias vdir='vdir --color=auto'

    alias grep='grep --color=auto'
    alias fgrep='fgrep --color=auto'
    alias egrep='egrep --color=auto'
fi

# colored GCC warnings and errors
#export GCC_COLORS='error=01;31:warning=01;35:note=01;36:caret=01;32:locus=01:quote=01'

# some more ls aliases
alias ll='ls -alF'
alias la='ls -A'
alias l='ls -CF'

# Add an "alert" alias for long running commands.  Use like so:
#   sleep 10; alert
alias alert='notify-send --urgency=low -i "$([ $? = 0 ] && echo terminal || echo error)" "$(history|tail -n1|sed -e '\''s/^\s*[0-9]\+\s*//;s/[;&|]\s*alert$//'\'')"'

# Alias definitions.
# You may want to put all your additions into a separate file like
# ~/.bash_aliases, instead of adding them here directly.
# See /usr/share/doc/bash-doc/examples in the bash-doc package.

if [ -f ~/.bash_aliases ]; then
    . ~/.bash_aliases
fi

# enable programmable completion features (you don't need to enable
# this, if it's already enabled in /etc/bash.bashrc and /etc/profile
# sources /etc/bash.bashrc).
if ! shopt -oq posix; then
  if [ -f /usr/share/bash-completion/bash_completion ]; then
    . /usr/share/bash-completion/bash_completion
  elif [ -f /etc/bash_completion ]; then
    . /etc/bash_completion
  fi
fi

alias d_melodic-dev="docker exec -it --user $USER melodic-dev zsh"
alias get_ip="ip address show wlp0s20f3"
alias d_down="docker-compose down -v"
alias d_up="docker-compose up -d"


###### CUSTOM SETTINGS ######


# xauth : enables lanching GUI apps in host
xauth merge /dot.Xauthority

# ROS daemon
ros_daemon_restart() {
    ros2 daemon stop
    ros2 daemon start
}

# ROS turtle
ros_turtle() {
    # ROS SOURCE
    export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
    source /opt/ros/humble/setup.bash


    #[ -t 0 ] && export ROS_SUPER_CLIENT=True || export ROS_SUPER_CLIENT=False
    export ROS_SUPER_CLIENT=True
<<<<<<< Updated upstream
    export ROS_DOMAIN_ID=10
    export ROS_DISCOVERY_SERVER=192.168.42.10:11811
=======
    export ROS_DOMAIN_ID=20
    export ROS_DISCOVERY_SERVER=192.168.42.20:11811
>>>>>>> Stashed changes
    PS1="(humble turtle) $PS1"
}

# ROS Distant master
#export ROS_MASTER_URI=http://192.168.0.200:11311
# export ROS_IP=192.168.0.100


###### SIMULATION SETTINGS ######

# ROS sourcing
source /opt/ros/humble/setup.bash
source "$HOME/simulation_ws/install/local_setup.bash"
source "$HOME/robmob_ws/install/local_setup.bash"
source /usr/share/gazebo/setup.bash

# Turtlebot3 model for simulation
export TURTLEBOT3_MODEL=burger

function colcon_build_n_setup() {
    colcon build --symlink-install
    source install/local_setup.bash
    echo "Colcon build and setup complete."
}

alias cbns='colcon_build_n_setup'

alias clean_cmake_prefix_path="unset AMENT_CMAKE_PREFIX_PATH && unset CMAKE_PREFIX_PATH"
