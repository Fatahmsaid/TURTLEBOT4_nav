from setuptools import find_packages, setup

package_name = 'launcher'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/lanceur_1.launch.py']),
        ('share/' + package_name + '/launch', ['launch/lanceur_2.launch.py']),
        ('share/' + package_name + '/launch', ['launch/lanceur_3.launch.py']),
        ('share/' + package_name + '/launch', ['launch/lanceur_3_reel.launch.py']),
        ('share/' + package_name + '/launch', ['launch/launceur_3_reel_cartographer.launch.py']),
        ('share/' + package_name + '/launch', ['launch/lanceur_aruco_sim.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='fatah',
    maintainer_email='fatah@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
