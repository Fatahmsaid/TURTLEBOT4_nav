from setuptools import find_packages, setup

package_name = 'path_finding'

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
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'resol_path = my_teleop_joy.resol_path:main',
            'resol_path_inflated = path_finding.resol_path_inflated:main',
            'resol_path_inflated_partial = path_finding.resol_path_inflated_partial:main',
            'map_values_node = my_teleop_joy.map_values_node:main',
            'test_counter = path_finding.test_counter:main'
        ],
    },
)
