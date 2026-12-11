"""Pick "Pick Box" with the "Picker" tool and place it on the other side of the plate.

Run pick_box_demo.py first (it creates the box and the picker).
"The other side" mirrors the box along the plate's long axis (y: 0..2000 mm in Draw Frame).
Running it again moves the box back. Ends at home with the pen active again.
"""
from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL, ITEM_TYPE_FRAME
from robodk.robomath import Mat, transl, invH

PLATE_LENGTH = 2000.0   # mm, plate size along y in Draw Frame
BOX = 50.0              # mm, cube edge (as created by pick_box_demo.py)
LIFT = 150.0            # mm, carry height above the grasp point
APPROACH = 100.0        # mm

RDK = Robolink()
robot = RDK.Item('', ITEM_TYPE_ROBOT)
frame = RDK.Item('Draw Frame', ITEM_TYPE_FRAME)
pen = RDK.Item('Tool', ITEM_TYPE_TOOL)
picker = RDK.Item('Picker', ITEM_TYPE_TOOL)
box = RDK.Item('Pick Box')
if not (robot.Valid() and frame.Valid() and picker.Valid() and box.Valid()):
    raise SystemExit("Box or Picker missing: run pick_box_demo.py first.")

x, y = box.Pose().Pos()[0], box.Pose().Pos()[1]
target = (x, PLATE_LENGTH - y)
print(f"Box now at ({x:.0f}, {y:.0f}) mm -> placing at ({target[0]:.0f}, {target[1]:.0f}) mm")

home = robot.JointsHome()
robot.setPoseFrame(frame)
robot.setPoseTool(picker)
orient = invH(frame.Pose()) * robot.SolveFK(home) * picker.PoseTool()
orient[0:3, 3] = Mat([0, 0, 0])
grasp_z = BOX / 2


def at(px, py, z):
    return transl(px, py, z) * orient


# check every target is reachable before moving anything
for px, py in [(x, y), target]:
    for z in (grasp_z, grasp_z + LIFT):
        if not robot.SolveIK(at(px, py, z)).list():
            raise SystemExit(f"Target ({px:.0f}, {py:.0f}, z={z:.0f}) is not reachable; nothing moved.")

try:
    robot.MoveJ(at(x, y, grasp_z + APPROACH))
    robot.MoveL(at(x, y, grasp_z))
    picked = picker.AttachClosest()
    if not picked.Valid() or picked.Name() != 'Pick Box':
        raise RuntimeError(f"Expected to grip 'Pick Box', got: {picked.Name() if picked.Valid() else 'nothing'}")
    print("Picked:", picked.Name())
    robot.MoveL(at(x, y, grasp_z + LIFT))
    robot.MoveJ(at(*target, grasp_z + LIFT))      # carry across at lift height
    robot.MoveL(at(*target, grasp_z))
    picker.DetachAll(frame)
    p = box.Pose().Pos()
    print(f"Placed: box now at ({p[0]:.0f}, {p[1]:.0f}, {p[2]:.0f}) mm in {box.Parent().Name()}")
    robot.MoveL(at(*target, grasp_z + APPROACH))
finally:
    robot.MoveJ(home)
    robot.setPoseTool(pen)
    print("Robot back at home; pen is the active tool again.")
