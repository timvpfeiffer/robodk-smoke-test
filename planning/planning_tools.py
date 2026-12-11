"""Planning tools for the cell pre-planning smoke test (backlog epic E6).

A planning model (here: Claude Code acting as the frontier model) calls these tools
stage by stage: find_robots / find_grippers -> build_cell -> check_reach -> simulate ->
cycle_time -> save, or select_cheapest for price-driven selection. Works in its own RoboDK
station 'Planning smoke test'; the drawing station is left untouched.
Positions are in mm in the robot base frame.

Templates: 'case_packing' (boxes from an infeed into a carton) and 'machine_tending'
(blanks from a tray through a machine door into a vise, finished parts to an output tray).

Lessons built in (see two_robot_handover.py): joint targets solved near a ready pose that is
computed per cell, collision checking on during simulation, clean rebuild between attempts.
"""
import json
import os
import time

from robodk.robolink import (Robolink, ITEM_TYPE_STATION, ITEM_TYPE_ROBOT, ITEM_TYPE_TOOL,
                             COLLISION_ON, StoppedError, FEATURE_OBJECT_MESH)
from robodk.robomath import Mat, transl, rotx, eye, invH

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'output')
STATION = 'Planning smoke test'
CATALOG = json.load(open(os.path.join(HERE, 'catalog.json')))
GAP = 1.0             # mm: parts are set down / gripped with 1 mm air, so touching is not a collision
_rdk = None


# ---------------------------------------------------------------- catalog tools
def find_robots(payload_kg: float, reach_mm: float) -> list:
    """Robots that carry payload_kg and reach reach_mm, cheapest first."""
    hits = [r for r in CATALOG['robots'] if r['payload_kg'] >= payload_kg and r['reach_mm'] >= reach_mm]
    return sorted(hits, key=lambda r: r['price_eur'])


def rejected_on_paper(payload_kg: float, reach_mm: float) -> list:
    """Catalog robots that fail the paper check, with the reason."""
    out = []
    for r in sorted(CATALOG['robots'], key=lambda r: r['price_eur']):
        why = [f"payload {r['payload_kg']:g} < {payload_kg:g} kg"] if r['payload_kg'] < payload_kg else []
        why += [f"reach {r['reach_mm']} < {reach_mm:g} mm"] if r['reach_mm'] < reach_mm else []
        if why:
            out.append((r['id'], r['price_eur'], ', '.join(why)))
    return out


def find_grippers(part: dict, gap_mm: float, wall_margin_mm: float) -> list:
    """Grippers that can handle the part; each with a reason. gap_mm / wall_margin_mm: free space
    beside the part where fingers would go (between parts, to walls or fixtures)."""
    out = []
    for g in CATALOG['grippers']:
        if part['kg'] > g['max_load_kg']:
            out.append((g['id'], False, f"part {part['kg']} kg > max load {g['max_load_kg']} kg"))
        elif 'min_top_mm' in g and min(part['l'], part['w']) < g['min_top_mm']:
            out.append((g['id'], False, f"top surface smaller than {g['min_top_mm']} mm pad"))
        elif 'max_width_mm' in g and min(part['l'], part['w']) > g['max_width_mm']:
            out.append((g['id'], False, f"part wider than {g['max_width_mm']} mm stroke"))
        elif min(gap_mm, wall_margin_mm) < g['side_clearance_mm']:
            out.append((g['id'], False, f"needs {g['side_clearance_mm']} mm beside the part, layout leaves "
                                        f"{min(gap_mm, wall_margin_mm):g} mm"))
        else:
            out.append((g['id'], True, g['needs']))
    return out


# ---------------------------------------------------------------- station helpers
def _link():
    global _rdk
    if _rdk is None:
        _rdk = Robolink()
    return _rdk


def _station(create=False):
    rdk = _link()
    for st in rdk.ItemList(ITEM_TYPE_STATION):
        if st.Name() == STATION:
            rdk.setActiveStation(st)
            return st
    if not create:
        raise RuntimeError("No planning station yet; call build_cell first.")
    return rdk.AddStation(STATION)


def _walk(item):
    for c in item.Childs():
        yield c
        yield from _walk(c)


def _cell():
    st = _station()
    items = list(_walk(st))
    robot = next(i for i in items if i.Type() == ITEM_TYPE_ROBOT)
    tool = next(i for i in items if i.Type() == ITEM_TYPE_TOOL)
    plan = json.load(open(os.path.join(OUT, 'plan.json')))
    return st, robot, tool, robot.Parent(), plan, {i.Name(): i for i in items}


def _block(x0, x1, y0, y1, z0, z1):
    v = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
         [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]
    faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (3, 0, 4), (3, 4, 7)]
    return [v[i] for f in faces for i in f]


def _shape(pts, color, parent, name, pose=None):
    obj = _link().AddShape(Mat(pts).tr())
    obj.setParent(parent)
    obj.setColor(color)
    obj.setName(name)
    obj.setPose(pose if pose is not None else eye(4))
    return obj


