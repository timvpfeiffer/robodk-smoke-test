# Planning smoke test: case packing cell (2026-12-11)

**Request (text in):** "Pack 4 small boxes (100×100×80 mm, 1 kg) from an infeed into a shipping carton in a 2×2 pattern."

**Result:** working RoboDK cell, built and checked from text in one repair round. Files: `case_packing_cell.rdk`, `case_packing_cell.png`, `plan.json`. Planning model: Claude Code (frontier model) calling `planning/planning_tools.py` via Bash (no MCP server yet).

## Stages

| Stage | Who | Result |
|---|---|---|
| 1 Requirements | Planning model | Payload ≈ 2 kg (box 1 kg + gripper 0.6 kg, +25 %); reach ≥ 700 mm; 10 mm between boxes and to the walls; carton wall 100 mm; no cycle time given (estimate only) |
| 2 Selection | `find_robots`, `find_grippers` + planning model | **UR5e** (cheapest that fits; CRB 15000-10 and IRB 4600 also fit, IRB 4600 not on disk). **Vacuum gripper**; two-finger gripper rejected: needs 15 mm beside the box, pattern leaves 10 mm |
| 3 Layout | `build_cell` (template: infeed table, 4 boxes, carton) | Carton inner 230 × 230 × 95 mm at (400, 250); collisions at rest 0; 24 of 24 points reachable |
| 4 Check (attempt 1) | `simulate` | **Stopped:** robot hit Box 2. Cause: ready pose from the catalog pointed the UR5e backwards (RoboDK's UR joint convention differs from the one assumed) |
| 5 Repair (round 1) | Planning model → `build_cell` | Ready pose now computed per cell: tool down above the work area, IK branch nearest the robot's home |
| 4 Check (attempt 2) | `simulate` | 4 boxes packed, 0 collisions; all boxes at their targets inside the carton walls |
| 6 Cycle time | `cycle_time` (RoboDK program `PackCarton`) | 45 instructions; **16.8 s for 4 boxes (4.2 s per box, ≈ 14 boxes/min)** at 500 mm/s linear, 120 °/s joints, 0.2 s per vacuum on/off; path 100 % valid, no collisions |
| 7 Output | `save` | `.rdk` station (3 MB) and screenshot |

Tool run time from selection to saved station: about 1 minute (11:15:02–11:16:14), including one repair round.

## Price-driven selection (re-run 11:20)
Goal: cheapest robot + gripper that passes every check (`select_cheapest`). Prices are placeholders, not quotes.

| Option | Total (EUR) | Outcome |
|---|---|---|
| UR3e + vacuum | 24,500 | Rejected on paper: reach 500 < 700 mm |
| **UR5e + vacuum** | **31,500** | **Chosen:** all points reachable, collision-free simulation; 4.2 s per box |
| CRB 15000-10, IRB 4600 | 43,500 / 71,500 | Not tested (a cheaper option already passed) |
| Any robot + two-finger gripper | – | Gripper rejected: needs 15 mm beside the box, pattern leaves 10 mm |

Run time: 19 s (selection, simulation, cycle time, save).

## What this shows
- The chain **text → selection with reasons → built cell → collision-checked simulation → cycle time → saved station** works for one standard cell type.
- The catalog/rule step gives traceable choices (gripper rejected with a reason).
- The error that happened is typical: a "remembered" robot convention was wrong. Simulation caught it; the fix moved knowledge from the catalog into a computed step.

## Limits (not yet a real plan)
- Robot specs in `catalog.json` are from memory, not verified (backlog P-01); prices only as bands.
- Grippers are self-built boxes, not vendor models; no vacuum physics (cardboard, seal, box weight dynamics).
- Infeed is a static table, not a conveyor; no safety concept, no fence, no cost estimate.
- Cycle time depends on the assumed speeds; a real UR5e cell would be tuned and validated.
- RoboDK `IsInside` did not detect boxes in the open carton; positions were checked directly instead.
- Program has 45 instructions: just under the trial's 50-instruction limit for program generation.
- One template only; other cell types (palletizing, machine tending) need their own tested templates.

---

# Planning test 2: machine tending (2026-12-11, 11:25–11:30)

**Request:** "Load 4 aluminium blanks (60×60×40 mm, 0.4 kg) one by one from an input tray into the vise of a CNC milling machine, and put each finished part on an output tray."

**Result: no working cell after 5 repair rounds; the workflow stopped and reported, as designed.** Files: `machine_tending_attempt.rdk`, `machine_tending_attempt.png`.

| Stage | Result |
|---|---|
| Requirements | Payload ≈ 1.75 kg (part 0.4 + gripper 1.0, +25 %); reach ≥ 800 mm (vise 700 mm away); machine 450 mm in front of the robot, door 600 × 700 mm, vise 250 mm behind the front wall |
| Selection on paper | UR3e rejected (reach 500 mm); **vacuum gripper rejected** (60 mm top < 80 mm pad) → two-finger gripper, gripping along x so the fingers miss the vise jaws |
| Round 0 | UR5e: arm hits parts in the input tray (trays too close to the robot base). CRB 15000-10: 13 points too close to its base. IRB 4600: model not on disk |
| Round 1 | Trays further out (x 380): UR5e elbow hits the machine housing |
| Round 2 | Trays beside the robot (x 50): UR5e wrist hits neighbouring parts (robot on the same level as the trays) |
| Round 3 | Robot on a 300 mm pedestal: arm hits the (too wide) pedestal; CRB collides with it at rest |
| Round 4 | Slim pedestal, trays at x 150: UR5e picks the part; the **joint move from tray to door** hits the machine housing. Every waypoint on its own is collision-free |
| Round 5 | Intermediate high point: the move from there to the door still collides (5 pairs) → stop |

**Diagnosis for the next attempt:** the inverse kinematics picks unusual UR5e arm configurations (shoulder joint around −200 to −255°, arm reaching back over itself), so joint moves between them sweep through the machine front. Fix: choose the arm configuration explicitly (shoulder and elbow "up and forward" from all IK solutions) and use linear moves near the machine. Second option: a template with the trays in front of the machine door rather than beside the robot, as in common cobot machine-tending layouts.

**What this shows:** case packing (open space, everything from above) worked in one round; machine tending (narrow door, enclosure, mixed approach heights) needs motion planning that the simple template does not have. The stop rule prevented endless guessing, and every failure was reported with the colliding parts.

# Planning test 2, re-run: machine tending with pre-calculation from RoboDK data (2026-12-11)

**Result: working cell.** UR5e (€30,000) + two-finger gripper (€4,500) on a 150 mm pedestal. In the simulation, all 4 of 4 parts reach the output tray with 0 collisions. RoboDK's program check: 31 instructions, **14.6 s per part** (robot time only, 500 mm/s), path 100 % valid, no collisions. Files: `machine_tending.rdk`, `machine_tending.png`.

**What changed:** before anything moves, the tools now compute fit and motion from RoboDK's own data (mesh bounding boxes, joint limits, link positions for each IK solution). The RoboDK collision check confirms the result at the end; it is no longer the only feedback.

| Pre-calculation | From RoboDK data | Result |
|---|---|---|
| Gripper envelope | Gripper mesh | 86 × 60 mm, 160 mm from flange to finger tips |
| Door fit | Machine mesh vs. gripper + part | 257 mm free on each side of the door (want ≥ 50) |
| Vise reach | Base-to-vise distance vs. robot reach | 653 mm = 77 % of 850 mm (want 35–85 %); the first layout had 86 %, so the machine moved 50 mm closer |
| Trays | Tray bounding boxes vs. the robot–door path | Out of the path |
| Arm pose per target | All IK solutions; link positions via `JointPoses` | 72 targets, 3.0 solutions per target. Rejected: 50 poses with a link too low, 48 with a link inside the machine (outside the door window). Also rejected: elbow folded beyond 155°, joints out of limits |
| Path segments | `MoveJ_Test` / `MoveL_Test` plus straight-line samples | All free; 4 joint moves re-routed via computed via points |

**Bugs found on the way (honest list):**
1. A silent fallback to a catalog "ready" pose pointed the arm backwards. Now the ready pose is computed, with a warning instead of a fallback.
2. Links were treated as thin lines. Now they have an 80 mm margin, and straight moves are sampled.
3. The ±360° joint wrap and the elbow-up/elbow-down choice are now explicit.
4. The return to the ready pose after the last part was never checked, and the error message named the wrong step. Each part now ends with a planned and tested "back to ready" move (as in real cells).
5. Look-ahead checked only arm shape, not collisions, for the straight move after a joint move. Now it checks collisions too.
6. `MoveJ_Test` with 3° steps missed a graze that the simulation caught. Joint moves are now screened at 3° and confirmed at 1°.

**What this shows:** a simple template plus geometric pre-calculation produced a collision-free machine-tending cell. The RoboDK simulation was still needed: it caught bugs 4–6, which the pre-calculation alone missed. The right split is pre-calculation for fast, explainable decisions ("door 257 mm free per side") and simulation as the final proof.

**Limits:**
- Prices and specs are placeholders.
- No machining time, door actuation or safety concept.
- The gripper is a simplified block model.
- Collision checking is only as exact as the meshes and step sizes.
- Planning takes about 40 s, the simulation about 25 s.
- Cycle time was measured for one part only (the trial licence allows up to 50 instructions).
