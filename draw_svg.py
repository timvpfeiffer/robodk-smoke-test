"""Copy of the Python program "Draw" from RoboDK's example station
"Drawing with ABB IRB 4600-20/2.50": draws an SVG image on the Drawing Board.

Changes from the original:
- no pick prompts: uses the first robot and the frame "Draw Frame" by name
- progress prints, so a run from the terminal shows where it is
- the SVG is saved next to this script, not in RoboDK's working folder
"""
from robodk import robolink, robomath
import os
import sys
import urllib.request

import svgpathtools as spt

#-------------------------------------------
# Settings
IMAGE_FILE = sys.argv[1] if len(sys.argv) > 1 else "https://robodk.com/files/upload/robodk-logo.svg"  # URL or local .svg path (or pass as argument)

BOARD_WIDTH, BOARD_HEIGHT = 2000, 1000  # Size of the image. The image will be scaled keeping its aspect ratio
BOARD_BACKGROUND_COLOR = [0, 0, 0, 1]  # Background of the drawing board (R, G, B, A)

DEFAULT_PATH_COLOR = '#FFFFFF'  # Default drawing colors for path with no styling (should contrast with the background!)
USE_STYLE_COLOR = True
PREFER_STROKE_OVER_FILL_COLOR = True  # Prefer using a path stroke color over a path fill color

TCP_KEEP_TANGENCY = False  # Set to True to keep the tangency along the path
APPROACH = 100.0  # mm, approach distance for each path

MM_X_PIXEL = 10.0  # mm, the path will be cut depending on the pixel size. If this value is changed it is recommended to scale the pixel object.

HERE = os.path.dirname(os.path.abspath(__file__))

#-------------------------------------------
# Load the SVG file
if IMAGE_FILE.startswith('http') and IMAGE_FILE.endswith('.svg'):
    local = os.path.join(HERE, "drawing.svg")
    urllib.request.urlretrieve(IMAGE_FILE, local)
    IMAGE_FILE = local

if not os.path.exists(os.path.abspath(IMAGE_FILE)):
    raise SystemExit(f"SVG file not found: {IMAGE_FILE}")

paths, path_attribs, svg_attribs = spt.svg2paths2(IMAGE_FILE)
print(f"SVG loaded: {len(paths)} paths", flush=True)

# Scale the SVG to fit in the desired drawing area
# 1. Find the bounding area
xmin, xmax, ymin, ymax = 9e9, 0, 9e9, 0
for path in paths:
    _xmin, _xmax, _ymin, _ymax = path.bbox()
    xmin = min(_xmin, xmin)
    xmax = max(_xmax, xmax)
    ymin = min(_ymin, ymin)
    ymax = max(_ymax, ymax)
bbox_height, bbox_width = ymax - ymin, xmax - xmin

# 2. Scale the SVG file and recenter it to the drawing board
SCALE = min(BOARD_HEIGHT / bbox_height, BOARD_WIDTH / bbox_width)
svg_height, svg_width = bbox_height * SCALE, bbox_width * SCALE
svg_height_min, svg_width_min = ymin * SCALE, xmin * SCALE
TRANSLATE = complex((BOARD_WIDTH - svg_width) / 2 - svg_width_min, (BOARD_HEIGHT - svg_height) / 2 - svg_height_min)

#-------------------------------------------
# Get RoboDK Items
RDK = robolink.Robolink()
RDK.setSelection([])

robot = RDK.Item('', robolink.ITEM_TYPE_ROBOT)
tool = robot.getLink(robolink.ITEM_TYPE_TOOL)
if not robot.Valid() or not tool.Valid():
    raise SystemExit("No robot with a tool found in the active station.")

frame = RDK.Item('Draw Frame', robolink.ITEM_TYPE_FRAME)  # Reference frame for the drawing
pixel_ref = RDK.Item('pixel')  # Reference object to paint
if not frame.Valid() or not pixel_ref.Valid():
    raise SystemExit("'Draw Frame' or 'pixel' not found. Open the RoboDK drawing example station.")
print(f"robot: {robot.Name()} | tool: {tool.Name()} | frame: {frame.Name()}", flush=True)

RDK.Render(False)

board_draw = RDK.Item('Drawing Board')  # Drawing board
if board_draw.Valid() and board_draw.Type() == robolink.ITEM_TYPE_OBJECT:
    board_draw.Delete()
