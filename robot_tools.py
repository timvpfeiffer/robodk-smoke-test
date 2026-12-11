"""Robot tools with safety guards for the RoboDK drawing/pick-and-place station.

Plain Python functions: usable from mcp_server.py, from a direct LLM tool loop,
or from a test script. Every function returns a short plain-text result.
Refusals raise ToolRefused with a sentence a language model can act on.

Station: RoboDK example "Drawing with ABB IRB 4600-20/2.50", plus the
"Picker" tool (pick_box_demo.py) and boxes (add_boxes.py).
"""
import colorsys
import os
import random
import subprocess
import sys
import threading

from robodk.robolink import Robolink, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL, ITEM_TYPE_FRAME, ITEM_TYPE_OBJECT
from robodk.robomath import Mat, transl, invH

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- limits
BOX = 50.0                       # mm, cube edge
PLATE_X, PLATE_Y = 1000.0, 2000.0
EDGE_MARGIN = 60.0               # mm, box centre to plate edge
MIN_GAP = 90.0                   # mm, between box centres on the plate (fingers need room)
MAX_HEIGHT = 650.0               # mm, highest allowed box top above the plate
CLEARANCE = 100.0                # mm, carried box stays this far above everything
APPROACH = 100.0                 # mm
SPEED_RANGE = (0.5, 5.0)         # allowed simulation speed factors
MAX_MOTION_CALLS = 30            # per server session; restart the server to reset
DRAW_TIMEOUT_S = 300

_lock = threading.Lock()
_motion_calls = 0
_rdk = None


class ToolRefused(Exception):
    """A guard refused the request; nothing moved."""


# ---------------------------------------------------------------- station access
def _station():
    """Return (RDK, robot, frame, picker, pen) or refuse with a clear reason."""
    global _rdk
    if _rdk is None:
        _rdk = Robolink()
    rdk = _rdk
    robot = rdk.Item('', ITEM_TYPE_ROBOT)
    frame = rdk.Item('Draw Frame', ITEM_TYPE_FRAME)
    pen = rdk.Item('Tool', ITEM_TYPE_TOOL)
    picker = rdk.Item('Picker', ITEM_TYPE_TOOL)
    if not (robot.Valid() and frame.Valid() and pen.Valid()):
        raise ToolRefused(f"The active RoboDK station is '{rdk.ActiveStation().Name()}', not the drawing "
                          "station. Ask the operator to switch to 'Drawing with ABB IRB 4600'.")
    return rdk, robot, frame, picker, pen


def _check_simulation(rdk):
    speed = rdk.SimulationSpeed()
    if speed <= 0:
        raise ToolRefused("The RoboDK simulation is paused (speed 0). Ask the operator to resume it, "
                          "or call set_speed with a value between 0.5 and 5.")


def _count_motion():
    global _motion_calls
    if _motion_calls >= MAX_MOTION_CALLS:
        raise ToolRefused(f"Motion limit reached ({MAX_MOTION_CALLS} motion tool calls this session). "
                          "Stop and report to the operator.")
    _motion_calls += 1


def _color_name(rgb):
    r, g, b = rgb[:3]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    if s < 0.2:
        return 'white' if v > 0.8 else 'grey' if v > 0.3 else 'black'
    names = [(15, 'red'), (40, 'orange'), (65, 'yellow'), (80, 'yellow-green'), (135, 'green'),
             (170, 'mint'), (200, 'cyan'), (250, 'blue'), (280, 'violet'), (320, 'purple'), (345, 'pink'), (360, 'red')]
    deg = h * 360
    return next(n for limit, n in names if deg <= limit)


def _boxes(rdk, frame):
    """All boxes on the plate: name -> dict(x, y, z, item, color)."""
    out = {}
    for item in rdk.ItemList(ITEM_TYPE_OBJECT):
        name = item.Name()
        if not (name.startswith('Box ') or name == 'Pick Box'):
            continue
        if item.Parent().Name() != 'Draw Frame':
            continue
        x, y, z = item.Pose().Pos()
        out[name] = {'x': x, 'y': y, 'z': z, 'item': item, 'color': _color_name(item.Color())}
    return out


