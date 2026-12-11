# Backlog: local LLM robot agent (proof of concept)

**Goal:** a local tool-calling LLM (Ollama, via the MCP server `mcp_server.py`) controls the RoboDK robots from plain-language instructions.

**Setting:** Ollama 0.40.21, Intel i7-9750H Mac, 32 GB RAM, CPU-only inference next to RoboDK. Installed: `llama3.2:1b`, `llama3.2:3b`, `qwen3.5:2b`.

**Design rule:** tools are general in **what** they act on and fixed in **how** they move (grip, approach, collision checks). The local model chooses and combines tools; it never does motion geometry.

## Milestone 1: the two test cases run with a local LLM

| Test case | Instruction (example) | Done when |
|---|---|---|
| TC1 One robot stacks | "Stack all boxes on top of each other" (boxes scattered on the plate) | One tower of all boxes, robot home, no collision |
| TC2 Two robots, handover | "Robot 1 hands the boxes to robot 2, robot 2 stacks them one by one" (boxes in a tower) | New tower built by robot 2, both robots home, no collision |

**M1 is reached when** the chosen local model solves each test case from at least 4 of 5 phrasings (German and English), using only the MCP tools. *(Threshold is a proposal; confirm.)*

Already in place: `stack`, `pick_place`, `list_station`, `add_boxes` tools; MCP server; [two_robot_handover.py](two_robot_handover.py) (TC2 works when run directly by Claude Code, after five attempts).

## Epics

| Epic | Goal | Milestone |
|---|---|---|
| E1 Tools for the test cases | The MCP server can do TC1 and TC2 in few, safe calls | M1 |
| E2 Local agent setup | An Ollama model can call the MCP tools | M1 |
| E3 Model test & decision | Choose the local model on evidence | M1 |
| E4 General tools | Building blocks for any pick, place or handover task | Later |
| E5 Robustness & scale | Safe recovery, sensible limits, broader tests | Later |
| E6 Cell pre-planning | Text in → suggested robot, gripper and layout → working RoboDK cell, using a frontier model | Exploration |

## Milestone 1 tasks

| ID | Epic | Task | Description (what + why) |
|---|---|---|---|
| M1-01 | E1 | Address robot 1 by name | `robot_tools.py` takes the first robot it finds (`rdk.Item('', ITEM_TYPE_ROBOT)`); look up robot 1 and its Picker by name instead. *Why:* with robot 2 in the station, TC1 could move the wrong robot. |
| M1-02 | E1 | Tool `handover_stack(x, y)` | Wrap `two_robot_handover.py` as one guarded tool: add robot 2 if missing, check reach, hand all boxes over top-down, robot 2 stacks them at (x, y), both robots home. Refusals as plain sentences (out of reach, spot taken, gripper not empty, simulation paused). *Why:* TC2 in one call; a local model cannot plan the handover geometry. |
| M1-03 | E1 | `list_station` shows robot 2 | List robot 2 (present, at home) next to robot 1. *Why:* the model must see that a second robot exists before it calls `handover_stack`. |
| M1-04 | E1 | Register and test the tool | Add `handover_stack` to `mcp_server.py` with a short description and limits; extend `test_mcp_server.py` (success and each refusal). Update the server instructions for two robots. *Why:* the model only sees what the server describes. |
| M1-05 | E1 | Test setup script | `reset_station.py --scattered` (boxes at random free spots, for TC1) and `--tower` (all boxes stacked, for TC2); robots home. Not an LLM tool. *Why:* every test run must start from the same state; a failed run needs a quick reset. |
| M1-06 | E2 | Connect Ollama to the MCP server | Choose an MCP host that runs Ollama models (e.g. Goose, or a small Python loop with the `ollama` and `mcp` packages); register `mcp_server.py`. Settings: `num_ctx` ≥ 8192 (Ollama otherwise silently cuts the prompt or tool list), temperature 0, `keep_alive`, thinking off. Read-only smoke test: "show the station". *Why:* Ollama does not speak MCP by itself. |
| M1-07 | E2 | System prompt | Short: station facts (plate size, two robots, box names); rules: `list_station` first, one tool call for a whole task when a tool fits, don't repeat a refused call. *Why:* small models need this context; must fit the prompt budget on a CPU. |
| M1-08 | E3 | Shortlist 2–3 models | Criteria: BFCL *multi-turn* score; `tools` capability (`ollama show`); ≤ 16–20 GB RAM at Q4_K_M; CPU speed; German; commercial license. Candidates: `qwen3.5:2b` (installed), Qwen3-8B, Qwen3-30B-A3B-Instruct-2507, larger Qwen3.5 sizes. Check current scores first (list is from mid-2026). *Why:* the model is the weakest link; overall scores pick the wrong one. |
| M1-09 | E3 | Test set for TC1 and TC2 | 5 phrasings per test case, German and English, incl. one indirect one (e.g. "build a tower from the boxes"); expected tool calls; pass criteria from the table above. *Why:* defines M1 measurably. |
| M1-10 | E3 | Run and compare | Each model × each phrasing, same conditions, reset before each run. Record: solved, correct tool and arguments, made-up names, number of calls, time. Baseline: Claude via the same MCP server. *Why:* shows which local model is good enough and how far behind Claude. |
| M1-11 | E3 | Decide and document | Pick the model (success first, then time and memory; commercial use a must); record choice, runner-up and results table in `reports/`. *Why:* evidence for the capstone claim and the hardware recommendation. |

## Later (after Milestone 1)

