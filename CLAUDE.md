# Project rules for Claude Code
- Purpose: smoke test that Python and AI-written Python can control a robot in RoboDK.
- Never read .env files.
- Use the local .venv (python -m pip), never install packages globally.
- Do not download or install RoboDK itself; the user does that.
- RoboDK must be open with a robot loaded before running any script; ask the user to confirm first.
- Use only the RoboDK Python API (robodk.robolink, robodk.robomath). Docs: https://robodk.com/doc/en/PythonAPI/index.html
- Keep test moves small (under 100 mm) and always return to the start pose.
- Before doing any robot task the user asks for (moving, picking, stacking, drawing, changing the station), ask first which route to use, and wait for the answer:
  1. MCP: only the robodk MCP server tools (mcp__robodk__*, from mcp_server.py). If they are not loaded in this session, say so and explain how to register the server; do not fall back to Bash.
  2. Direct: Claude Code runs Python (robot_tools.py or the repo scripts) via Bash.
  Read-only questions about the code or docs need no such question.
