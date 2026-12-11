"""
Build a simple pick-and-place work cell in RoboDK via the Python API.

Layout (top view, mm, robot base at origin):

        y
        ^
        |   [PLACE TABLE]  (x=650, y=+450)
        |
 ROBOT  o   [ PILLAR ]     (x=650, y=0)      <- obstacle
        |
        |   [PICK TABLE]   (x=650, y=-450)   <- 4 boxes on top
        +-------------------------------> x

Usage:
  1. Start RoboDK, create a new station, load ONE robot from the online library.
  2. pip install robodk
  3. python build_station.py
"""

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, COLLISION_ON
from robodk.robomath import Mat, transl, eye

RDK = Robolink()

# ---------------------------------------------------------------- parameters
TABLE_SIZE = (500, 600, 750)      # x, y, height (mm)
TABLE_TOP = 40                    # thickness of the table top
PICK_TABLE_POS = (650, -450)
PLACE_TABLE_POS = (650, 450)
PILLAR_SIZE = (150, 150, 1400)    # taller than the tables -> real obstacle
PILLAR_POS = (650, 0)
BOX_SIZE = (80, 80, 80)
N_BOXES = 4
TOOL_LENGTH = 150                 # simple gripper TCP offset (mm)
import os
STATION_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pick_place_cell.rdk")


# ---------------------------------------------------------------- helpers
def box_triangles(sx, sy, sz):
    """Return a 3xN matrix of triangle vertices for a box (0..sz in z, centred in x/y)."""
    x0, x1 = -sx / 2, sx / 2
    y0, y1 = -sy / 2, sy / 2
    z0, z1 = 0, sz
    v = [
        [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],  # bottom 0-3
        [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1],  # top    4-7
    ]
    faces = [
        (0, 2, 1), (0, 3, 2),  # bottom
        (4, 5, 6), (4, 6, 7),  # top
        (0, 1, 5), (0, 5, 4),  # front
        (2, 3, 7), (2, 7, 6),  # back
        (1, 2, 6), (1, 6, 5),  # right
        (3, 0, 4), (3, 4, 7),  # left
    ]
    pts = [v[i] for f in faces for i in f]
    return Mat(pts).tr()


def add_box(name, size, parent, pose, color):
    """Create a box-shaped object under `parent` at `pose`."""
    # AddShape's 2nd argument merges geometry into an existing *object*;
    # passing a frame fails. Create the object first, then attach it to the frame.
    obj = RDK.AddShape(box_triangles(*size))
    obj.setParent(parent)
    obj.setName(name)
    obj.setPose(pose)
    obj.setColor(color)
    return obj


def add_frame(name, parent, pose):
    frame = RDK.AddFrame(name, parent)
    frame.setPose(pose)
    return frame


def remove_if_exists(name):
    item = RDK.Item(name)
    if item.Valid():
        item.Delete()


# ---------------------------------------------------------------- build
robot = RDK.Item("", ITEM_TYPE_ROBOT)
if not robot.Valid():
    raise SystemExit("Load a robot from the RoboDK library first.")
station = RDK.ActiveStation()

# clean re-runs
for n in ["Pick Table Frame", "Place Table Frame", "Obstacle Frame"]:
    remove_if_exists(n)

# Tables: legs ignored for simplicity, modelled as a solid block
for frame_name, (x, y), color in [
    ("Pick Table Frame", PICK_TABLE_POS, [0.6, 0.45, 0.3, 1]),
    ("Place Table Frame", PLACE_TABLE_POS, [0.6, 0.45, 0.3, 1]),
]:
    f = add_frame(frame_name, station, transl(x, y, 0))
    add_box(frame_name.replace(" Frame", ""), TABLE_SIZE, f, eye(), color)
    # frame on the table top -> place parts relative to this
    add_frame(frame_name.replace("Frame", "Top"), f, transl(0, 0, TABLE_SIZE[2]))

# Obstacle pillar
obst = add_frame("Obstacle Frame", station, transl(*PILLAR_POS, 0))
add_box("Pillar", PILLAR_SIZE, obst, eye(), [0.8, 0.1, 0.1, 0.7])

# Boxes on the pick table, in a row along y
pick_top = RDK.Item("Pick Table Top")
colors = [[0.1, 0.4, 0.9, 1], [0.1, 0.7, 0.2, 1], [0.95, 0.75, 0.1, 1], [0.6, 0.2, 0.8, 1]]
spacing = 120
for i in range(N_BOXES):
    y = (i - (N_BOXES - 1) / 2) * spacing
    add_box(f"Box {i + 1}", BOX_SIZE, pick_top, transl(0, y, 0), colors[i % len(colors)])

# Simple gripper TCP (replace later with a real gripper from the library)
if not RDK.Item("Gripper").Valid():
    tool = robot.AddTool(transl(0, 0, TOOL_LENGTH), "Gripper")

# Collision checking on (configure the collision map in Tools -> Collision map)
RDK.setCollisionActive(COLLISION_ON)

RDK.Save(STATION_FILE)
print(f"Station built and saved as {STATION_FILE}")
