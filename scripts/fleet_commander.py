#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String

class FleetCommander(Node):
    def __init__(self):
        super().__init__('fleet_commander')
        self.status_sub = self.create_subscription(String, 'fleet_status', self.status_callback, 10)
        self.cmd_pub = self.create_publisher(PoseStamped, '/fleet_goals', 10)
        self.get_logger().info('Fleet Commander Centralisé prêt pour Robot 1, 2 et 3.')

    def status_callback(self, msg):
        self.get_logger().info(f'Statut Flotte reçu: {msg.data}')

def main():
    rclpy.init()
    node = FleetCommander()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
