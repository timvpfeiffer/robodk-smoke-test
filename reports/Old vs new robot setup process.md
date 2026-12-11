# Setting up and re-tasking robots: old process vs. local AI agent

*Research date: 2026-12-11. Deep-research run: 21 sources fetched, 64 claims extracted, 25 checked by three independent votes each, 7 refuted. Builds on [Local robot agent for SMEs](Local%20robot%20agent%20for%20SMEs.md), which already covers market, competitors and local vs. cloud.*

## Answer up front

The evidence supports a **narrow** version of our hypothesis. A local AI agent can plausibly make the **programming part of small, parameter-level re-tasking** faster and doable by operators: new count, position, offset or stacking pattern on an existing pick-and-place or palletizing cell. It does **not** touch the steps that drive most of a cell's cost and lead time: mechanical work, grippers and fixtures, safety re-validation, FAT/SAT and handover. Independent studies show task-level interfaces cut programming time against the teach pendant (−51.7 % for a 10-object pick-and-place task) but take longer to learn. A local open model edited simple ABB RAPID parameters with about 99 % best-of-10 accuracy, but small 7–8B models mostly failed when they had to drive a robot through long chains of tool calls. German law treats a pure program change that adds no new risk as *not* a substantial modification, which keeps routine changes light. **The value in money is unproven:** there is no verified data on German integrator rates, per-step times, or how often SMEs re-task robots. That has to come from SME interviews.

## 1. The old process, step by step

### (a) New installation of a robot cell

