"""AI-generated test from one sentence:
"Move the robot through an 80 mm triangle and return to the start."

Moves the first robot in the open RoboDK station along an equilateral
triangle with 80 mm sides in the tool's XY plane, then returns to the
start pose. Uses only the RoboDK Python API (robodk.robolink, robodk.robomath).
"""
import math

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT
from robodk.robomath import transl

SIDE_MM = 80.0

RDK = Robolink()
robot = RDK.Item("", ITEM_TYPE_ROBOT)
if not robot.Valid():
    raise SystemExit("No robot found. Load a robot in RoboDK first.")

print("Connected to:", robot.Name())
RDK.setSimulationSpeed(2)

start_joints = robot.Joints()
start_pose = robot.Pose()

# Equilateral triangle, relative to the start pose (tool frame).
height = SIDE_MM * math.sqrt(3) / 2  # about 69.3 mm
vertices = [(SIDE_MM, 0.0), (SIDE_MM / 2, height), (0.0, 0.0)]

try:
    for dx, dy in vertices:
        robot.MoveL(start_pose * transl(dx, dy, 0))
        print(f"Reached vertex ({dx:.1f}, {dy:.1f}) mm")
    robot.MoveJ(start_joints)
    print("TEST PASSED: the robot drew an 80 mm triangle and returned to the start.")
except Exception as err:
    robot.MoveJ(start_joints)
    print("TEST FAILED:", err)
    raise SystemExit(1)
