"""Stack boxes into a tower with the "Picker" tool.

The base box stays in place; the others are picked one by one (in the given order)
and put on top. Defaults: base "Box 1", then "Box 2".."Box 10" (from add_boxes.py).
Usage: python stack_boxes.py [base] [box ...]
       python stack_boxes.py "Box 1" "Box 5" "Box 2"
Every target is checked for reachability before anything moves. Ends at home with
the pen active again.
"""
import sys

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL, ITEM_TYPE_FRAME
from robodk.robomath import Mat, transl, invH

BOX = 50.0          # mm, cube edge
CLEARANCE = 100.0   # mm, carried box bottom stays this far above the finished tower
APPROACH = 100.0    # mm, approach height above a grasp/place point

args = sys.argv[1:]
base_name = args[0] if args else 'Box 1'
names = args[1:] if len(args) > 1 else [f'Box {i}' for i in range(2, 11)]

RDK = Robolink()
robot = RDK.Item('', ITEM_TYPE_ROBOT)
frame = RDK.Item('Draw Frame', ITEM_TYPE_FRAME)
pen = RDK.Item('Tool', ITEM_TYPE_TOOL)
picker = RDK.Item('Picker', ITEM_TYPE_TOOL)
if not (robot.Valid() and frame.Valid() and picker.Valid()):
    raise SystemExit("Picker or Draw Frame missing: run pick_box_demo.py first.")

base = RDK.Item(base_name)
boxes = [RDK.Item(n) for n in names]
missing = [n for n, b in zip([base_name] + names, [base] + boxes) if not b.Valid()]
if missing:
    raise SystemExit(f"Missing boxes: {missing}. Run add_boxes.py first.")

bx, by = base.Pose().Pos()[0], base.Pose().Pos()[1]
tower_height = BOX * (len(boxes) + 1)
grasp = BOX / 2                                   # TCP at the middle of a box
travel_z = tower_height + CLEARANCE + grasp       # TCP height while carrying

home = robot.JointsHome()
robot.setPoseFrame(frame)
robot.setPoseTool(picker)
orient = invH(frame.Pose()) * robot.SolveFK(home) * picker.PoseTool()
orient[0:3, 3] = Mat([0, 0, 0])


def at(x, y, z):
    return transl(x, y, z) * orient


# ---- plan and check every target before moving
plan = []
for level, box in enumerate(boxes, start=1):
    x, y, z0 = box.Pose().Pos()
    place_z = level * BOX + grasp
    plan.append((box, x, y, z0 + grasp, place_z))
    for pose in (at(x, y, z0 + grasp), at(x, y, travel_z), at(bx, by, travel_z),
                 at(bx, by, place_z), at(bx, by, place_z + APPROACH)):
        if not robot.SolveIK(pose).list():
            raise SystemExit(f"{box.Name()}: a target is not reachable; nothing moved.")
print(f"Plan OK: {len(boxes)} boxes onto {base_name} at ({bx:.0f}, {by:.0f}) mm, "
      f"final tower {tower_height:.0f} mm, carry height {travel_z:.0f} mm")

try:
    for level, (box, x, y, pick_z, place_z) in enumerate(plan, start=1):
        robot.MoveJ(at(x, y, pick_z + APPROACH))
        robot.MoveL(at(x, y, pick_z))
        got = picker.AttachClosest()
        if not got.Valid() or got.Name() != box.Name():
            raise RuntimeError(f"Expected {box.Name()}, gripped {got.Name() if got.Valid() else 'nothing'}")
        robot.MoveL(at(x, y, travel_z))           # straight up, clear of the other boxes
        robot.MoveL(at(bx, by, travel_z))         # straight across, above the tower
        robot.MoveL(at(bx, by, place_z))          # straight down onto the tower
        picker.DetachAll(frame)
        robot.MoveL(at(bx, by, travel_z))
        z = box.Pose().Pos()[2]
        print(f"Level {level + 1:2d}: {box.Name():7s} stacked, bottom at z = {z:.0f} mm", flush=True)
    print(f"DONE: tower of {len(boxes) + 1} boxes on {base_name}. Collisions: {RDK.Collisions()}")
finally:
    robot.MoveJ(home)
    robot.setPoseTool(pen)
    print("Robot back at home; pen is the active tool again.")
