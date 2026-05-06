from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import GroupAction
from launch_ros.descriptions import ComposableNode

def generate_launch_description():
    robots = ['robot1', 'robot2', 'robot3']
    ld = LaunchDescription()

    for robot in robots:
        robot_group = GroupAction([
            Node(
                package='multi_robot_secure_system',
                executable='health_monitor',
                namespace=robot,
                parameters=[{'use_sim_time': True}],
                output='screen'
            ),
            # Simulateur de pose pour la flotte
            Node(
                package='tf2_ros',
                executable='static_transform_publisher',
                namespace=robot,
                arguments=['0', '0', '0', '0', '0', '0', 'map', f'{robot}/base_link']
            )
        ])
        ld.add_action(robot_group)
    
    return ld
