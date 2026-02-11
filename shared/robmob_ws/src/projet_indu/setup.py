from setuptools import find_packages, setup

package_name = 'projet_indu'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='fatah',
    maintainer_email='fatah@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "ur3e_control = projet_indu.ur3e_control:main",
            "ur3e_home_position = projet_indu.ur3e_home_position:main",
            "image_aruco = projet_indu.image_aruco:main",
            "camera_publisher = projet_indu.camera_publisher:main",
            "teleop_aruco = projet_indu.teleop_aruco:main",
            "teleop_aruco_bot3 = projet_indu.teleop_aruco_bot3:main",

        ],
    },
)