def _pose(x, y, z):
    return transl(x, y, z) * rotx(3.141592653589793)   # tool pointing down, tool x = base x


def _add_gripper(robot, grip, part_w):
    """Simple gripper geometry in flange coordinates; TCP at the grip point."""
    rdk = _link()
    L = grip['length_mm']
    tool = robot.AddTool(transl(0, 0, L), grip['name'])
    if grip['id'].startswith('vacuum'):
        parts = [_block(-35, 35, -35, 35, 0, L - 20), _block(-40, 40, -40, 40, L - 20, L)]
    else:                                   # two fingers along tool x, closed on the part, 3 mm air
        fx = part_w / 2 + 3
        parts = [_block(-30, 30, -30, 30, 0, L - 63), _block(-fx - 10, fx + 10, -20, 20, L - 63, L - 53),
                 _block(-fx - 10, -fx, -20, 20, L - 53, L + 10), _block(fx, fx + 10, -20, 20, L - 53, L + 10)]
    for pts in parts:
        tmp = rdk.AddShape(Mat(pts).tr())
        tool.AddGeometry(tmp, eye(4))
        tmp.Delete()
    return tool


# ---------------------------------------------------------------- build
def build_cell(plan: dict) -> str:
    """(Re)build the cell from a plan using its template ('case_packing' default or 'machine_tending').
    Computes all targets and a ready pose; stores everything in output/plan.json."""
    os.makedirs(OUT, exist_ok=True)
    rdk = _link()
    st = _station(create=True)
    for c in st.Childs():                       # clean rebuild
        c.Delete()
    robot_spec = next(r for r in CATALOG['robots'] if r['id'] == plan['robot_id'])
    grip = next(g for g in CATALOG['grippers'] if g['id'] == plan['gripper_id'])
    if not robot_spec['file']:
        raise RuntimeError(f"{robot_spec['name']} is not on disk; download it from the RoboDK library first.")
    robot = rdk.AddFile(os.path.expanduser(robot_spec['file']), st)
    base = robot.Parent()
    part = plan.get('box') or plan['part']
    tool = _add_gripper(robot, grip, part['l'])
    # optional pedestal: the cell floor sits robot_height mm below the robot base
    H = plan.get('robot_height', 0)
    floor = base
    if H:
        floor = rdk.AddFrame('Cell floor', base)
        floor.setPose(transl(0, 0, -H))
        _shape(_block(-60, 60, -60, 60, -H, -30), [0.3, 0.3, 0.32, 1], base, 'Pedestal')   # slim column, 30 mm air below the robot base
    if plan.get('template', 'case_packing') == 'machine_tending':
        summary = _build_machine_tending(plan, floor)
    else:
        summary = _build_case_packing(plan, floor)
    if H:                                       # targets were computed in floor coordinates
        plan['_seq'] = [[(s[0], s[1], s[2], s[3] - H) if s[0] in ('J', 'L') else s for s in steps]
                        for steps in plan['_seq']]
        plan['_ready_point'][2] -= H
        if '_door' in plan:
            plan['_door'][3] -= H
            plan['_door'][4] -= H
        summary += f" Robot on a {H} mm pedestal."
    plan['_floor_z'] = -H
    # ready pose: tool down above the middle of the work area, IK branch nearest the robot's home.
    # No silent fallback: if the point is unreachable, say so (plan_motion then picks a ready pose).
    ready = robot.SolveIK(_pose(*plan['_ready_point']), robot.JointsHome(), tool.PoseTool()).list()
    if len(ready) >= 6:
        plan['_ready'] = ready
    else:
        plan['_ready'] = robot_spec['ready_joints']
        summary += f" WARNING: ready point {[round(v) for v in plan['_ready_point']]} unreachable; catalog pose used."
    robot.setJoints(plan['_ready'])
    json.dump(plan, open(os.path.join(OUT, 'plan.json'), 'w'), indent=1)
    return f"Built '{STATION}': {robot.Name()} + {grip['name']}; {summary} Collisions at rest: {rdk.Collisions()}"


