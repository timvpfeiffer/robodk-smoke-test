"""Two-robot handover: robot 1 unstacks the boxes top-down and holds each one up at a
handover point; robot 2 takes it from robot 1's gripper and builds a new tower.

Station: "Drawing with ABB IRB 4600-20/2.50" with Picker tool and Box 1..N
(pick_box_demo.py, add_boxes.py). Adds robot 2 (a copy of robot 1 with its own
Picker, no pen) next to robot 1 if it is not there yet. Re-runnable.

Grips at the handover: robot 1 turns its gripper horizontal, pointing forward (away
from its base), so its fingers end up on the box's top and bottom faces; robot 2 comes
down from above and grips the two free side faces. Robot 1's turn tips the cube on its
side; after placing, the box pose is reset to upright (a plain cube fills the same space
either way), so robot_tools.py reads levels correctly.

Free moves use joint targets solved near the home pose; a solution that turns a base
axis more than 100 degrees is refused before anything moves.

Lessons from the first runs: a horizontal side grip by robot 2 cannot set a box down
at plate level (its wrist hits the Drawing Board); robot 2's copied pen hit robot 1's
pen; a free joint move straight to the handover swings robot 2 into robot 1; robot 1
holding the box gripper-up only works in a folded-over arm pose that hits itself.

Usage: python two_robot_handover.py [--dry-run]   (dry run: setup + reach check only)
"""
import math
import sys

from robodk.robolink import (Robolink, COLLISION_OFF, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL,
                             ITEM_TYPE_FRAME, ITEM_TYPE_OBJECT)
from robodk.robomath import Mat, transl, invH, roty, rotz

BOX = 50.0
G = BOX / 2                        # TCP at box centre
R2_BASE = (0.0, -1500.0, 0.0)      # robot 2 base, world mm (robot 1 is at the origin)
HANDOVER = (400.0, 500.0, 650.0)   # box centre at handover, Draw Frame mm
DEST = (750.0, 350.0)              # new tower, Draw Frame mm
TRAVEL = 650.0                     # box centre height while carrying (top of 10-box tower = 500)
APPROACH = 100.0
STAGING = 400.0                    # robot 2 waits this far above the handover, then moves in straight
R2_NAME, R2_BASE_NAME = 'Robot 2', 'Robot 2 Base'

rdk = Robolink()
if rdk.SimulationSpeed() <= 0:
    raise SystemExit("Simulation is paused (speed 0); resume it first.")
frame = rdk.Item('Draw Frame', ITEM_TYPE_FRAME)
picker1 = rdk.Item('Picker', ITEM_TYPE_TOOL)
pen1 = rdk.Item('Tool', ITEM_TYPE_TOOL)
if not (frame.Valid() and picker1.Valid() and pen1.Valid()):
    raise SystemExit("Open the drawing station with the Picker tool first.")
robot1 = picker1.Parent()

# ---------------------------------------------------------------- robot 2 setup
robot2 = rdk.Item(R2_NAME, ITEM_TYPE_ROBOT)
if not robot2.Valid():
    base2 = rdk.AddFrame(R2_BASE_NAME)
    base2.setPose(transl(*R2_BASE))
    robot1.Copy()
    robot2 = rdk.Paste(base2)
    robot2.setName(R2_NAME)
    for t in robot2.Childs():
        if t.Type() == ITEM_TYPE_TOOL:
            if t.Name() == 'Picker':
                t.setName('Picker 2')
            else:                          # robot 2 only picks: no pen
                t.Delete()
    robot2.setJoints(robot2.JointsHome())
    print(f"Added {R2_NAME} at world {R2_BASE} mm (copy of {robot1.Name()}).")
picker2 = rdk.Item('Picker 2', ITEM_TYPE_TOOL)
if not picker2.Valid():
    raise SystemExit("Robot 2 has no 'Picker 2' tool.")
# the copy does not inherit robot 1's collision map: its own tool touches its wrist
for link in range(7):
    rdk.setCollisionActivePair(COLLISION_OFF, robot2, picker2, link, 0)
if rdk.Collisions():
    raise SystemExit(f"Station already has {rdk.Collisions()} colliding pair(s) at rest; nothing moved.")

# ---------------------------------------------------------------- orientations (Draw Frame coords)
home1, home2 = robot1.JointsHome(), robot2.JointsHome()
down = invH(frame.Pose()) * robot1.SolveFK(home1) * picker1.PoseTool()   # tool pointing down
down[0:3, 3] = Mat([0, 0, 0])
side1 = next(o for o in (down * roty(math.pi / 2), down * roty(-math.pi / 2)) if o.VZ()[0] > 0.9)
#                                    robot 1 at handover: tool horizontal, pointing +x (forward)
down2 = down * rotz(math.pi / 2)    # robot 2: tool down, fingers on the other two faces


