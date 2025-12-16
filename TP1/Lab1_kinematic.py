from coppeliasim_zmqremoteapi_client import RemoteAPIClient 
import math  
import time  

client = RemoteAPIClient()  
sim = client.require('sim')  


joint1 = sim.getObject('/Joint1')  
joint2 = sim.getObject('/Joint2')  
eef = sim.getObject('/EndEffector')  

print("Connected. Running continuous kinematic motion...")

def get_eef_world_pos():
    """
    Returns the world-frame position of the End Effector.
    The -1 argument tells CoppeliaSim to report coordinates in the world frame.
    """
    return sim.getObjectPosition(eef, -1)


t = 0.0  

try:
    while True:
        a1 = math.radians(45) * math.sin(t * 0.5)  
        a2 = math.radians(30) * math.cos(t * 0.7)
        sim.setJointTargetPosition(joint1, a1)
        sim.setJointTargetPosition(joint2, a2)
        if int(t) % 5 == 0:
            pos = get_eef_world_pos()
            print(f"time={t:.1f}s | j1={a1:.3f} rad | j2={a2:.3f} rad | EEF pos={pos}")
        time.sleep(0.05)  
        t += 0.05  

except KeyboardInterrupt:
    print("\nSimulation stopped.")