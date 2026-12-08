"""RoboDK smoke test: moves the first robot in the open station along a small square.

Before running:
1. Install and open RoboDK, then load any robot (File > Open online library, e.g. a UR5e or a KUKA).
2. pip install robodk
3. python robodk_smoke_test.py
"""
from robodk.robolink import Robolink, ITEM_TYPE_ROBOT
from robodk.robomath import transl

RDK = Robolink()  # connects to the running RoboDK app
robot = RDK.Item("", ITEM_TYPE_ROBOT)
if not robot.Valid():
    raise SystemExit("No robot found. Load a robot in RoboDK first (File > Open online library).")

print("Connected to:", robot.Name())
RDK.setSimulationSpeed(2)

home_joints = robot.Joints()
start = robot.Pose()

# Square of 50 mm in the tool frame, then back to the start.
corners = [(50, 0), (50, 50), (0, 50), (0, 0)]
try:
    for dx, dy in corners:
        robot.MoveL(start * transl(dx, dy, 0))
        print(f"Reached corner ({dx}, {dy})")
    robot.MoveJ(home_joints)
    print("TEST PASSED: the robot moved through all points.")
except Exception as err:  # unreachable target, collision or license limit
    print("TEST FAILED:", err)
