Set up and run the RoboDK smoke test in this folder. Follow CLAUDE.md.

1. Run `git init` if this is not yet a git repo, and make a first commit of the existing files.
2. Create a virtual environment `.venv` with `python3 -m venv .venv` and install `requirements.txt` with `.venv/bin/python -m pip install -r requirements.txt`. Check that `import robodk` works.
3. Ask me to confirm that RoboDK is open and a robot is loaded. Wait for my answer.
4. Run `.venv/bin/python robodk_smoke_test.py` and show me the output. If it fails, explain the cause in plain words and suggest a fix; do not change the robot station yourself.
5. Then test AI code generation: write a new script `llm_test.py` from only this sentence: "Move the robot through an 80 mm triangle and return to the start." Use only the RoboDK Python API docs. Run it. If it fails, read the error, fix the script and run again, up to 3 attempts. Report how many attempts were needed.
6. Summarize in 3-5 lines: did test 1 pass, did test 2 pass, how many fix rounds, and anything that blocks using RoboDK for the capstone. Commit the result.