def _build_case_packing(plan, base):
    b, pat, ct, inf = plan['box'], plan['pattern'], plan['carton'], plan['infeed']
    n = pat['nx'] * pat['ny']
    ys = [inf['y0'] + i * inf['pitch'] for i in range(n)]
    _shape(_block(inf['x'] - 120, inf['x'] + 120, min(ys) - 90, max(ys) + 90, -40, 0),
           [0.55, 0.55, 0.6, 1], base, 'Infeed table')
    picks = []
    for i, y in enumerate(ys, start=1):
        _shape(_block(-b['l'] / 2, b['l'] / 2, -b['w'] / 2, b['w'] / 2, 0, b['h']), [0.8, 0.6, 0.35, 1],
               base, f'Box {i}', transl(inf['x'], y, 0))
        picks.append([inf['x'], y, b['h'] + GAP])
    t, H, m, gap = ct['wall'], ct['height'], ct['margin'], pat['gap']
    ix = pat['nx'] * b['l'] + (pat['nx'] - 1) * gap + 2 * m
    iy = pat['ny'] * b['w'] + (pat['ny'] - 1) * gap + 2 * m
    hx, hy = ix / 2, iy / 2
    pts = (_block(-hx - t, hx + t, -hy - t, hy + t, 0, t) + _block(-hx - t, -hx, -hy - t, hy + t, t, H)
           + _block(hx, hx + t, -hy - t, hy + t, t, H) + _block(-hx, hx, -hy - t, -hy, t, H)
           + _block(-hx, hx, hy, hy + t, t, H))
    _shape(pts, [0.75, 0.6, 0.4, 1], base, 'Carton', transl(ct['x'], ct['y'], 0))
    places = []
    for j in range(pat['ny']):
        for i in range(pat['nx']):
            places.append([ct['x'] + (i - (pat['nx'] - 1) / 2) * (b['l'] + gap),
                           ct['y'] + (j - (pat['ny'] - 1) / 2) * (b['w'] + gap), t + 1 + b['h'] + GAP])
    tz = max(H, b['h']) + b['h'] + 60
    seq = []
    for k, (p, q) in enumerate(zip(picks, places), start=1):
        name = f'Box {k}'
        seq.append([('J', p[0], p[1], tz), ('L', *p), ('ON', name), ('L', p[0], p[1], tz),
                    ('J', q[0], q[1], tz), ('L', *q), ('OFF', name), ('L', q[0], q[1], tz)])
    plan['_seq'], plan['_parts'] = seq, [f'Box {k}' for k in range(1, n + 1)]
    plan['_check'] = {'container': 'Carton', 'targets': places}
    plan['_ready_point'] = [(inf['x'] + ct['x']) / 2, (sum(ys) / n + ct['y']) / 2, tz + 100]
    return f"{n} boxes on the infeed, carton inner {ix:.0f} x {iy:.0f} x {H - t:.0f} mm at ({ct['x']}, {ct['y']})."


def _build_machine_tending(plan, base):
    p, mc, tr = plan['part'], plan['machine'], plan['trays']
    l, w, h = p['l'], p['w'], p['h']
    n = tr['nx'] * tr['ny']
    # machine housing: front wall at x = mx with a door opening, side/back walls, roof; machine table + vise inside
    mx, my, D, W, Hm, t = mc['front_x'], mc['y'], mc['depth'], mc['width'], mc['height'], 20
    ow, oz0, oz1 = mc['door_width'], mc['door_z0'], mc['door_z1']
    z0 = -300
    grey = [0.7, 0.72, 0.75, 1]
    walls = (_block(mx, mx + t, my - W / 2, my - ow / 2, z0, Hm) + _block(mx, mx + t, my + ow / 2, my + W / 2, z0, Hm)
             + _block(mx, mx + t, my - ow / 2, my + ow / 2, z0, oz0) + _block(mx, mx + t, my - ow / 2, my + ow / 2, oz1, Hm)
             + _block(mx + D - t, mx + D, my - W / 2, my + W / 2, z0, Hm)
             + _block(mx, mx + D, my - W / 2, my - W / 2 + t, z0, Hm) + _block(mx, mx + D, my + W / 2 - t, my + W / 2, z0, Hm)
             + _block(mx, mx + D, my - W / 2, my + W / 2, Hm, Hm + t))
    _shape(walls, grey, base, 'Machine housing')
    vx, vy, vz = mx + mc['vise_depth'], my, mc['vise_z']          # vz = top of vise base
    _shape(_block(mx + t, mx + D - t, my - W / 2 + t, my + W / 2 - t, z0, vz - 60), [0.4, 0.42, 0.45, 1], base, 'Machine table')
    jaw = 40
    vise = (_block(vx - 50, vx + 50, vy - w / 2 - 1 - jaw, vy + w / 2 + 1 + jaw, vz - 60, vz)          # vise base
            + _block(vx - 50, vx + 50, vy - w / 2 - 1 - jaw, vy - w / 2 - 1, vz, vz + h)               # fixed jaw
            + _block(vx - 50, vx + 50, vy + w / 2 + 1, vy + w / 2 + 1 + jaw, vz, vz + h))              # moving jaw
    _shape(vise, [0.25, 0.35, 0.6, 1], base, 'Vise')
    # trays left (input) and right (output) of the robot
    slots = {}
    for name, (cx, cy) in (('In', tr['in']), ('Out', tr['out'])):
        xs = [cx + (i - (tr['nx'] - 1) / 2) * tr['pitch'] for i in range(tr['nx'])]
        ys = [cy + (j - (tr['ny'] - 1) / 2) * tr['pitch'] for j in range(tr['ny'])]
        _shape(_block(min(xs) - 70, max(xs) + 70, min(ys) - 70, max(ys) + 70, -20, 0), [0.5, 0.5, 0.55, 1], base, f'{name} tray')
        slots[name] = [(x, y) for y in ys for x in xs]
    for k, (x, y) in enumerate(slots['In'], start=1):
        _shape(_block(-l / 2, l / 2, -w / 2, w / 2, 0, h), [0.85, 0.85, 0.9, 1], base, f'Part {k}', transl(x, y, 0))
    tz = tr.get('travel_z', h * 1.5 + 100)  # travel height above trays
    zin = vz + h + 30 + h / 2              # height inside the machine: part bottom 30 mm above the jaws
    front = mx - mc.get('approach', 200)   # waypoint in front of the door
    up = mc.get('transfer_up', 100)        # transfer position: this far above the door waypoint
    grip_v = vz + GAP + h / 2              # TCP at part centre, part on the vise base
    seq = []
    for k, ((ix, iy), (ox, oy)) in enumerate(zip(slots['In'], slots['Out']), start=1):
        name = f'Part {k}'
        seq.append([('J', ix, iy, tz), ('L', ix, iy, h / 2 + GAP), ('ON', name), ('L', ix, iy, tz),
                    ('J', front, vy, zin + up), ('L', front, vy, zin),                              # transfer position
                    ('L', vx, vy, zin), ('L', vx, vy, grip_v), ('OFF', name),                        # clamp
                    ('L', vx, vy, zin), ('L', front, vy, zin), ('MACHINE', name),                    # machining
                    ('L', vx, vy, zin), ('L', vx, vy, grip_v), ('ON', name), ('L', vx, vy, zin),     # unclamp
                    ('L', front, vy, zin), ('L', front, vy, zin + up),                              # transfer position
                    ('J', ox, oy, tz), ('L', ox, oy, h / 2 + GAP), ('OFF', name),
                    ('L', ox, oy, tz)])
    plan['_seq'], plan['_parts'] = seq, [f'Part {k}' for k in range(1, n + 1)]
    plan['_door'] = [mx, my - ow / 2, my + ow / 2, oz0, oz1]          # front x, y range, z range (floor coords)
    plan['_check'] = {'container': None, 'targets': [[x, y, h / 2 + GAP] for x, y in slots['Out']]}
    plan['_ready_point'] = [front, vy, zin + up]
    return (f"{n} blanks in the input tray; machine front wall at x={mx}, door {ow} x {oz1 - oz0} mm, "
            f"vise {mc['vise_depth']} mm behind the front wall at ({vx}, {vy}, {vz}).")


