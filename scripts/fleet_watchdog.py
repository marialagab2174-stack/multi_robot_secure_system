#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class FleetWatchdog(Node):
    def __init__(self):
        super().__init__('fleet_watchdog')
        self.active_robots = {}
        self.sub = self.create_subscription(String, 'heartbeat', self.check_heartbeat, 10)
        self.timer = self.create_timer(5.0, self.monitor_fleet)

    def check_heartbeat(self, msg):
        # Format attendu: "Status: OK | Namespace: /robot1"
        name = msg.data.split(': ')[-1]
        self.active_robots[name] = self.get_clock().now()

    def monitor_fleet(self):
        now = self.get_clock().now()
        for name, last_time in list(self.active_robots.items()):
            diff = (now - last_time).nanoseconds / 1e9
            if diff > 5.0:
                self.get_logger().error(f"⚠️ ALERTE : {name} ne répond plus depuis {diff}s !")
                del self.active_robots[name]

def main():
    rclpy.init()
    node = FleetWatchdog()
    rclpy.spin(node)
