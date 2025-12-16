from coppeliasim_zmqremoteapi_client import RemoteAPIClient
import time
import math
import random

client = RemoteAPIClient()
sim = client.getObject('sim')

base_handle = sim.getObjectHandle(':/UR5')
tip_handle = sim.getObjectHandle(':/UR5/UR5_IK')
target_handle = sim.getObjectHandle(':/UR5/UR5_target')

def move_tip_to_target(target_pos, target_ori):
    sim.setObjectPosition(target_handle, -1, target_pos)
    sim.setObjectOrientation(target_handle, -1, target_ori)
    sim.step()
    tip_pos = sim.getObjectPosition(tip_handle, -1)
    return tip_pos

print("Starting continuous live IK demo. Press Ctrl+C to stop.")
i = 0

try:
    while True:
        x = 0.3 + 0.1 * math.sin(i * 0.1)
        y = 0.0 + 0.2 * math.sin(i * 0.05)
        z = 0.4 + 0.1 * math.cos(i * 0.07)

        rx = 0
        ry = 0
        rz = math.sin(i * 0.05) * math.pi / 4

        target_pos = [x, y, z]
        target_ori = [rx, ry, rz]

        tip_pos = move_tip_to_target(target_pos, target_ori)

        print(f"Target: {target_pos}, Tip: {tip_pos}")

        i += 1
        time.sleep(0.005)

except KeyboardInterrupt:
    print("\nContinuous demo stopped by user.")