# ---------------------------------------------------------------- checks
def check_reach() -> str:
    """IK check for every target point, near the ready pose."""
    st, robot, tool, base, plan, _ = _cell()
    bad, n = [], 0
    for steps in plan['_seq']:
        for s in steps:
            if s[0] in ('J', 'L'):
                n += 1
                j = robot.SolveIK(_pose(*s[1:]), plan['_ready'], tool.PoseTool(), eye(4)).list()
                if len(j) < 6:
                    bad.append([round(v) for v in s[1:]])
    return f"{n} points checked, {len(bad)} out of reach" + (f": {bad[:6]}" if bad else ".")


def simulate() -> str:
    """Run the whole sequence with collision checking on; stop at the first collision."""
    st, robot, tool, base, plan, items = _cell()
    rdk = _link()
    rdk.setCollisionActive(COLLISION_ON)
    if rdk.Collisions():
        return f"Collision at rest: {[i.Name() for i in rdk.CollisionItems()]}; nothing moved."
    robot.setPoseFrame(base)
    robot.setPoseTool(tool)
    robot.MoveJ(plan['_ready'])
    t0, step = time.time(), None
    jplan = plan.get('_jplan')
    try:
        for p_i, steps in enumerate(plan['_seq']):
            for s_i, step in enumerate(steps):
                kind = step[0]
                if kind == 'J':
                    robot.MoveJ(jplan[p_i][s_i] if jplan else
                                robot.SolveIK(_pose(*step[1:]), robot.Joints(), tool.PoseTool(), eye(4)))
                elif kind == 'L':
                    robot.MoveL(jplan[p_i][s_i] if jplan else _pose(*step[1:]))
                elif kind == 'ON':
                    items[step[1]].setParentStatic(tool)
                elif kind == 'OFF':
                    items[step[1]].setParentStatic(base)
                elif kind == 'MACHINE':
                    items[step[1]].setColor([0.55, 0.75, 0.95, 1])     # "machined" = blue-ish
        step = ['J', 'final return to the ready pose']
        robot.MoveJ(plan['_ready'])
    except StoppedError:
        hit = [i.Name() for i in rdk.CollisionItems()]
        return f"STOPPED at step {step}: collision between {hit}."
    ok = 0
    for name, tgt in zip(plan['_parts'], plan['_check']['targets']):
        x, y, z = (base.PoseAbs().inv() * items[name].PoseAbs()).Pos()
        ok += abs(x - tgt[0]) < 1 and abs(y - tgt[1]) < 1 and items[name].Parent().Name() == base.Name()
    return (f"Simulation OK: {ok} of {len(plan['_parts'])} parts at their final targets, collisions "
            f"{rdk.Collisions()}, sim wall time {time.time() - t0:.0f} s.")


