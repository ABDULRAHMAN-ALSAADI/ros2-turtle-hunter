from setuptools import find_packages, setup

package_name = 'my_py_pkg'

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
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={  # This array for creating executable scripts for your package, so you can run the node from the terminal
        'console_scripts': [  # Here you can add the name of the node and the path to the main function of the node
            "py_node = my_py_pkg.my_first_node:main",
            "node2 = my_py_pkg.my_second_node:main",
            "robot_news_station = my_py_pkg.robot_news_station:main",
            "smartphone = my_py_pkg.smartphone:main",
            "arm_news_station = my_py_pkg.arm_news_station:main",
            "number_publisher = my_py_pkg.number_publisher:main",
            "number_counter = my_py_pkg.number_counter:main",
            "second_number_counter = my_py_pkg.second_number_counter:main",
            "add_two_ints_server = my_py_pkg.add_two_ints_server:main",
            "add_two_ints_client_no_oop = my_py_pkg.add_two_ints_client_no_oop:main",
            "add_two_ints_client_oop = my_py_pkg.add_two_ints_client_oop:main",
            "hardware_status_publisher = my_py_pkg.hardware_status_publisher:main",
            "rectangle_area = my_py_pkg.rectangle_area:main",
            "led_panel_state_publisher = my_py_pkg.led_panel_state_publisher:main",
            "led_panel = my_py_pkg.led_panel:main",
            "led_battery = my_py_pkg.led_battery:main",
        ],
    },
)