def at(o, x, y, z):
    return transl(x, y, z) * o


def joints(robot, tool, pose, home):
    """Joint solution near home for a TCP pose in Draw Frame, or None if out of reach or odd."""
    ref = invH(robot.Parent().PoseAbs()) * frame.PoseAbs()
    j = robot.SolveIK(pose, home, tool.PoseTool(), ref).list()
    if len(j) < 6 or abs(j[0] - home.list()[0]) > 100:
        return None
    return j


# ---------------------------------------------------------------- plan + reach check
boxes = [b for b in rdk.ItemList(ITEM_TYPE_OBJECT)
         if b.Name().startswith('Box ') and b.Parent().Name() == 'Draw Frame']
boxes.sort(key=lambda b: -b.Pose().Pos()[2])   # top box first
hx, hy, hz = HANDOVER
dx, dy = DEST
R1 = (robot1, picker1, home1)
R2 = (robot2, picker2, home2)
checks = [(R1, at(side1, hx - APPROACH, hy, hz)), (R1, at(side1, hx, hy, hz)),
          (R2, at(down2, hx, hy, hz + STAGING)), (R2, at(down2, hx, hy, hz + APPROACH)),
          (R2, at(down2, hx, hy, hz)), (R2, at(down2, dx, dy, TRAVEL))]
for i, b in enumerate(boxes):
    bx, by, bz = b.Pose().Pos()
    checks += [(R1, at(down, bx, by, TRAVEL)), (R1, at(down, bx, by, bz + G)),
               (R2, at(down2, dx, dy, i * BOX + G))]
bad = [(r[0].Name(), [round(v) for v in p.Pos()]) for r, p in checks if joints(r[0], r[1], p, r[2]) is None]
print(f"{len(boxes)} boxes to hand over; {len(checks)} poses checked, {len(bad)} out of reach.")
if bad:
    for n, pos in bad[:10]:
        print(f"  out of reach for {n}: TCP {pos}")
    raise SystemExit("Nothing moved.")
if '--dry-run' in sys.argv:
    print("Dry run: all poses reachable, nothing moved.")
    raise SystemExit(0)

# ---------------------------------------------------------------- run
for r, t in [(robot1, picker1), (robot2, picker2)]:
    r.setPoseFrame(frame)
    r.setPoseTool(t)
try:
    for i, b in enumerate(boxes):
        bx, by, bz = b.Pose().Pos()
        # robot 1: pick from the old tower, turn the gripper up, present the box
        robot1.MoveJ(joints(*R1[:2], at(down, bx, by, TRAVEL), home1))
        robot1.MoveL(at(down, bx, by, bz + G))
        got = picker1.AttachClosest()
        if got.Name() != b.Name():
            picker1.DetachAll(frame)
            raise SystemExit(f"Robot 1 gripped '{got.Name()}' instead of '{b.Name()}'; stopped.")
        robot1.MoveL(at(down, bx, by, TRAVEL))
        robot1.MoveJ(joints(*R1[:2], at(side1, hx - APPROACH, hy, hz), home1))
        robot1.MoveL(at(side1, hx, hy, hz))
        # robot 2: come down from above, take the box; robot 1 lets go and drops away
        robot2.MoveJ(joints(*R2[:2], at(down2, hx, hy, hz + STAGING), home2))
        robot2.MoveL(at(down2, hx, hy, hz + APPROACH))
        robot2.MoveL(at(down2, hx, hy, hz))
        b.setParentStatic(picker2)
        robot1.MoveL(at(side1, hx - APPROACH, hy, hz))
        # robot 2: carry to the new tower and set the box down; robot 1 goes home meanwhile
        robot2.MoveL(at(down2, dx, dy, TRAVEL))
        robot1.MoveJ(home1)
        level_z = i * BOX
        robot2.MoveL(at(down2, dx, dy, level_z + G))
        picker2.DetachAll(frame)
        b.setPose(transl(dx, dy, level_z))      # cube on its side -> same cube upright
        robot2.MoveL(at(down2, dx, dy, TRAVEL))
        robot2.MoveJ(home2)
        print(f"{b.Name()}: robot 1 -> robot 2 -> new tower level {i + 1}. Collisions: {rdk.Collisions()}")
finally:
    robot1.MoveJ(home1)
    robot2.MoveJ(home2)
    robot1.setPoseTool(pen1)
print(f"DONE: {len(boxes)} boxes handed over; new tower at ({dx:.0f}, {dy:.0f}) mm. Both robots home.")