| Step | Who | Typical time | Source |
|---|---|---|---|
| Pre-commissioning: requirements/functional spec, interfaces, risk assessment and safety concept, FAT/SAT test plans, layout, spare parts, roles (RACI) | Integrator with customer | no verified data | [Unchained Robotics](https://blog.unchainedrobotics.de/wie-funktioniert-die-inbetriebnahme-einer-schl%C3%BCsselfertigen-roboterl%C3%B6sung?hsLang=en) (integrator blog) |
| Build and program in the integrator's workshop; FAT (factory acceptance test) | Integrator | no verified data | same |
| Site preparation (space, power, IT/OT network) | Customer | no verified data | same |
| Installation, calibration (tool TCP, work object/user frames), integration on site | Integrator | **1–2 days on site** for a cobot cell already tested in the workshop | [Universal Robots blog, quoting integrator Dahl Automation](https://www.universal-robots.com/de/blog/die-wichtigsten-meilensteine-der-cobot-integration/) (vendor blog) |
| SAT (site acceptance test), ramp-up | Integrator with customer | no verified data | Unchained Robotics |
| Risk assessment, technical file, CE marking (Machinery Directive 2006/42/EG; Machinery Regulation (EU) 2023/1230 from 20 Jan 2027) | Integrator as manufacturer | no verified data | [DGUV robotics FAQ](https://www.dguv.de/fb-holzundmetall/sg/sg_maf/robotik/faq/index.jsp) |
| Handover: documents, backups, training; formal acceptance; aftercare | Integrator to customer | no verified data | Unchained Robotics |

Already known: integration costs up to 4–5× the robot price; programming and commissioning are about 25–35 % of the cell cost (see existing report).

### (b) Changeover to a new product or packaging (new box size or stacking pattern)

| Step | Who | Typical time | Source |
|---|---|---|---|
| Check gripper, fixtures and part presentation for the new box; change them if needed | Integrator or in-house engineer | no verified data | – |
| **Substantial-modification test:** does the change create a new hazard or a new or increased risk not covered by existing measures? A change of intended use always counts as substantial; the decision must be documented with reasons | Operator company (safety officer), often with integrator | no verified data | DGUV FAQ; BMAS interpretation paper 2015, quoted in [Schmersal whitepaper](https://products.schmersal.com/upload/orig/10/00/86/56/DOC_MAR_BRO_tecnicum-whitepaper-risikobeurteilung_SDE_AIN_V1.pdf) |
| On power-and-force-limited cobots: set force limits for the new tool/workpiece and **measure contact forces** (ISO/TS 15066, DGUV FBHM-080, ISO/PAS 5672) | Trained engineer with measuring device | no verified data | DGUV FAQ |
| Re-program the pattern, re-teach positions, test runs | Integrator or in-house engineer | no verified data | – |

### (c) Small routine change (other count, position, speed)

| Step | Who | Typical time | Source |
|---|---|---|---|
| Change program parameters (count, offset, position) | In-house engineer or integrator call-out | no verified data | – |
| Check that the motion envelope and speed don't grow (otherwise new risk); document the "not substantial" decision; risk assessment under BetrSichV/ArbSchG still applies | Operator company | no verified data | DGUV FAQ; BMAS paper |
| Test run, release to production | Engineer / shift lead | no verified data | – |

*Note:* the claim that SMEs already handle such small changes themselves after handover was **refuted** in verification (0–3), so who does it today is open.

## 2. Ways of programming today and where AI is used

| Method | How a change works | AI today |
|---|---|---|
| **(i) Teach pendant / vendor language** (RAPID, KRL, URScript) | Engineer jogs the robot to positions, edits code on the controller; needs vendor training | Research only: a locally run Llama 3.1 70B edited ABB RAPID routines (see section 4) |
| **(ii) Offline programming** (RoboDK, RobotStudio) | Engineer builds the program in simulation and moves part of the FAT onto a digital twin, then touches up positions on site after calibration | ABB RobotStudio AI Assistant, KUKA iiQWorks.Copilot (see existing report) |
| **(iii) No-code / task-level apps** (cobot palletizing wizards, graphical programming) | Operator or engineer fills in box size, pattern and layers in an app | Augmentus, vision-based setup (existing report). **No independent measurement of wizard time savings was found** |

Independent evidence on task-level programming ([arXiv 2303.02340](https://arxiv.org/abs/2303.02340v1), UR10e, non-experts, small sample n = 5–17):
- pick-and-place, 10 objects: programming **51.7 % faster** than the teach pendant, learning **44.9 % slower**;
- machine tending, 2 objects: programming **15.2 % faster**, re-programming **26.1 % faster**, learning **43.7 % slower**.

Gains are biggest for repetitive multi-object tasks like stacking and smallest for short programs.

## 3. Time, cost and who does it

**What is verified:** on-site commissioning of a pre-tested cobot cell takes 1–2 days (integrator quote, vendor blog). Everything else, including German integrator day rates, per-step durations for changeovers, the cost of each programming method and how often SMEs re-task, has **no verified data**. A Fraunhofer IPA guide gives engineering costs for *humanoid* robots (e.g. €30,400 for material transport in 2028), but these are forecasts for a different technology and should not be used as a benchmark ([Fraunhofer IPA](https://www.ipa.fraunhofer.de/content/dam/ipa/Leitfaden_Wirtschaftlichkeit_Revision_260512.pdf)).

### Comparison per scenario

Times and costs are **qualitative**; no verified numbers exist per cell.

| Scenario | Teach pendant | Offline programming | No-code app | Local AI agent (ours) |
|---|---|---|---|---|
| **(a) New installation** | Long; integrator; vendor-language expert | Shorter on site (part of FAT moved to simulation); simulation expert | Fast for standard palletizing on supported cobots; integrator still does safety and CE | **No real gain**: mechanics, safety, CE, FAT/SAT dominate. Adds skill building and local hardware |
| **(b) New box / pattern** | Integrator call-out; waiting time + programming | In-house engineer if trained; touch-up on site | Operator can enter new pattern if the app supports it | **Gain for the programming part** if a tested skill covers it; gripper change and force re-validation unchanged |
| **(c) Small routine change** | Call-out or in-house engineer for a few parameters | Possible but heavy for a small change | Operator, if the parameter is exposed in the app | **Strongest gain:** operator states the change in plain language; agent fills skill parameters; guards and simulation check before moving |
| **Skill needed** | Vendor-language programmer | Simulation/OLP engineer | Trained operator | Operator for use; expert to build skills |

## 4. Our approach in the same steps

**What it shortens or removes**
- Programming of parameter-level changes (scenario c and the programming part of b): the operator gives the instruction, a tested skill does the motion. Evidence: Llama 3.1 70B, running locally via Ollama at a German production-systems maker (AKE Technologies), changed RAPID arguments with 99.4–99.6 % best-of-10 accuracy on 1,720 routines; adding an offset 92.0 %, reversing a movement 83.7%. Strictly scored (all 10 outputs correct): only about 74 %, 40 % and 53 % ([arXiv 2511.11125](https://arxiv.org/html/2511.11125v1)).
- Waiting time for an integrator for small changes, *if* a skill exists for that change.

**What it leaves untouched**
- Grippers, fixtures, part presentation, vision, calibration.
- Safety: substantial-modification test, force measurement on cobots, documentation.
- FAT/SAT and handover for new cells.

**What it adds**
- Building and testing skills (expert work, e.g. with Claude Code; our own two-robot handover needed five attempts in simulation).
- Local hardware and model upkeep (cost: no verified data).
- New risks that need guards:
  - **Small models fail at long tool chains.** On a 54-task pick-and-place benchmark with a box environment, the frontier model scored 93.5 % in tool-calling mode. Local 7–8B models scored 0–15 %, Qwen3-8B 53.7 % but 392 s per task ([arXiv 2601.19510](https://arxiv.org/pdf/2601.19510), conflict of interest: authors from TII/Falcon).
  - **Wording sensitivity.** Changing one word ("ask" → "inquire") changed success rates substantially; simulation checks helped but some local-size models still never succeeded on certain tasks ([RoboEval, arXiv 2311.11183](https://arxiv.org/pdf/2311.11183)).
  - **LLMs don't judge safety reliably.** The best model completed hazardous tasks safely and successfully only 64 % of the time; Qwen 7B 21 %. One model recognised a human hazard in 100 of 100 episodes and still acted unsafely every time. High-level skills far outperformed raw pose control and code generation ([arXiv 2512.04308](https://arxiv.org/pdf/2512.04308)).

These three results support the design we already chose: few tested, guarded skills; the model only fills in parameters; safety limits in code, outside the model; simulation check and human confirmation before moving.

## 5. Worked example: change the stacking pattern of an existing box-stacking cell

Assumptions: same box, same gripper, new pattern (e.g. 3×3 instead of 2×5), no growth in motion envelope or speed, so not a substantial modification.

**All times below are our own estimates, not verified data.** No euro costs are given because no verified German rates exist: cost = hours × the company's or integrator's rate, plus waiting time.

| Variant | Who | Hands-on time (estimate) | Waiting time (estimate) | Notes |
|---|---|---|---|---|
| Teach pendant | Integrator or in-house programmer | 2–8 h | days to weeks if an integrator must come | Most expensive when an external call-out is needed |
| Offline programming | In-house OLP engineer | 1–4 h simulation + 0.5–2 h on-site touch-up | low if the engineer is in-house | Needs a maintained digital twin |
| No-code palletizing app | Operator | 0.5–2 h | none | Only if the cell has such an app and the pattern fits its options |
| **Local AI agent** | Operator | minutes to state the change + 0.5–1 h test run | none | Only if a tested stacking skill covers the pattern. If not, an expert builds the skill first (hours to days) |
| *Common to all* | Shift lead / safety officer | document "not substantial" decision, test run, release | – | Unchanged by the method |

Our RoboDK demo shows the agent side: "stack Box 2–10 on Box 1" ran as a single `stack` tool call. Building a new skill (two-robot handover) took Claude Code five attempts in simulation.

## 6. Honest value assessment

| Benefit | Rating | Why |
|---|---|---|
| Small routine changes on cells **without** a no-code app (industrial robots, mixed vendors) | **Strong** | Programming is the bottleneck, the change is parameter-level, and the law keeps it light; task-level interfaces show −15 to −52 % programming time |
| Faster skill building for experts (with Claude Code) | **Medium** | Plausible from our own work, but not measured independently |
| Changeover to a new pattern on cobots **with** a palletizing wizard | **Weak** | The wizard already lets operators do it; the gap is unproven until both are timed side by side |
| New box size needing a new gripper or force re-validation | **Weak** | Mechanics and safety dominate; the agent helps only with the programming part |
| New installation | **None** | FAT/SAT, CE, mechanics and safety dominate; the agent adds work (skills, hardware) |
| Robot uptime | **Unknown** | No data on how often SMEs re-task or how long robots sit idle waiting |

Transfer to other tasks: likely for sorting and kitting with fixed part presentation; smaller for machine tending (short programs); not covered for vision-dependent tasks.

## 7. Open questions for SME interviews

1. How often do you change palletizing or pick-and-place cells (new box, pattern, count)? Who does it, and what does one integrator call-out cost in time, euros and waiting time?
2. How do you and your DGUV inspector treat a new stacking pattern or box size: a new risk or not? What do you document? (Re-check under the Machinery Regulation from 20 Jan 2027.)
3. Do your cells have a no-code palletizing app? How long does a pattern change take with it, and what can't it do?
4. Which programming skills do you have in-house (none, operator with app, programmer)?
5. Would operators accept plain-language commands, and with what confirmation step?
6. Is a local on-site system (no cloud) a requirement, a plus, or irrelevant for you?

## Caveats

- **Evidence gaps:** no verified German integrator rates, per-step times, method costs, wizard time savings or re-tasking frequency. Every time in sections 3 and 5 is qualitative or a labelled estimate.
- **Source quality:** all AI evidence is from simulation or offline tests, mostly non-peer-reviewed preprints testing 2023–2025 models; newer models may do better. Process and duration claims come from an integrator blog and a vendor blog. The task-level study has small samples and no significance tests.
- **Regulation timing:** the Machinery Regulation (EU) 2023/1230 replaces Directive 2006/42/EG on 20 Jan 2027 with a similar definition of substantial modification; DGUV and BMAS guidance should be re-checked after that date.
- **Refuted in verification (left out):** SMEs already make small cobot changes themselves; an operator automating its own cell automatically becomes the manufacturer; Fraunhofer's "enormous" engineering effort and no-payback finding for picking; RoboEval's 1.25–48.75 % figures.
