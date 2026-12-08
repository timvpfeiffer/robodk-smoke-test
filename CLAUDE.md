# Project rules for Claude Code
- Purpose: smoke test that Python and AI-written Python can control a robot in RoboDK.
- Never read .env files.
- Use the local .venv (python -m pip), never install packages globally.
- Do not download or install RoboDK itself; the user does that.
- RoboDK must be open with a robot loaded before running any script; ask the user to confirm first.
- Use only the RoboDK Python API (robodk.robolink, robodk.robomath). Docs: https://robodk.com/doc/en/PythonAPI/index.html
- Keep test moves small (under 100 mm) and always return to the start pose.
