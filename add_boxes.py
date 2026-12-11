"""Place N cubes (same size as "Pick Box") at random spots on the drawing plate,
each with its own colour. Re-runnable: removes "Box 1".."Box N" from a previous run.

Plate: x 0..1000, y 0..2000 mm in Draw Frame, surface at z = 0.
Boxes keep MIN_GAP between centres (so the picker grips only one) and stay
clear of the plate edges and of "Pick Box".
Usage: python add_boxes.py [count] [seed]
"""
import colorsys
import random
import sys

from robodk.robolink import Robolink, ITEM_TYPE_FRAME
from robodk.robomath import Mat, transl

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else None
BOX = 50.0
PLATE_X, PLATE_Y = 1000.0, 2000.0
MARGIN = 80.0       # mm from the plate edge to a box centre
MIN_GAP = 150.0     # mm between box centres

RDK = Robolink()
frame = RDK.Item('Draw Frame', ITEM_TYPE_FRAME)
if not frame.Valid():
    raise SystemExit("Open the 'Drawing with ABB IRB 4600' station first.")


def block(x0, x1, y0, y1, z0, z1):
    v = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
         [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]
    faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (3, 0, 4), (3, 4, 7)]
    return [v[i] for f in faces for i in f]


# remove boxes from an earlier run
for i in range(1, 100):
    old = RDK.Item(f'Box {i}')
    if old.Valid() and old.Parent().Name() == 'Draw Frame':
        old.Delete()

# positions to keep clear of: the existing Pick Box, if any
taken = []
pick_box = RDK.Item('Pick Box')
if pick_box.Valid() and pick_box.Parent().Name() == 'Draw Frame':
    p = pick_box.Pose().Pos()
    taken.append((p[0], p[1]))

rng = random.Random(SEED)
positions = []
tries = 0
while len(positions) < N:
    tries += 1
    if tries > 20000:
        raise SystemExit(f"Could only fit {len(positions)} boxes; lower the count or MIN_GAP.")
    x = rng.uniform(MARGIN, PLATE_X - MARGIN)
    y = rng.uniform(MARGIN, PLATE_Y - MARGIN)
    if all((x - a) ** 2 + (y - b) ** 2 >= MIN_GAP ** 2 for a, b in taken + positions):
        positions.append((x, y))

# evenly spread hues, shuffled, so every box has a clearly different colour
hues = [i / N for i in range(N)]
rng.shuffle(hues)

h = BOX / 2
geometry = Mat(block(-h, h, -h, h, 0, BOX)).tr()
for i, ((x, y), hue) in enumerate(zip(positions, hues), start=1):
    r, g, b = colorsys.hsv_to_rgb(hue, 0.85, 0.95)
    obj = RDK.AddShape(geometry)
    obj.setParent(frame)
    obj.setPose(transl(x, y, 0))
    obj.setColor([r, g, b, 1])
    obj.setName(f'Box {i}')
    print(f"Box {i:2d}: ({x:6.0f}, {y:6.0f}) mm  colour #{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}")

print(f"{N} boxes placed on the plate. Collisions: {RDK.Collisions()}")