def cycle_time(speed_mm_s: float = 500, speed_deg_s: float = 120, parts: int = 0, machining_s: float = 0) -> str:
    """Build a RoboDK program with the same moves (first `parts` parts; 0 = all) and let RoboDK estimate
    time and path validity. Gripper on/off = 0.2 s; MACHINE = machining_s (0: robot time only)."""
    st, robot, tool, base, plan, items = _cell()
    rdk = _link()
    old = items.get('CellProgram')
    if old is not None:
        old.Delete()
    prog = rdk.AddProgram('CellProgram', robot)
    prog.setPoseFrame(base)
    prog.setPoseTool(tool)
    prog.setSpeed(speed_mm_s, speed_deg_s)
    prog.MoveJ(plan['_ready'])
    seqs = plan['_seq'][:parts] if parts else plan['_seq']
    jplan = plan.get('_jplan')
    for p_i, steps in enumerate(seqs):
        for s_i, s in enumerate(steps):
            if s[0] in ('J', 'L'):
                j = (jplan[p_i][s_i] if jplan else
                     robot.SolveIK(_pose(*s[1:]), plan['_ready'], tool.PoseTool(), eye(4)))
                (prog.MoveJ if s[0] == 'J' else prog.MoveL)(j)
            elif s[0] in ('ON', 'OFF'):
                prog.setDO('GRIPPER', 1 if s[0] == 'ON' else 0)
                prog.Pause(200)
            elif machining_s:
                prog.Pause(int(machining_s * 1000))
    prog.MoveJ(plan['_ready'])
    ins, t, dist, ok, msg = prog.Update(COLLISION_ON)
    n = len(seqs)
    return (f"Program 'CellProgram': {ins:.0f} instructions, estimated {t:.1f} s for {n} part(s) "
            f"({t / n:.1f} s per part) at {speed_mm_s} mm/s, path valid {ok * 100:.0f} %. {msg}")


def save(name: str = 'cell', restore_station: str = 'Drawing with ABB IRB 4600') -> str:
    """Save the station and a screenshot to output/<name>.rdk/.png, then switch back to the drawing station."""
    st = _station()
    rdk = _link()
    rdk_file, png = os.path.join(OUT, f'{name}.rdk'), os.path.join(OUT, f'{name}.png')
    rdk.Save(rdk_file, st)
    shot = rdk.Cam2D_Snapshot(png, None)
    for s in rdk.ItemList(ITEM_TYPE_STATION):
        if s.Name().startswith(restore_station):
            rdk.setActiveStation(s)
    return f"Saved {rdk_file} ({os.path.getsize(rdk_file) // 1024} KB); screenshot {'saved' if shot else 'failed'}."


# ---------------------------------------------------------------- price-driven selection
def select_cheapest(plan: dict, payload_kg: float, reach_mm: float, clearance: tuple) -> str:
    """Goal: the cheapest robot + gripper that passes every check (paper specs, reach in the real
    layout, collision-free simulation). Tries candidates in order of total price, stops at the first
    that passes, and reports why every cheaper option was rejected. clearance = (gap_mm, margin_mm)."""
    lines = [f"Cheaper robots rejected on paper: {r[0]} (EUR {r[1]:,}): {r[2]}"
             for r in rejected_on_paper(payload_kg, reach_mm)]
    part = plan.get('box') or plan['part']
    verdicts = find_grippers(part, *clearance)
    lines += [f"Gripper {gid} rejected: {why}" for gid, ok, why in verdicts if not ok]
    ok_ids = {gid for gid, ok, _ in verdicts if ok}
    grippers = sorted([g for g in CATALOG['grippers'] if g['id'] in ok_ids], key=lambda g: g['price_eur'])
    if not grippers:
        return "\n".join(lines + ["No gripper in the catalog suits this part and layout."])
    combos = sorted(((r, g) for r in find_robots(payload_kg, reach_mm) for g in grippers
                     if part['kg'] + g['weight_kg'] <= r['payload_kg']),
                    key=lambda c: c[0]['price_eur'] + c[1]['price_eur'])
    for r, g in combos:
        tag = f"{r['id']} + {g['id']} (EUR {r['price_eur'] + g['price_eur']:,})"
        if not r['file']:
            lines.append(f"SKIPPED {tag}: robot model not on disk; download it from the RoboDK library to test it.")
            continue
        build_cell(dict(plan, robot_id=r['id'], gripper_id=g['id']))
        reach = check_reach()
        if ' 0 out of reach' not in reach:
            lines.append(f"REJECTED {tag}: {reach}")
            continue
        motion = plan_motion()
        if 'FAILED' in motion:
            lines.append(f"REJECTED {tag}: {motion.splitlines()[-1]}")
            continue
        sim = simulate()
        if not sim.startswith('Simulation OK'):
            lines.append(f"REJECTED {tag}: {sim}")
            continue
        lines.append(f"CHOSEN {tag}: cheapest option that passes reach and collision-free simulation.")
        return "\n".join(lines)
    lines.append("No catalog option passed; widen the catalog or change the layout.")
    return "\n".join(lines)


