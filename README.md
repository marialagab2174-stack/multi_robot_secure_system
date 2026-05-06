# 🔒 Multi-Robot Secure System (Fleet Management)

## 📋 Nouveautés :
- **Zenoh Bridge** : Configuration JSON5 pour le cloud.
- **Fleet Commander** : Logique de supervision centralisée.
- **SROS2** : Politiques de sécurité pour 3 enclaves.

## 🚀 Deployment
```bash
# Build
colcon build --packages-select multi_robot_secure_system
source install/setup.bash

# Lancement de la flotte
ros2 launch multi_robot_secure_system fleet_launch.py
```
