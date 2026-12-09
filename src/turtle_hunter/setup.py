from setuptools import find_packages, setup

package_name = 'turtle_hunter'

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
    maintainer='kambe',
    maintainer_email='abdulrahmansaadallah0w0@gmail.com',
    description='Autonomous target selection, motion control and asynchronous target management.',
    license='apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'turtle_spawner_node = turtle_hunter.turtle_spawner:main',
            'turtle_controller_node = turtle_hunter.turtle_controller:main',

        ],
    },
)