# ---------------------------------------------------------------- geometry from RoboDK + motion planning
def _mesh_points(item):
    pts, i = [], 0
    while i < 50:
        r = item.GetPoints(FEATURE_OBJECT_MESH, i)
        pp = r[0] if isinstance(r, tuple) else r
        if not pp:
            break
        pts += [q[:3] for q in pp]
        i += 1
    return pts


def bbox(item, base):
    """Bounding box [xmin, ymin, zmin, xmax, ymax, zmax] of an object in the robot base frame,
    computed from its RoboDK mesh (works for library models too, not only for our own shapes)."""
    T = invH(base.PoseAbs()) * item.PoseAbs()
    xs = [(T * transl(*q)).Pos() for q in _mesh_points(item)]
    return [min(c[k] for c in xs) for k in range(3)] + [max(c[k] for c in xs) for k in range(3)]


def fit_check() -> str:
    """Dimension checks from RoboDK geometry, before any motion: door vs gripper + part, reach ratio,
    trays in the way. Returns numbers and a verdict per check."""
    st, robot, tool, base, plan, items = _cell()
    spec = next(r for r in CATALOG['robots'] if r['id'] == plan['robot_id'])
    raw = _mesh_points(tool)                    # tool geometry in flange coordinates
    gx, gy, gz = (max(abs(q[0]) for q in raw), max(abs(q[1]) for q in raw), max(q[2] for q in raw))
    part = plan.get('box') or plan['part']
    out = [f"Gripper (from RoboDK mesh): {2 * gx:.0f} x {2 * gy:.0f} mm, {gz:.0f} mm from flange to finger tips."]
    if 'Machine housing' not in items:
        return "\n".join(out + ["No machine in this cell; nothing else to check."])
    mb, vb = bbox(items['Machine housing'], base), bbox(items['Vise'], base)
    fx, y0, y1, z0, z1 = plan['_door']
    need = max(2 * gx, part['w'])
    side = (y1 - y0 - need) / 2
    out.append(f"Machine (from RoboDK mesh): x {mb[0]:.0f}..{mb[3]:.0f}, y {mb[1]:.0f}..{mb[4]:.0f}, "
               f"z {mb[2]:.0f}..{mb[5]:.0f} mm. Door {y1 - y0:.0f} x {z1 - z0:.0f} mm.")
    out.append(f"{'OK' if side >= 50 else 'TOO TIGHT'}: gripper with part needs {need:.0f} mm width, "
               f"{side:.0f} mm free on each side of the door (want >= 50).")
    vc = [(vb[0] + vb[3]) / 2, (vb[1] + vb[4]) / 2, vb[5]]
    dist = (vc[0] ** 2 + vc[1] ** 2 + vc[2] ** 2) ** 0.5
    ratio = dist / spec['reach_mm']
    out.append(f"{'OK' if 0.35 <= ratio <= 0.85 else 'POOR'}: vise top centre {dist:.0f} mm from the robot base = "
               f"{ratio * 100:.0f} % of the {spec['reach_mm']} mm reach (want 35-85 %).")
    for name in ('In tray', 'Out tray'):
        tb = bbox(items[name], base)
        in_path = tb[0] < fx and tb[3] > 0 and tb[1] < y1 and tb[4] > y0
        out.append(f"{'IN THE WAY' if in_path else 'OK'}: {name} x {tb[0]:.0f}..{tb[3]:.0f}, "
                   f"y {tb[1]:.0f}..{tb[4]:.0f} mm{' (between robot and door)' if in_path else ''}.")
    return "\n".join(out)


