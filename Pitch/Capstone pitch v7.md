# Capstone pitch v7: the robot change agent for the Mittelstand

*5-minute pitch, 7 slides. Audience: course group, new to robotics. Builds on deck v6 (Jonas, Brandt Verpackung) and adds what we learned since: our new tests, the evidence check, and RoboDK's own agent skills.*

---

## Slide 1: The problem
**Title:** In the Mittelstand, every robot change becomes a project

- German SMEs need to be flexible: new box sizes, small batches, frequent changeovers.
- Changing a robot's job needs a scarce expert: integration costs up to 4–5× the robot's price, and Germany will lack about 723,000 skilled workers by 2029.
- Mixed fleets make it worse: ABB, UR and KUKA each have their own language (RAPID, URScript, KRL).
- **The result: robots wait, launches slip, and automation stops paying off.**

> *Say:* "For a mid-sized manufacturer, changing what a robot does isn't a quick task, it's a project. And there's often only one person who can do it."

## Slide 2: The customer
**Title:** Jonas keeps six robots running, alone

- Jonas Weber, automation engineer at Brandt Verpackung (140 employees, fictional): 6 robots, 3 brands, the only robot programmer.
- *"I spend more time rewriting robot programs than improving the line."*
- **His daily job:** small changes such as a new stacking pattern, count or position. Each one means coding by hand, testing, and robots standing idle.
- **Today's options:** wait for Jonas, or pay an integrator.

## Slide 3: What we learned
**Title:** Four findings shaped our solution

1. **AI can already move robots, but free code is risky.** Our AI-written scripts ran on the first try in simulation. On a real robot, though, an AI should only pick from tested tools.
2. **Small AI models need small, clear tools.** In a published benchmark, local 7–8B models managed 0–15 % of long pick-and-place tool chains (frontier models: 93.5 %). But a local 70B model edited simple robot program settings with about 99 % accuracy. *So: few tools, short instructions.*
3. **Simple changes are where the time goes, and they're legally light.** Task-level interfaces cut programming time by 15–52 %. A pure program change that adds no new risk is not a "substantial modification" under German law.
4. **The market is moving.** Siemens, ABB and KUKA offer AI assistants (cloud-based, one brand each). RoboDK recently published its own **agent skills** for Claude Code: "From prompt to production cell." They are built for engineers who write code with a cloud agent.

> *Say:* "Finding four is important. It confirms the direction, and it shows where the gap is: nobody serves the operator on the shop floor, locally, across brands."

## Slide 4: Our solution
**Title:** A local AI agent: Jonas says what, the robots do it safely

```
Jonas ──"stack boxes 2–10 on the green box"──▶ Agent app (plant PC, offline)
   ▲                                                │ local LLM picks a tested tool + its settings
   │ confirms the plan                              ▼
   └──── simulation result ◀── RoboDK ◀── Tool server (MCP): pick · place · stack · home
                                   │        guards: reach, workspace, speed, move count
                                   ▼
                            ABB · UR · KUKA (program in each brand's language)
```

- **Tested tools, not free code:** the AI can only choose tools and their settings. Safety guards in plain code check every call.
- **Simulated first:** RoboDK checks every move (reach, collisions) before a robot moves.
- **Any brand:** RoboDK translates the program into RAPID, URScript or KRL.
- **Local:** runs offline on a plant PC, data stays on site, and every call is logged.
- **Experts build, operators use:** Jonas builds new skills with a cloud coding agent (e.g. Claude Code or RoboDK's skills); routine changes run on the local agent.

## Slide 5: Proof so far
**Title:** It already works in simulation

| Test (RoboDK) | Result |
|---|---|
| AI-written moves on ABB and UR | Ran on the first try |
| Stack 10 boxes, one robot | Works; tool server with 7 tools (MCP) |
| Two robots: robot 1 lifts the box and hands it over, robot 2 stacks it | Works |
| Cell pre-planning, e.g. "pack 4 boxes into a carton" | Robot and gripper picked by price (UR5e + vacuum, €31,500), cell built and simulated, 0 collisions, 4.2 s per box |
| Machine tending: blanks into a CNC vise and out again | Fit computed from RoboDK data (door 257 mm free per side, vise at 77 % of reach); 4 of 4 parts, 0 collisions, 14.6 s per part |

> *Say:* "So far, Claude Code did this as a frontier model. The capstone question is: can a local model do the routine part, with the same tools?"

## Slide 6: Value and honest limits
**Title:** Makes experts faster, doesn't replace them

| Strong benefit | Little or no benefit |
|---|---|
| Parameter-level changes: count, position, offset, stacking pattern | New grippers, fixtures, vision |
| Mixed fleets without a no-code app | Safety re-validation, acceptance tests |
| Operators doing routine changes without waiting | Cobots that already have a good palletizing wizard |

**Main open question:** how often do SMEs actually re-task robots, and who does it today? There is no verified data on this, so we'll ask in interviews.

## Slide 7: The capstone plan
**Title:** 4–6 weeks to prove it

- **Milestone 1:** a local LLM controls both test cases (one-robot stacking, two-robot handover) through our tools. Done when 4 of 5 different phrasings succeed per case.
- **Fair comparison:** local vs. cloud model on the same tools, and tools vs. free code: 40–60 instructions × 5 runs. Measure success rate, time and the expert speed-up.
- **Discovery:** 3–5 interviews with German SMEs and integrators: how often they re-task, what it costs, whether they would use a local agent.
- **Later:** the same tools for pre-planning a cell: from a request to a priced proposal and a RoboDK mock-up, as a quoting aid for integrators.

**The ask:** introductions to SMEs or integrators with robots in production.

---

### Why this framing (notes for us, not for the slides)
- **Main idea = the operator agent.** RoboDK's agent skills already cover "prompt → cell" for engineers, so pre-planning as the main idea would compete with the platform owner. Pre-planning stays as a later expansion (priced proposals), where RoboDK is likely to stay neutral.
- **Claims we avoid:** "safe by design" (we sit on top of the certified safety system, never replace it); "cloud is not acceptable" (42 % of German firms use cloud AI); "cheaper because local" (cost is a weak argument; offline operation and data on site are the strong ones).
- **Sources:** reports/Local robot agent for SMEs.md, reports/Old vs new robot setup process.md, planning/output/report.md, github.com/RoboDK/RoboDK-Agent-Skills, deck v6.