def _on_top_of(boxes, name):
    """Names of boxes sitting directly above `name`."""
    b = boxes[name]
    return [n for n, o in boxes.items() if n != name and abs(o['x'] - b['x']) < BOX / 2
            and abs(o['y'] - b['y']) < BOX / 2 and o['z'] > b['z'] + 1]


def _get_box(boxes, name):
    if name not in boxes:
        listed = ', '.join(sorted(boxes, key=lambda n: (len(n), n))) or 'none'
        raise ToolRefused(f"There is no box called '{name}'. Boxes on the plate: {listed}.")
    return boxes[name]


class _Motion:
    """Picker motion helpers in Draw Frame coordinates (TCP between the fingertips)."""

    def __init__(self, robot, frame, picker):
        self.robot, self.frame, self.picker = robot, frame, picker
        self.home = robot.JointsHome()
        robot.setPoseFrame(frame)
        robot.setPoseTool(picker)
        o = invH(frame.Pose()) * robot.SolveFK(self.home) * picker.PoseTool()
        o[0:3, 3] = Mat([0, 0, 0])
        self.orient = o

    def pose(self, x, y, z):
        return transl(x, y, z) * self.orient

    def check(self, points):
        for x, y, z in points:
            if not self.robot.SolveIK(self.pose(x, y, z)).list():
                raise ToolRefused(f"Point ({x:.0f}, {y:.0f}, {z:.0f}) mm is out of the robot's reach; nothing moved.")

    def carry(self, item, src, dst, travel_z, frame):
        """Pick item at src (x, y, box bottom z) and set it down at dst."""
        g = BOX / 2
        sx, sy, sz = src
        dx, dy, dz = dst
        self.robot.MoveJ(self.pose(sx, sy, sz + g + APPROACH))
        self.robot.MoveL(self.pose(sx, sy, sz + g))
        got = self.picker.AttachClosest()
        if not got.Valid() or got.Name() != item.Name():
            if got.Valid():
                self.picker.DetachAll(frame)
            raise ToolRefused(f"Gripped '{got.Name() if got.Valid() else 'nothing'}' instead of '{item.Name()}'; released it.")
        self.robot.MoveL(self.pose(sx, sy, travel_z))
        self.robot.MoveL(self.pose(dx, dy, travel_z))
        self.robot.MoveL(self.pose(dx, dy, dz + g))
        self.picker.DetachAll(frame)
        self.robot.MoveL(self.pose(dx, dy, travel_z))


def _guarded(fn):
    """Run a motion tool: one controller, healthy simulation, call cap, always home + pen."""
    def wrapper(*args, **kwargs):
        if not _lock.acquire(blocking=False):
            raise ToolRefused("Another robot command is still running. Wait for it to finish.")
        try:
            rdk, robot, frame, picker, pen = _station()
            _check_simulation(rdk)
            _count_motion()
            try:
                return fn(rdk, robot, frame, picker, pen, *args, **kwargs)
            finally:
                robot.MoveJ(robot.JointsHome())
                robot.setPoseTool(pen)
        finally:
            _lock.release()
    wrapper.__name__, wrapper.__doc__ = fn.__name__, fn.__doc__
    return wrapper


# ---------------------------------------------------------------- tools
def list_station() -> str:
    """Describe the station: robot, tools, simulation speed and every box on the plate
    (name, colour, position in mm, and what is stacked on it). Read-only."""
    rdk, robot, frame, picker, pen = _station()
    boxes = _boxes(rdk, frame)
    lines = [f"Robot: {robot.Name()}. Picker tool: {'yes' if picker.Valid() else 'missing'}. "
             f"Simulation speed: {rdk.SimulationSpeed():g}. Collisions: {rdk.Collisions()}.",
             f"Plate: x 0..{PLATE_X:.0f} mm, y 0..{PLATE_Y:.0f} mm. Boxes are {BOX:.0f} mm cubes."]
    if not boxes:
        lines.append("No boxes on the plate.")
    for name in sorted(boxes, key=lambda n: (len(n), n)):
        b = boxes[name]
        above = sorted(_on_top_of(boxes, name), key=lambda n: boxes[n]['z'])
        level = int(round(b['z'] / BOX)) + 1
        extra = f", directly under {above[0]}" if above else ", nothing on top"
        lines.append(f"- {name}: {b['color']}, at ({b['x']:.0f}, {b['y']:.0f}) mm, level {level}{extra}")
    return "\n".join(lines)


