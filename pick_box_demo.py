"""Add a small box on the drawing plate and a two-finger "Picker" tool to the robot,
then test a pick: grasp the box, lift it, set it back down, return home.

For RoboDK's example station "Drawing with ABB IRB 4600-20/2.50".
Re-runnable: removes the box and picker from a previous run first.
At the end the pen ("Tool") is the active tool again, so draw_svg.py keeps working.
"""
from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL, ITEM_TYPE_FRAME
from robodk.robomath import Mat, transl, invH

BOX = 50.0                      # mm, cube edge
BOX_POS = (500.0, 1750.0)       # mm, on the plate in Draw Frame (away from the drawing)
PEN_TCP = 283.0                 # mm, pen length from the flange (read from the station)
TCP_Z = PEN_TCP + 60.0          # picker TCP: 60 mm beyond the pen tip, so the pen clears the box
LIFT = 150.0                    # mm, how high to lift the box
APPROACH = 100.0                # mm, approach height above the grasp point

RDK = Robolink()


def block(x0, x1, y0, y1, z0, z1):
    """3xN triangle list for an axis-aligned block."""
    v = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
         [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]
    faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (3, 0, 4), (3, 4, 7)]
    return [v[i] for f in faces for i in f]


def shape(points, color):
    obj = RDK.AddShape(Mat(points).tr())
    obj.setColor(color)
    return obj


robot = RDK.Item('', ITEM_TYPE_ROBOT)
frame = RDK.Item('Draw Frame', ITEM_TYPE_FRAME)
pen = RDK.Item('Tool', ITEM_TYPE_TOOL)
if not (robot.Valid() and frame.Valid() and pen.Valid()):
    raise SystemExit("Open the 'Drawing with ABB IRB 4600' station first.")

# ---- clean re-runs
for name in ['Pick Box', 'Picker']:
    item = RDK.Item(name)
    if item.Valid():
        item.Delete()

# ---- the box, standing on the plate (plate surface = z 0 in Draw Frame)
h = BOX / 2
box = shape(block(-h, h, -h, h, 0, BOX), [0.95, 0.55, 0.1, 1])
box.setParent(frame)
box.setPose(transl(BOX_POS[0], BOX_POS[1], 0))
box.setName('Pick Box')
print(f"Box: {BOX:.0f} mm cube at {BOX_POS} on the plate")

# ---- the picker tool: TCP between the fingertips, geometry in flange coordinates
picker = robot.AddTool(transl(0, 0, TCP_Z), 'Picker')
finger_x = h + 3                                    # 3 mm gap to the box on each side
parts = [
    block(-30, 30, -30, 30, 0, TCP_Z - 63),          # body, covers the pen
    block(-finger_x - 10, finger_x + 10, -20, 20, TCP_Z - 63, TCP_Z - 53),  # palm
    block(-finger_x - 10, -finger_x, -20, 20, TCP_Z - 53, TCP_Z + 10),      # left finger
    block(finger_x, finger_x + 10, -20, 20, TCP_Z - 53, TCP_Z + 10),        # right finger
]
for pts in parts:
    tmp = shape(pts, [0.3, 0.3, 0.35, 1])
    picker.AddGeometry(tmp, transl(0, 0, 0))
    tmp.Delete()
print(f"Picker tool added: TCP {TCP_Z:.0f} mm from the flange, finger gap {2 * finger_x:.0f} mm")
print("Collisions after setup:", RDK.Collisions())

# ---- pick test
home = robot.JointsHome()
robot.setPoseFrame(frame)
robot.setPoseTool(picker)
# tool pointing at the plate, same orientation as the drawing script uses
orient = invH(frame.Pose()) * robot.SolveFK(home) * picker.PoseTool()
orient[0:3, 3] = Mat([0, 0, 0])


def at(z):
    return transl(BOX_POS[0], BOX_POS[1], z) * orient


grasp_z = h  # TCP at the middle of the box
try:
    robot.MoveJ(at(grasp_z + APPROACH))
    robot.MoveL(at(grasp_z))
    picked = picker.AttachClosest()
    print("Attached:", picked.Name() if picked.Valid() else "nothing")
    robot.MoveL(at(grasp_z + LIFT))
    print(f"Lifted {LIFT:.0f} mm; box parent is now: {box.Parent().Name()}")
    robot.MoveL(at(grasp_z))
    picker.DetachAll(frame)
    print(f"Set down; box parent is back to: {box.Parent().Name()}")
    robot.MoveL(at(grasp_z + APPROACH))
finally:
    robot.MoveJ(home)
    robot.setPoseTool(pen)
    print("Robot back at home; pen is the active tool again.")
