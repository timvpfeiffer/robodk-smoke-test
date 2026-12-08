# RoboDK smoke test

Feasibility check for the capstone idea: can Python control a robot in RoboDK, and can an AI write that Python from one plain sentence?

## Setup (macOS)
1. Install RoboDK from https://robodk.com/download and open it.
2. Load a robot: File > Open online library (e.g. UR5e).
3. In this folder:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

## Test 1: Python controls the robot
```bash
python robodk_smoke_test.py
```
Expected: the robot moves through a 50 mm square in the 3D view, and the terminal prints `TEST PASSED`.

## Test 2: AI writes the program from a sentence
Ask Claude Code (see PROMPT.md, step 5) to write `llm_test.py` from the sentence
"Move the robot through an 80 mm triangle and return to the start", then run it.
Expected: the script runs without edits, or only after small automatic fixes.

## Troubleshooting
- `pip: command not found`: use `python -m pip ...` inside the venv.
- `No robot found`: RoboDK is not open, or no robot is loaded.
- Target not reachable: start the robot from a pose with more room, or shrink the distances.
- The RoboDK trial runs 30 days with full features; program export is limited to 50 instructions.
