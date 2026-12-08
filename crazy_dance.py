"""Crazy dance: fast spiral, random jitter with wrist twists, and a figure-8.

Safety (per CLAUDE.md): every target stays within 90 mm of the start pose,
and the robot always returns to its start joints, even after an error.
Uses only the RoboDK Python API (robodk.robolink, robodk.robomath).
"""
import math
import random

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT
from robodk.robomath import transl, rotx, roty, rotz

MAX_MM = 90.0    # hard limit on distance from the start position
MAX_TWIST = 25   # degrees of wrist rotation for the jitter phase

RDK = Robolink()
robot = RDK.Item("", ITEM_TYPE_ROBOT)
if not robot.Valid():
    raise SystemExit("No robot found. Load a robot in RoboDK first.")

print("Connected to:", robot.Name())
RDK.setSimulationSpeed(3)
robot.setSpeed(1000, 360)   # mm/s, deg/s: as fast as the simulation allows
robot.setRounding(10)       # blend through points for a fluid, wild motion

start_joints = robot.Joints()
start_pose = robot.Pose()
moved = skipped = 0


def clamp(x, y, z):
    """Scale a point back inside the MAX_MM sphere."""
    r = math.sqrt(x * x + y * y + z * z)
    if r > MAX_MM:
        s = MAX_MM / r
        x, y, z = x * s, y * s, z * s
    return x, y, z


def go(x, y, z, rx=0.0, ry=0.0, rz=0.0):
    """Linear move to an offset from the start pose; skip unreachable targets."""
    global moved, skipped
    x, y, z = clamp(x, y, z)
    target = start_pose * transl(x, y, z) * rotx(math.radians(rx)) \
        * roty(math.radians(ry)) * rotz(math.radians(rz))
    try:
        robot.MoveL(target)
        moved += 1
    except Exception:
        skipped += 1


try:
    print("Phase 1: spiral out with a bouncing Z")
    for i in range(60):
        t = i / 59
        a = t * 6 * math.pi
        r = t * MAX_MM * 0.9
        go(r * math.cos(a), r * math.sin(a), 30 * math.sin(a * 2))

    print("Phase 2: random jitter with wrist twists")
    for _ in range(25):
        go(random.uniform(-MAX_MM, MAX_MM),
           random.uniform(-MAX_MM, MAX_MM),
           random.uniform(-50, 50),
           random.uniform(-MAX_TWIST, MAX_TWIST),
           random.uniform(-MAX_TWIST, MAX_TWIST),
           random.uniform(-MAX_TWIST * 2, MAX_TWIST * 2))

    print("Phase 3: figure-8 with a head wobble")
    for i in range(80):
        a = i / 79 * 4 * math.pi
        go(80 * math.sin(a), 40 * math.sin(2 * a), 20 * math.cos(a),
           rz=20 * math.sin(3 * a))
finally:
    robot.setRounding(-1)   # back to exact stops
    robot.MoveJ(start_joints)
    print(f"Back at start. Moves done: {moved}, unreachable skipped: {skipped}")
