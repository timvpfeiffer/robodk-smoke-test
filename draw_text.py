"""Write a short text on the drawing plate with the pen, as single strokes (plotter style).

For RoboDK's "Drawing with ABB IRB 4600-20/2.50" station. Draws onto the current
Drawing Board without clearing it, inside a strip of the plate that must be free of boxes.
Usage: python draw_text.py "Hello mehdi!" [x_top] [x_bottom]
  x_top..x_bottom: strip across the plate in Draw Frame x (mm), default 130..350.
Supported characters: A few letters (see FONT), space and "!".
"""
import math
import sys

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL, ITEM_TYPE_FRAME, ITEM_TYPE_OBJECT
from robodk.robomath import Mat, transl, invH

TEXT = sys.argv[1] if len(sys.argv) > 1 else "Hello mehdi!"
X_TOP = float(sys.argv[2]) if len(sys.argv) > 2 else 130.0
X_BOTTOM = float(sys.argv[3]) if len(sys.argv) > 3 else 350.0
PLATE_Y = 2000.0
Y_MARGIN = 150.0
BOX_CLEARANCE = 80.0      # mm between the strip and any box edge
STEP = 10.0               # mm between pen dots (matches the 'pixel' object)
APPROACH = 100.0
SPACING = 0.15            # gap between letters, in cap heights
COLOR = [1, 1, 1, 1]


def arc(cx, cy, rx, ry, a0, a1, n=24):
    """Points on an ellipse, angles in degrees, y down (screen style)."""
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


# Single-stroke glyphs: (width, [strokes]); units of cap height, (0,0) top-left, y down, baseline y=1.
XH = 0.45  # top of lowercase letters
FONT = {
    'H': (0.6, [[(0, 0), (0, 1)], [(0.6, 0), (0.6, 1)], [(0, 0.5), (0.6, 0.5)]]),
    'e': (0.5, [[(0, 0.725), (0.5, 0.725)] + arc(0.25, 0.725, 0.25, 0.275, 0, 315)[1:]]),
    'l': (0.2, [[(0.1, 0), (0.1, 1)]]),
    'o': (0.5, [arc(0.25, 0.725, 0.25, 0.275, 0, 360, 32)]),
    'm': (0.6, [[(0, 1), (0, XH)], arc(0.15, 0.6, 0.15, 0.15, 180, 0, 12) + [(0.3, 1)],
                arc(0.45, 0.6, 0.15, 0.15, 180, 0, 12) + [(0.6, 1)]]),
    'h': (0.5, [[(0, 0), (0, 1)], arc(0.25, 0.7, 0.25, 0.25, 180, 0, 16) + [(0.5, 1)]]),
    'd': (0.5, [arc(0.25, 0.725, 0.25, 0.275, 0, 360, 32), [(0.5, 0), (0.5, 1)]]),
    'i': (0.2, [[(0.1, XH), (0.1, 1)], [(0.1, 0.27), (0.1, 0.31)]]),
    '!': (0.2, [[(0.1, 0), (0.1, 0.75)], [(0.1, 0.92), (0.1, 0.96)]]),
    ' ': (0.4, []),
}

missing = sorted({c for c in TEXT if c not in FONT})
if missing:
    raise SystemExit(f"No glyph for: {missing}. Supported: {''.join(sorted(FONT))!r}")

# ---- layout: text runs along the plate's long axis (y), letters stand in x
width_units = sum(FONT[c][0] for c in TEXT) + SPACING * (len(TEXT) - 1)
cap = min(X_BOTTOM - X_TOP, (PLATE_Y - 2 * Y_MARGIN) / width_units)
y_start = (PLATE_Y - width_units * cap) / 2

strokes, u = [], 0.0
for c in TEXT:
    w, glyph = FONT[c]
    for s in glyph:
        strokes.append([(X_TOP + v * cap, y_start + (u + gx) * cap) for gx, v in s])
    u += w + SPACING


def resample(points):
    """Points every STEP mm along a polyline."""
    out = [points[0]]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(d / STEP))
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(1, n + 1)]
    return out


strokes = [resample(s) for s in strokes]
print(f"Text {TEXT!r}: cap height {cap:.0f} mm, plate y {y_start:.0f}..{y_start + width_units * cap:.0f} mm, "
      f"x {X_TOP:.0f}..{X_TOP + cap:.0f} mm, {len(strokes)} strokes, {sum(map(len, strokes))} dots", flush=True)

# ---- station
RDK = Robolink()
robot = RDK.Item('', ITEM_TYPE_ROBOT)
frame = RDK.Item('Draw Frame', ITEM_TYPE_FRAME)
pen = RDK.Item('Tool', ITEM_TYPE_TOOL)
board = RDK.Item('Drawing Board', ITEM_TYPE_OBJECT)
pixel = RDK.Item('pixel')
if not all(i.Valid() for i in (robot, frame, pen, board, pixel)):
    raise SystemExit("Open the 'Drawing with ABB IRB 4600' station first.")
if RDK.SimulationSpeed() <= 0:
    raise SystemExit("Simulation is paused (speed 0); resume it first.")

# ---- guard: no box near the strip
for item in RDK.ItemList(ITEM_TYPE_OBJECT):
    n = item.Name()
    if (n.startswith('Box ') or n == 'Pick Box') and item.Parent().Name() == 'Draw Frame':
        bx, by, _ = item.Pose().Pos()
        if X_TOP - BOX_CLEARANCE - 25 < bx < X_TOP + cap + BOX_CLEARANCE + 25 and \
                y_start - BOX_CLEARANCE - 25 < by < y_start + width_units * cap + BOX_CLEARANCE + 25:
            raise SystemExit(f"{n} at ({bx:.0f}, {by:.0f}) is in or near the text strip; nothing drawn.")

home = robot.JointsHome().tolist()
if abs(home[4]) < 5:
    home[4] = 90.0
robot.setPoseFrame(frame)
robot.setPoseTool(pen)
orient = invH(frame.Pose()) * robot.SolveFK(home) * pen.PoseTool()
orient[0:3, 3] = Mat([0, 0, 0])


def pose(x, y, z=0.0):
    return transl(x, y, z) * orient


# ---- guard: corners reachable
xs = [p[0] for s in strokes for p in s]
ys = [p[1] for s in strokes for p in s]
for x, y in [(min(xs), min(ys)), (min(xs), max(ys)), (max(xs), min(ys)), (max(xs), max(ys))]:
    if not robot.SolveIK(pose(x, y)).list():
        raise SystemExit(f"({x:.0f}, {y:.0f}) is out of reach; nothing drawn.")

pixel.Recolor(COLOR)
try:
    robot.MoveJ(home)
    for i, s in enumerate(strokes, 1):
        robot.MoveJ(pose(*s[0]) * transl(0, 0, -APPROACH))
        for x, y in s:
            robot.MoveL(pose(x, y))
            board.AddGeometry(pixel, transl(x, y, 0))
        robot.MoveL(pose(*s[-1]) * transl(0, 0, -APPROACH))
        print(f"stroke {i}/{len(strokes)} done", flush=True)
finally:
    robot.MoveJ(home)
print(f"DONE: wrote {TEXT!r}; robot back at home. Collisions: {RDK.Collisions()}")