| ID | Epic | Task | Description (what + why) |
|---|---|---|---|
| L-01 | E4 | Multi-robot tools | Every motion tool takes a `robot` argument; own lock and motion counter per robot. *Why:* tasks beyond the two fixed test cases. |
| L-02 | E4 | Shared motion core | Joint targets near home, staging points, `MoveJ_Test`/`MoveL_Test` before every move. *Why:* every handover failure happened mid-move. |
| L-03 | E4 | Building blocks | `add_robot`, `pick`, `place` / `place_on`, `hand_over`, `home`, full `list_station` (who holds which box). *Why:* variants (give back, two towers, scatter) without new code. |
| L-04 | E4 | Rebuild shortcuts on the blocks | `stack`, `pick_place`, `handover_stack` keep their signatures. *Why:* one call for common tasks; long chains break (98 % per call → about 55 % over 30 calls). |
| L-05 | E5 | `recover()` tool | Retrace out of a collision, set down held boxes, all robots home. *Why:* in M1 the operator resets with the script; an agent needs its own safe button. |
| L-06 | E5 | Rethink the motion limit | `MAX_MOTION_CALLS = 30` is too low for building blocks; count tasks or boxes instead. |
| L-07 | E5 | Broader model test | About 20 instructions incl. multi-step and recovery cases; more models (incl. xLAM-2-8B for comparison only, non-commercial license). |

## Exploration: cell pre-planning (E6)

**Idea:** an engineer or integrator describes the task in text ("pack 12 boxes 3×4 into a shipping box, 6 per minute"); the agent suggests robot, gripper and layout and builds a working RoboDK cell as the result. Uses a **frontier model** (cloud; planning happens off the shop floor), a **separate `robodk-planning` MCP server**, the same skill code as runtime, and a **staged workflow**, not a free agent.

**RoboDK check (2026-12-11):**
- *Online library:* robots from many brands, plus external axes, grippers and other tools, and objects such as boxes, pallets and tables. Browse, filter and download only through the website or the RoboDK GUI; no documented API for searching or downloading. Per-robot specs and gripper brands not confirmed.
- *Local library folder:* contains no robot or gripper models; they come from the online library.
- *Your license:* `Free (Trial)`, RoboDK 6.0.6. Trial = simulation and offline programming for 30 days, program generation limited to 50 instructions, then basic functions only. Professional costs €3,995 once (1 year maintenance included, then €1,500/year). Commercial use of the tiers and of library models is unconfirmed.
- *Post-processors:* more than 100, for over 50 brands, including ABB RAPID (IRC5), KUKA (KRC2/4/5), Universal Robots and FANUC.

| ID | Epic | Task | Description (what + why) |
|---|---|---|---|
| P-01 | E6 | Close open RoboDK points | Check robot specs on robodk.com/supported-robots; the "Use in commercial projects" row on the pricing page; the EULA for library models; what the API can still do after the trial; when the trial expires. *Why:* decides catalog design and license cost before building. |
| P-02 | E6 | Mini catalog | JSON with 3 robots and 2 grippers (vacuum, fingered): payload, reach, speed, price band, the RoboDK library file for each, which gripper suits which box. Models downloaded once via the RoboDK GUI (by the user). *Why:* the LLM must pick from real data, never invent specs; RoboDK supplies exact geometry and kinematics, the catalog adds what RoboDK lacks. |
| P-03 | E6 | Cell template `case_packing` | Python builder: infeed, robot, gripper, shipping box placed from parameters; pattern skill (reuse `stack` logic); IK reach check (reuse `SolveIK` approach from `two_robot_handover.py`). *Why:* a working model needs tested geometry; the LLM fills parameters instead of building from scratch. |
| P-04 | E6 | `robodk-planning` MCP server | Tools: `find_robots(payload, reach)`, `find_grippers(box)`, `build_cell(template, params)`, `check_reach`, `simulate(cycles)` (collisions on), `cycle_time`, `reset_cell`, `report`. Kept separate from the runtime server. *Why:* the local runtime model must see few tools; operators must never be able to rebuild a cell. |
| P-05 | E6 | Staged workflow | Requirements → selection → layout → check → repair (at most 5 rounds, automatic reset between attempts) → report. Human checkpoints after requirements and at the end. Host: Claude Code or the Claude Agent SDK. *Why:* the handover needed five attempts; a free agent can loop or switch off checks. |
| P-06 | E6 | Output package | Saved `.rdk` station, report (setup, reasons, cycle time, collisions, risks, screenshots), optionally the robot program via a post-processor (ABB RAPID). *Why:* the result is a simulation an integrator can continue with, not a slide; the trial limits program generation to 50 instructions. |
| P-07 | E6 | Evaluate | 5–10 text inputs (case packing variants, some infeasible). Measure: working cell without help, repair rounds, time, and compare with an engineer's estimate. *Why:* shows whether "text → working mock-up" holds before it goes in the pitch. |
| P-08 | E6 | Competitor check | Do simulation vendors, robot makers or integrators already offer AI-assisted cell design? *Why:* not researched yet; needed before pitching it. |
| P-10 | E6 | Price-driven selection | Goal: choose the **cheapest robot + gripper that passes every check**. Candidates sorted by total price; each is built, reach-checked and simulated; the first that passes wins; every cheaper option is listed with its reason (paper specs, reach, collision, model not on disk). Needs real prices in the catalog (smoke test uses placeholders) and enough low-cost robots in it. Next step: try a more compact layout before falling back to a pricier robot. *Why:* SMEs are price-sensitive; the planner must show that no cheaper option would do. First version in `planning/planning_tools.py` (`select_cheapest`). |
| P-09 | E6 | Later: RAG | Only when needed: vendor manuals, safety guidance, and an integrator's past projects as a searchable source with citations. *Why:* specs belong in the catalog, not in RAG; RAG pays off with many documents and real project history. |

**Out of scope:** new kinds of movement (other grips, tool changes, conveyors, other robot types) need a developer to build a new tool. Intended: the expert builds skills, the operator uses them in plain language.