@_guarded
def pick_place(rdk, robot, frame, picker, pen, box: str, x: float, y: float) -> str:
    """Pick one box and place it on the plate at (x, y) mm. The box must have nothing on top,
    and the spot must be free and inside the plate."""
    if not picker.Valid():
        raise ToolRefused("The Picker tool is missing. Run pick_box_demo.py first.")
    boxes = _boxes(rdk, frame)
    b = _get_box(boxes, box)
    if _on_top_of(boxes, box):
        raise ToolRefused(f"{box} has {', '.join(_on_top_of(boxes, box))} on top. Move those first.")
    if not (EDGE_MARGIN <= x <= PLATE_X - EDGE_MARGIN and EDGE_MARGIN <= y <= PLATE_Y - EDGE_MARGIN):
        raise ToolRefused(f"({x:.0f}, {y:.0f}) is outside the usable plate area "
                          f"x {EDGE_MARGIN:.0f}..{PLATE_X - EDGE_MARGIN:.0f}, y {EDGE_MARGIN:.0f}..{PLATE_Y - EDGE_MARGIN:.0f} mm.")
    for n, o in boxes.items():
        if n != box and (o['x'] - x) ** 2 + (o['y'] - y) ** 2 < MIN_GAP ** 2:
            raise ToolRefused(f"The spot ({x:.0f}, {y:.0f}) is too close to {n} at ({o['x']:.0f}, {o['y']:.0f}); "
                              f"keep at least {MIN_GAP:.0f} mm between box centres.")
    top = max([o['z'] + BOX for o in boxes.values()] + [BOX])
    travel = top + CLEARANCE + BOX / 2
    m = _Motion(robot, frame, picker)
    g = BOX / 2
    m.check([(b['x'], b['y'], b['z'] + g), (b['x'], b['y'], travel), (x, y, travel), (x, y, g)])
    m.carry(b['item'], (b['x'], b['y'], b['z']), (x, y, 0.0), travel, frame)
    return f"Placed {box} at ({x:.0f}, {y:.0f}) mm on the plate."


@_guarded
def stack(rdk, robot, frame, picker, pen, base: str, boxes: list[str]) -> str:
    """Stack the listed boxes, in order, on top of the base box. Each box must have nothing on top.
    The tower may not get higher than 650 mm."""
    if not picker.Valid():
        raise ToolRefused("The Picker tool is missing. Run pick_box_demo.py first.")
    if not boxes:
        raise ToolRefused("No boxes given to stack.")
    if base in boxes or len(set(boxes)) != len(boxes):
        raise ToolRefused("Each box may appear once, and the base may not be in the list.")
    allb = _boxes(rdk, frame)
    bb = _get_box(allb, base)
    for n in boxes:
        _get_box(allb, n)
    under = _on_top_of(allb, base)
    if under:
        raise ToolRefused(f"{base} already has {', '.join(under)} on top; pick the top box as base.")
    final_top = bb['z'] + BOX * (len(boxes) + 1)
    if final_top > MAX_HEIGHT:
        raise ToolRefused(f"The tower would be {final_top:.0f} mm high; the limit is {MAX_HEIGHT:.0f} mm.")
    # boxes may sit on each other only if the upper one is moved first
    for i, n in enumerate(boxes):
        blockers = [o for o in _on_top_of(allb, n) if o not in boxes[:i]]
        if blockers:
            raise ToolRefused(f"{n} has {', '.join(blockers)} on top. Move those first.")
    top = max([o['z'] + BOX for o in allb.values()] + [final_top])
    travel = top + CLEARANCE + BOX / 2
    m = _Motion(robot, frame, picker)
    g = BOX / 2
    pts = []
    for i, n in enumerate(boxes, start=1):
        o = allb[n]
        pts += [(o['x'], o['y'], o['z'] + g), (o['x'], o['y'], travel), (bb['x'], bb['y'], bb['z'] + i * BOX + g)]
    pts.append((bb['x'], bb['y'], travel))
    m.check(pts)
    for i, n in enumerate(boxes, start=1):
        o = allb[n]
        m.carry(o['item'], (o['x'], o['y'], o['z']), (bb['x'], bb['y'], bb['z'] + i * BOX), travel, frame)
    n = len(boxes)
    levels = int(round(final_top / BOX))
    return f"Stacked {n} box{'es' if n != 1 else ''} on {base}; the tower is now {levels} boxes ({final_top:.0f} mm) high."


