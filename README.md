# 🔒 Multi-Robot Secure System (Fleet Management)

## 📋 Spécifications
- **Multi-Robot** : 3 robots (/robot1, /robot2, /robot3) synchronisés.
- **Sécurité** : Intégration **SROS2** pour le chiffrement des topics.
- **Zenoh** : Bridge pour communication inter-réseaux (Cloud/Edge).
- **Monitoring** : Dashboard Flask et pipeline CI/CD GitHub Actions.

## 🚀 Deployment
```bash
# Build Docker image
docker build -t fleet_system -f docker/Dockerfile .

# Launch secure fleet
ros2 launch multi_robot_secure_system fleet_launch.py
```