def plan_motion(margin: float = 80, min_link_height: float = 100) -> str:
    """Choose one arm pose per target from all IK solutions, using link positions from RoboDK:
    no link (treated as ~margin mm thick) inside the machine except through the door window, no link lower than
    min_link_height above the cell floor, joints within limits; among valid poses, the one closest
    to the previous pose. Then test every path segment for collisions (MoveJ_Test / MoveL_Test);
    a failing joint move gets a lift-over via point. Stores the joint plan for simulate()."""
    st, robot, tool, base, plan, items = _cell()
    rdk = _link()
    rdk.setCollisionActive(COLLISION_ON)
    lo, hi, _ = robot.JointLimits()
    lo, hi = lo.list(), hi.list()
    mb = bbox(items['Machine housing'], base) if 'Machine housing' in items else None
    door, floor = plan.get('_door'), plan['_floor_z']
    robot.setPoseFrame(base)
    robot.setPoseTool(tool)
    reasons, detail = {}, {}
    LINK = ['upper arm', 'elbow', 'forearm/wrist 1', 'wrist 2', 'wrist 3/flange']

    def jtest(a, b):                             # joint move: fast 3 deg screen, then confirm at 1 deg
        return robot.MoveJ_Test(a, b, 3) or robot.MoveJ_Test(a, b, 1)

    def link_points(j):
        P = [p.Pos() for p in robot.JointPoses(j)][2:]
        pts = list(P)
        for a, b in zip(P, P[1:]):
            pts += [[a[k] + (b[k] - a[k]) * t / 4 for k in range(3)] for t in (1, 2, 3)]
        return pts

    def valid(j):
        if any(v < l - 1e-6 or v > h + 1e-6 for v, l, h in zip(j, lo, hi)):
            return 'joint limit'
        if abs(((j[2] + 180) % 360) - 180) > 155:
            return 'arm folded (self-collision risk)'
        for k, (x, y, z) in enumerate(link_points(j)):
            name = LINK[min(k, 4)] if k < 5 else 'arm segment'
            if z < floor + min_link_height:
                return 'link too low'
            if mb and mb[0] - margin < x < mb[3] + margin and mb[1] - margin < y < mb[4] + margin \
                    and mb[2] - margin < z < mb[5] + margin:
                if not (door and door[1] + margin < y < door[2] - margin and door[3] + margin < z < door[4] - margin):
                    if door and z >= door[4] - margin:
                        detail['link in machine'] = (f"{name} at z {z:.0f} mm, door top {door[4]:.0f} mm "
                                                     f"(needs {margin:.0f} mm clearance)")
                    return 'link in machine'
        return None

    def inside_target(pt):                       # targets in or at the machine may need the elbow forward
        return bool(mb) and pt[0] > mb[0] - 2 * margin - 150

    def nearest_turn(j, prev):                   # same pose, each joint +-360 deg closest to prev (shortest turn)
        out = []
        for v, p, l, h in zip(j, prev, lo, hi):
            w = v + 360 * round((p - v) / 360)
            out.append(w if l <= w <= h else v)
        return out

    def choose(pt, prev, all_ok=False):
        M = robot.SolveIK_All(_pose(*pt), tool.PoseTool())
        sols = [list(r[:6]) for r in M.tr().rows] if M.size(1) else []
        if prev is not None:
            uniq = {}
            for j in sols:
                n = nearest_turn(j, prev)
                uniq[tuple(round(v, 3) for v in n)] = n
            sols = list(uniq.values())
        ok = []
        for j in sols:
            why = valid(j)
            if why:
                reasons[why] = reasons.get(why, 0) + 1
            else:
                ok.append(j)
        if not ok:
            return None, len(sols)
        if prev is None:                         # first pose: elbow as high as possible
            return max(ok, key=lambda j: robot.JointPoses(j)[3].Pos()[2]), len(sols)
        def elbow_down(j):                       # elbow below the wrist: straight moves down drag it lower
            P = robot.JointPoses(j)
            return P[3].Pos()[2] < P[4].Pos()[2]
        def near_machine(j):                     # elbow in the zone in front of the machine wall
            return bool(mb) and robot.JointPoses(j)[3].Pos()[0] > mb[0] - 2 * margin
        ranked = sorted(ok, key=lambda j: (elbow_down(j), near_machine(j) and not inside_target(pt),
                                           max(abs(a - b) for a, b in zip(j, prev))))
        return (ranked if all_ok else ranked[0]), len(sols)

    ready, n_ready = choose(plan['_ready_point'], None)
    if ready is None:
        return f"FAILED: no valid arm pose for the ready point {[round(v) for v in plan['_ready_point']]} ({n_ready} IK solutions, {reasons})."
    seq_new, jplan, prev, prev_pt, n_pts, n_sols = [], [], ready, plan['_ready_point'], 0, 0
    fixes, fails = 0, []
    robot.setJoints(ready)
    def continues(cand, nxt):                    # look-ahead: is the following straight move still valid?
        if nxt is None:
            return True
        j2 = robot.SolveIK(_pose(*nxt), cand, tool.PoseTool()).list()
        return len(j2) >= 6 and not valid(j2)

    home = ['J', *plan['_ready_point']]
    for steps in plan['_seq']:
        steps = [list(t) for t in steps]
        if steps[-1] != home:                    # each part ends with a checked move back to the ready pose
            steps.append(home)
        s_out, j_out = [], []
        for idx, s in enumerate(steps):
            nxt = next((list(t[1:]) for t in steps[idx + 1:] if t[0] in ('J', 'L')), None)
            nxt_is_L = next((t[0] == 'L' for t in steps[idx + 1:] if t[0] in ('J', 'L')), False)
            if s[0] not in ('J', 'L'):
                s_out.append(s)
                j_out.append(None)
                continue
            pt = list(s[1:])
            detail.clear()

            def clear_next(c):                  # collision look-ahead: the following straight move is free too
                return not nxt_is_L or not robot.MoveL_Test(c, _pose(*nxt), 5)
            if s[0] == 'L':                     # a straight move keeps the arm configuration: follow it
                j, ns = robot.SolveIK(_pose(*pt), prev, tool.PoseTool()).list(), 1
                why = valid(j) if len(j) >= 6 else 'unreachable'
                if why:
                    reasons[why] = reasons.get(why, 0) + 1
                    detail.setdefault(why, f"straight move from the previous pose: {why}"
                                      + (f", joints {[round(v) for v in j]}" if len(j) >= 6 else ''))
                    j = None
            else:
                j, ns = choose(pt, prev)
            n_pts, n_sols = n_pts + 1, n_sols + ns
            if j is None:
                fails.append(f"no valid arm pose for {s[0]} {[round(v) for v in pt]} ({ns} IK solutions); "
                             f"{'; '.join(detail.values())}")
                return (f"Checked {n_pts} points. Rejected poses: {reasons}.\n"
                        f"FAILED: {fails[-1]}.")
            if s[0] == 'L':                     # computed check of poses along the straight line
                jj = prev
                for t in (0.25, 0.5, 0.75):
                    mid = [prev_pt[k] + (pt[k] - prev_pt[k]) * t for k in range(3)]
                    jj = robot.SolveIK(_pose(*mid), jj, tool.PoseTool()).list()
                    if len(jj) < 6 or valid(jj):
                        return (f"Checked {n_pts} points. Rejected poses: {reasons}.\n"
                                f"FAILED: straight move {[round(v) for v in prev_pt]} -> {[round(v) for v in pt]}: "
                                f"no valid arm pose at {[round(v) for v in mid]}; {'; '.join(detail.values())}.")
                hits = robot.MoveL_Test(prev, _pose(*pt), 5)
            else:                               # joint move: try every valid arm pose, best first
                alts, _ = choose(pt, prev, all_ok=True)
                alts = [c for c in (alts or []) if continues(c, nxt if nxt_is_L else None)] or (alts or [])
                if s == home:                   # back home: prefer exactly the ready pose
                    alts = [ready] + alts
                hits = 1
                for cand in alts:
                    hits = jtest(prev, cand) or not clear_next(cand)
                    if not hits:
                        j = cand
                        break
            if hits and s[0] == 'J':            # lift over: straight up, across high, straight down
                zz = max(prev_pt[2], pt[2]) + 250
                up, top = [prev_pt[0], prev_pt[1], zz], [pt[0], pt[1], zz]
                ju, _ = choose(up, prev)
                jt, _ = choose(top, ju) if ju else (None, 0)
                j2, _ = choose(pt, jt) if jt else (None, 0)
                if ju and jt and j2 and not (robot.MoveL_Test(prev, _pose(*up), 5) or jtest(ju, jt)
                                            or robot.MoveL_Test(jt, _pose(*pt), 5)):
                    s_out += [('L', *up), ('J', *top), ('L', *pt)]
                    j_out += [ju, jt, j2]
                    prev, prev_pt, fixes = j2, pt, fixes + 1
                    continue
            if hits and s[0] == 'J':            # second fallback: via the tucked ready pose
                j2, _ = choose(pt, ready)
                if j2 and not (jtest(prev, ready) or jtest(ready, j2)):
                    s_out += [('J', *plan['_ready_point']), ('J', *pt)]
                    j_out += [ready, j2]
                    prev, prev_pt, fixes = j2, pt, fixes + 1
                    continue
            if hits and s[0] == 'J':            # third fallback: search high via points (home positions)
                vias = [[(prev_pt[0] + pt[0]) / 2, (prev_pt[1] + pt[1]) / 2, max(prev_pt[2], pt[2]) + 300],
                        [plan['_ready_point'][0] - 150, 0, max(prev_pt[2], pt[2]) + 300],
                        [prev_pt[0], prev_pt[1], prev_pt[2] + 300]]
                found = None
                for v in vias:
                    for av in (choose(v, prev, all_ok=True)[0] or [])[:6]:
                        if jtest(prev, av):
                            continue
                        alts_t = choose(pt, av, all_ok=True)[0] or []
                        alts_t = [c for c in alts_t if continues(c, nxt if nxt_is_L else None)]
                        at = next((c for c in alts_t[:6] if not jtest(av, c) and clear_next(c)), None)
                        if at:
                            found = (v, av, at)
                            break
                    if found:
                        break
                if found:
                    v, av, at = found
                    s_out += [('J', *v), ('J', *pt)]
                    j_out += [av, at]
                    prev, prev_pt, fixes = at, pt, fixes + 1
                    continue
            if hits:
                fails.append(f"{s[0]} move to {[round(v) for v in pt]} collides ({hits} pairs)"
                             + (f" with {[i.Name() for i in rdk.CollisionItems()]}" if s[0] == 'L' else ''))
                return (f"Checked {n_pts} points. Rejected poses: {reasons}.\n"
                        f"FAILED: {fails[-1]}, also with lift-over, via the ready pose and via high home points.")
            s_out.append(s)
            j_out.append(j)
            prev, prev_pt = j, pt
        seq_new.append(s_out)
        jplan.append(j_out)
    robot.setJoints(ready)
    plan['_seq'], plan['_jplan'], plan['_ready'] = seq_new, jplan, ready
    json.dump(plan, open(os.path.join(OUT, 'plan.json'), 'w'), indent=1)
    return (f"Motion plan OK: {n_pts} target points, {n_sols / max(n_pts, 1):.1f} IK solutions per point on "
            f"average; rejected poses: {reasons}; all path segments collision-free in the pre-test; "
            f"{fixes} joint move(s) re-routed via safe via points.")
