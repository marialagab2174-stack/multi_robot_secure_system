#!/bin/bash
export SROS2_KEYSTORE=~/ros2_ws/src/multi_robot_secure_system/config/security/keystore
ros2 security create_keystore $SROS2_KEYSTORE
ros2 security create_enclave $SROS2_KEYSTORE /robot1
ros2 security create_enclave $SROS2_KEYSTORE /robot2
ros2 security create_enclave $SROS2_KEYSTORE /robot3
ros2 security create_enclave $SROS2_KEYSTORE /fleet_commander
echo "Keystore généré avec succès pour les 3 robots et le commander."