def add_boxes(count: int = 10, seed: int | None = None) -> str:
    """Replace Box 1..Box N with `count` new 50 mm boxes in different colours at random free spots
    on the plate (1 to 15). Does not move the robot."""
    if not 1 <= count <= 15:
        raise ToolRefused("count must be between 1 and 15.")
    if not _lock.acquire(blocking=False):
        raise ToolRefused("Another robot command is still running. Wait for it to finish.")
    try:
        rdk, robot, frame, picker, pen = _station()
        for name, b in _boxes(rdk, frame).items():
            if name.startswith('Box '):
                b['item'].Delete()
        taken = [(b['x'], b['y']) for b in _boxes(rdk, frame).values()]
        rng = random.Random(seed)
        pos, tries = [], 0
        while len(pos) < count:
            tries += 1
            if tries > 20000:
                raise ToolRefused(f"Only {len(pos)} boxes fit with the spacing rules; ask for fewer.")
            x = rng.uniform(80, PLATE_X - 80)
            y = rng.uniform(80, PLATE_Y - 80)
            if all((x - a) ** 2 + (y - c) ** 2 >= 150 ** 2 for a, c in taken + pos):
                pos.append((x, y))
        hues = [i / count for i in range(count)]
        rng.shuffle(hues)
        h = BOX / 2
        v = [[-h, -h, 0], [h, -h, 0], [h, h, 0], [-h, h, 0], [-h, -h, BOX], [h, -h, BOX], [h, h, BOX], [-h, h, BOX]]
        faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
                 (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (3, 0, 4), (3, 4, 7)]
        geom = Mat([v[i] for f in faces for i in f]).tr()
        for i, ((x, y), hue) in enumerate(zip(pos, hues), start=1):
            obj = rdk.AddShape(geom)
            obj.setParent(frame)
            obj.setPose(transl(x, y, 0))
            obj.setColor(list(colorsys.hsv_to_rgb(hue, 0.85, 0.95)) + [1])
            obj.setName(f'Box {i}')
        return f"Placed {count} boxes on the plate.\n" + list_station()
    finally:
        _lock.release()


@_guarded
def draw_svg(rdk, robot, frame, picker, pen, file: str = "") -> str:
    """Draw an SVG image on the plate with the pen (clears the previous drawing).
    `file` is a local .svg path or an https URL ending in .svg; empty draws the RoboDK logo."""
    if file and not (file.startswith('https://') and file.endswith('.svg')) and not os.path.isfile(file):
        raise ToolRefused(f"SVG file not found: {file}")
    cmd = [sys.executable, os.path.join(HERE, 'draw_svg.py')] + ([file] if file else [])
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=DRAW_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        raise ToolRefused(f"Drawing did not finish within {DRAW_TIMEOUT_S} s and was stopped.")
    if r.returncode != 0 or 'DONE' not in r.stdout:
        raise ToolRefused("Drawing failed: " + (r.stderr or r.stdout).strip().splitlines()[-1])
    paths = next((l for l in r.stdout.splitlines() if l.startswith('SVG loaded')), '')
    return f"Drawing finished ({paths.replace('SVG loaded: ', '')})."


@_guarded
def move_home(rdk, robot, frame, picker, pen) -> str:
    """Move the robot to its home position."""
    return "Robot is at home."


def set_speed(factor: float) -> str:
    """Set the simulation speed factor (0.5 to 5; 1 = real time). Does not move the robot."""
    lo, hi = SPEED_RANGE
    if not lo <= factor <= hi:
        raise ToolRefused(f"Speed must be between {lo} and {hi}.")
    rdk = _station()[0]
    rdk.setSimulationSpeed(factor)
    return f"Simulation speed set to {factor:g}."