board_250mm = RDK.Item('Whiteboard 250mm')
board_250mm.setVisible(False)
board_250mm.Copy()
board_draw = frame.Paste()
board_draw.setVisible(True, False)
board_draw.setName('Drawing Board')
board_draw.Scale([BOARD_HEIGHT / 250, BOARD_WIDTH / 250, 1])  # adjust the board size to the image size (scale)
board_draw.setColor(BOARD_BACKGROUND_COLOR)
RDK.setSelection([])

RDK.Render(True)
print("board ready", flush=True)

#-------------------------------------------
# Initialize the robot
home_joints = robot.JointsHome().tolist()
if abs(home_joints[4]) < 5:
    home_joints[4] = 90.0

robot.setPoseFrame(frame)
robot.setPoseTool(tool)
robot.MoveJ(home_joints)

# Get the target orientation depending on the tool orientation at home position
orient_frame2tool = robomath.invH(frame.Pose()) * robot.SolveFK(home_joints) * tool.Pose()
orient_frame2tool[0:3, 3] = robomath.Mat([0, 0, 0])

#-------------------------------------------
RDK.ShowMessage(f"Drawing {IMAGE_FILE}..", False)

for path_count, (path, attrib) in enumerate(zip(paths, path_attribs)):
    styles = {}

    if 'style' not in attrib:
        if 'fill' in attrib:
            styles['fill'] = attrib['fill']
        if 'stroke' in attrib:
            styles['stroke'] = attrib['stroke']
    else:
        for style in attrib['style'].split(';'):
            style_pair = style.split(':')
            if len(style_pair) != 2:
                continue
            styles[style_pair[0].strip()] = style_pair[1].strip()

    if 'fill' in styles and not styles['fill'].startswith('#'):
        styles.pop('fill')
    if 'stroke' in styles and not styles['stroke'].startswith('#'):
        styles.pop('stroke')

    hex_color = DEFAULT_PATH_COLOR
    if USE_STYLE_COLOR:
        if PREFER_STROKE_OVER_FILL_COLOR:
            if 'stroke' in styles:
                hex_color = styles['stroke']
            elif 'fill' in styles:
                hex_color = styles['fill']
        else:
            if 'fill' in styles:
                hex_color = styles['fill']
            elif 'stroke' in styles:
                hex_color = styles['stroke']

    draw_color = spt.misctools.hex2rgb(hex_color)
    draw_color = [round(x / 255, 4) for x in draw_color]

    if 'id' in attrib:
        RDK.ShowMessage(f"Drawing {attrib['id']} with color {hex_color}", False)
    else:
        RDK.ShowMessage(f"Drawing path {path_count} with color {hex_color}", False)
    print(f"path {path_count + 1}/{len(paths)} color {hex_color}", flush=True)

    approach_done = False
    prev_point = None
    for segment in path.scaled(SCALE).translated(TRANSLATE):
        segment_len = segment.length()
        steps = int(segment_len / MM_X_PIXEL)
        if steps < 1:
            continue

        for i in range(steps + 1):
            t = 1.0
            if i < steps:
                # We need this check to prevent numerical accuracy going over 1, as t must be bound to [0,1]
                i_len = segment_len * i / steps
                t = segment.ilength(i_len)

            point = segment.point(t)
            py, px = point.real, point.imag

            pa = 0
            if prev_point:
                v = point - prev_point
                norm_v = robomath.sqrt(v.real * v.real + v.imag * v.imag)
                v = v / norm_v if norm_v > 1e-6 else complex(1, 0)
                pa = robomath.atan2(v.real, v.imag)

            if not approach_done and i == 0:
                # Safe approach to the first target
                target0 = robomath.transl(px, py, 0) * orient_frame2tool * robomath.rotz(pa)
                target0_app = target0 * robomath.transl(0, 0, -APPROACH)
                robot.MoveJ(target0_app)
                approach_done = True
                continue

            point_pose = robomath.transl(px, py, 0) * robomath.rotz(pa)
            robot_pose = robomath.transl(px, py, 0) * orient_frame2tool if not TCP_KEEP_TANGENCY else point_pose * orient_frame2tool

            robot.MoveL(robot_pose)

            pixel_ref.Recolor(draw_color)
            board_draw.AddGeometry(pixel_ref, point_pose)

            prev_point = point

    # Safe retract from the last target
    if approach_done:
        target_app = robot_pose * robomath.transl(0, 0, -APPROACH)
        robot.MoveL(target_app)

robot.MoveJ(home_joints)
RDK.ShowMessage(f"Done drawing {IMAGE_FILE}!", False)
print("DONE: drawing finished, robot back at home", flush=True)
