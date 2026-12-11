# Competitive and Research Landscape: Natural-Language / LLM-Based Industrial Robot Programming (as of Dec 2026)

Scope note: 15 search/fetch calls. Where a claim comes from a single secondary source it is flagged. "Shipping" = commercially available; "Announced/Demo" = shown or promised only. Items marked [bg] are well-known papers cited from arXiv IDs without re-fetching in this session.

## 1. Robot vendor AI copilots/assistants: what is shipped vs announced, cloud vs edge?

### Takeaway
Big vendors have shipped (ABB) or announced (KUKA, FANUC, Siemens) LLM assistants, but they are mostly cloud-hosted (Azure OpenAI, Google Gemini Enterprise), and most are documentation/code helpers that keep a human expert in the loop rather than letting non-programmers drive the robot directly. None found is locally hosted, vendor-neutral and exposed over MCP.

### Cited Findings
**ABB (shipping)**
- ABB launched the RobotStudio AI Assistant in Sept 2025. It is included at no extra cost with a RobotStudio Premium subscription. It is an LLM with RAG over ABB manuals and reads the user's active RobotStudio project/RAPID code — [ABB press release](https://www.abb.com/global/en/news/129285); [ABB product page](https://www.abb.com/global/en/areas/robotics/products/software/robotstudio-suite/robotstudio-ai-assistant)
- ABB states it "cannot program a robot entirely by itself without knowledge and input from a user". Code suggestions must be reviewed and approved by the user before they reach a controller. Target users: less experienced users, students, and experts troubleshooting — [Engineering.com](https://www.engineering.com/abbs-new-robotstudio-ai-assistant-helps-program-robots/); [Automation.com](https://www.automation.com/en-us/products/september-2025/abb-robotics-generative-ai-assistant-robotstudio)
- Deployment model: not stated in the sources found (the underlying LLM provider and whether it runs in the cloud are unconfirmed).

**KUKA (announced; release status unconfirmed)**
- iiQWorks.Copilot is a chatbot that translates natural-language prompts into executable robot code inside KUKA's offline programming and simulation. It was co-developed with Microsoft Industry Solutions Engineering and runs on **GPT-4o via Azure OpenAI (cloud)** with RAG over KUKA data — [Microsoft customer story](https://www.microsoft.com/en/customers/story/24526-kuka-azure-ai-foundry-models); [KUKA iiMagazine Jul 2025](https://www.kuka.com/en-de/company/iimagazine/2025/07/iiqworks-copilot-ai-assistant-for-easy-robot-programming)
- KUKA claims internal users cut programming time for simple tasks by up to 80% (marketing claim). It admits users still need basic knowledge of robot programming, OLP and simulation. It was shown at automatica (June 2025), with a "first version by year-end 2025" — [KUKA iiMagazine](https://www.kuka.com/en-de/company/iimagazine/2025/07/iiqworks-copilot-ai-assistant-for-easy-robot-programming); [KUKA automatica 2025](https://www.kuka.com/en-se/company/press/news/2025/06/kuka-highlights-automatica-2025)
- iiQKA.OS2 (March 2025) is marketed as "AI-capable" and ready for ISO 10218:2025 — [KUKA press](https://www.kuka.com/en-de/company/press/news/2025/03/iiqka_os2-launch)

**FANUC (demo, cloud-tied)**
- 13 May 2026: FANUC announced an "AI-Powered Agent System for Industrial Robots" built with **Google Cloud Gemini Enterprise**. It takes natural-language instructions, recognizes objects and autonomously operates FANUC cobots and industrial robots in one cell. It was a **demo** at FANUC's May open house, with no launch date or pricing. All FANUC robots will be supported on Intrinsic's Flowstate. FANUC also offers ROS drivers and a Python/external control interface, and is in the Gemini Robotics Trusted Tester Program. The release does not say whether processing is cloud, on-prem or edge, and does not mention MCP — [FANUC news release](https://www.fanuc.co.jp/en/profile/pr/newsrelease/2026/notice20260513.html)
- A secondary source claims FANUC's Zero Downtime platform gained an LLM layer that explains anomalies and suggests code corrections. This is unverified against FANUC documentation — [EVS guide 2026](https://www.evsint.com/generative-ai-industrial-robotics-foundation-models-code-generation-2026/)

**Siemens (shipping for PLC/engineering; robotics-specific details unclear)**
- Siemens Industrial Copilot (with Microsoft) "generates, optimizes and debugs complex automation code". Siemens showed an agent orchestrator at Automate 2025 and announced "nine industrial copilots" at CES (Jan 2026) — [Siemens Industrial Copilot](https://www.siemens.com/industrial-copilot); [Siemens CES 2026 press](https://news.siemens.com/uk-ua/siemens-unveils-technologies-to-accelerate-the-industrial-ai-revolution-at-ces-2026/); [Siemens AI agents](https://news.siemens.com/et-ee/ai-agents-manufacturing/)
- A trade piece describes Siemens putting Copilot AI on the shop floor via Industrial Edge, i.e. an edge/on-prem direction (it may recycle CES 2025 material) — [AI Magazine May 2026](https://publication.aimagazine.com/ai-magazine-may-2026-issue-42/0382693001778579061/p102)
- Siemens publishes developer guidance on MCP, so it is aware of MCP as an integration pattern — [Siemens developer MCP how-to](https://developer.siemens.com/resources/how-tos/mcp.html)

**Universal Robots (AI hardware shipping; no LLM programming found)**
- The UR AI Accelerator combines an NVIDIA Jetson AGX Orin (edge) with PolyScope X and targets perception/AI apps. I found no natural-language programming feature in PolyScope X — [Automation Distribution blog](https://automationdistribution.com/blog/polyscope-x-universal-robots-raises-the-bar-for-cnc-machine-tending-automation/)
- A community/open-source "nUR MCP Server" exists for controlling UR robots via LLMs. It is third-party, not from UR — [mcpservers.org nUR MCP](https://mcpservers.org/servers/nonead/nUR_MCP_SERVER)

**Yaskawa, Doosan, Techman, Kassow**
- I found no LLM assistant announcements. Yaskawa appears among NVIDIA GTC 2026 physical-AI partners (simulation/Jetson tooling, not a chatbot) — [Automate.org GTC 2026](https://www.automate.org/ai/industry-insights/nvidia-declares-big-bang-of-physical-ai-at-gtc-2026)

### Inferences
- Incumbent assistants mostly sit in the **engineering/offline programming tool**, aimed at integrators and engineers, and require expert review. Letting a shop-floor non-programmer command a running cell is mostly demo-stage (FANUC).
- The dominant deployment pattern is **hyperscaler cloud LLMs** (Azure OpenAI for KUKA and Siemens, Google Gemini for FANUC). Local/on-prem LLM is therefore a real, though narrow, differentiator, mainly for data-sovereign SMEs (e.g. EU/German Mittelstand). Siemens' edge strategy is the main threat to that angle.
- Each vendor assistant is locked to its own brand. Cross-vendor coverage (ABB + UR in the project) is a second differentiator, but Augmentus, Wandelbots and Intrinsic already pursue it.

### Gaps
- Whether KUKA iiQWorks.Copilot actually shipped by Dec 2026, and its pricing, is unconfirmed.
- ABB's LLM provider and hosting model were not found.
- I did not search for any ABB AppStudio AI feature or SPS Nov 2026 announcements (results did not surface them).
- Doosan, Techman and Kassow LLM features: no reliable sources found.

## 2. Startups and tools doing natural-language robot programming

### Takeaway
The closest commercial analogues are Augmentus (plain-language, multi-brand, outputs native code, aimed at high-mix manufacturing) and the Intrinsic/Google + FANUC stack. Foundation-model companies (Covariant, Physical Intelligence) target learned manipulation rather than programming industrial cells with tested skills.

### Cited Findings
- **Augmentus AutoPath (shipping, vendor claims):** "Describe the job in plain language" and the system plans, verifies and prepares the robot program from CAD or 3D scans. It supports ABB, FANUC, KUKA, Yaskawa, Kawasaki, UR and Techman, and outputs editable native robot code. Built-in skills cover welding, polishing, thermal spray and blasting. It claims under 20 minutes versus 9–12 hours of manual programming (marketing) — [Augmentus site](https://www.augmentus.tech/); [Canadian Metalworking](https://www.canadianmetalworking.com/canadianmetalworking/product/automationsoftware/ai-based-system-writes-robot-program-from-operator-description)
- **Intrinsic (Alphabet → Google):** Flowstate is a web-based, hardware- and AI-agnostic robot application environment. In Feb 2026 Intrinsic moved into Google to work with Gemini, Google Cloud and DeepMind (cloud-centric) — [CNBC Feb 2026](https://www.cnbc.com/2026/02/28/google-wants-intrinsic-to-be-android-for-robots-moves-into-physical-ai.html); [The Robot Report](https://www.therobotreport.com/intrinsic-is-joining-google-to-advance-physical-ai-in-robotics/)
- **Gemini Robotics (DeepMind):** a vision-language-action (VLA) model based on Gemini 2.0, available to developers via the Gemini API — [Wikipedia: Gemini Robotics](https://en.wikipedia.org/wiki/Gemini_Robotics)
- **Wandelbots NOVA:** a vendor-independent robot programming platform, expanded in Feb 2026 (single secondary source). I found no natural-language feature confirmed — [Straits Research mention](https://straitsresearch.com/report/robot-software-market)
- **Covariant RFM-1 (Mar 2024):** an 8B-parameter multimodal robot foundation model trained on warehouse picking data. It accepts text prompts and targets warehouse bin-picking, not SME cell programming — [IEEE Spectrum](https://spectrum.ieee.org/covariant-foundation-model); [TechCrunch](https://techcrunch.com/2024/03/11/covariant-is-building-chatGPT-for-robots)
- **RobCo:** sources found describe AI path planning only, with no LLM interface confirmed — [Augmentus search context / RobCo coverage unclear]. See Gaps.
- **Industrial VLA reality check:** a 2026 Siemens factory case study adapts a pretrained VLA policy to a packaging task (picking transparent bags from clutter) — [arXiv 2605.27461](https://arxiv.org/html/2605.27461)
- An industry guide claims LLM code generation and AI-assisted OLP are in "measurable production use" in 2026, while VLA end-to-end manipulation is still at pilot stage. It also warns that LLM code can be syntactically valid but kinematically invalid (unreachable paths) and needs reachability and collision checks (secondary, non-peer-reviewed) — [EVS guide 2026](https://www.evsint.com/generative-ai-industrial-robotics-foundation-models-code-generation-2026/)

### Inferences
- The SME-relevant segment (plain-language commands for pick/place, palletizing and drawing-type tasks on cobots) is contested by Augmentus (process paths) and soon by FANUC/Intrinsic. Few offer **local LLM + small tested skill set + safety guards** for generic material handling. The project's niche is narrow but not empty-proven.
- Foundation-model players (Covariant, Physical Intelligence, Figure) solve a different problem (learned dexterity). For a capstone they are context, not direct competitors.

### Gaps
- No sources were retrieved for Physical Intelligence (pi0), Figure, Mujin, Micropsi (MIRAI), Vention MachineMotion AI, Flexxbotics, or Ready Robotics (I recall Ready Robotics shut down in 2024, but this is unverified here). These need a follow-up search.
- Covariant's 2024 licensing deal with Amazon (founders joined Amazon) is from background memory and unverified this session.
- RobCo LLM features: unconfirmed.

## 3. RoboDK AI/LLM/MCP and robotics MCP servers generally

### Takeaway
RoboDK has an official GPT-based documentation chatbot (since 2023), but no official MCP server was found. At least two community RoboDK MCP servers already exist, and ROS has a popular MCP server. "RoboDK + MCP + LLM" is therefore **not novel by itself**. Differentiation must come from tested skills, safety guards, local models and an SME workflow.

### Cited Findings
- RoboDK blog (1 Nov 2023, updated Dec 2024): the "RoboDK Virtual Assistant" runs on OpenAI GPT-3.5-turbo with LlamaIndex RAG over RoboDK docs, forum and blog (cloud). It claims to answer more than 75% of forum queries. Future plans include LangChain agents, in-app integration with station context, and natural-language behavior description. MCP is not mentioned — [RoboDK blog post (API)](https://robodk.com/blog/wp-json/wp/v2/posts/6670)
- **Community RoboDK MCP servers:**
  - lilyuppi/mcp_robodk: a stdio MCP server for Claude Desktop/IDEs. Tools control RoboDK sessions, manage stations, add robots and inspect the station tree, plus `robodk.start` — [Glama: mcp_robodk README](https://glama.ai/mcp/servers/@lilyuppi/mcp_robodk/blob/d13a05d2f8702b2f1eb5e55f80c5584bc37f7ec9/README.md)
  - Mr-Span robodk-mcp-gemini: a 33-tool FastMCP server with an optional Gemini copilot add-in. It requires RoboDK 6.2+, works with Gemini/Claude Desktop/Cursor, **blocks hardware execution modes by default**, and is MIT licensed — [LobeHub listing](https://lobehub.com/mcp/mr-span-robodk-mcp-gemini)
- **ROS:** robotmcp/ros-mcp-server (Apache-2.0) connects Claude/GPT/Gemini to ROS/ROS 2 via rosbridge without modifying robot code, with a companion robot-mcp-client. Listings report roughly 1k+ GitHub stars, with inconsistent numbers across listings — [Open Robotics Discourse release](https://discourse.openrobotics.org/t/ros-mcp-server-release/50024); [robot-mcp-client](https://github.com/robotmcp/robot-mcp-client)
- **Other robotics MCP servers:** nUR MCP Server (UR robots) — [mcpservers.org](https://mcpservers.org/servers/nonead/nUR_MCP_SERVER); SO-ARM100 robot_MCP — [mcpservers.org](https://mcpservers.org/hi/servers/IliaLarchenko/robot_MCP); ros2_medkit MCP server — [selfpatch docs](https://selfpatch.github.io/ros2_medkit/tutorials/mcp-server.html); dgaida/robot_mcp — [API ref](https://dgaida.github.io/robot_mcp/mcp_api_reference)
- A Chalmers student thesis also surfaced for "RoboDK MCP LLM" (contents not reviewed) — [Chalmers ODR](https://odr.chalmers.se/bitstreams/aa7b0f1b-8f89-449a-91b4-15a23aa8ccc0/download)

### Inferences
- The existing RoboDK MCP servers expose **low-level API primitives** (stations, items, moves). The capstone's angle of a small set of **tested, higher-level skills with guards** (pick_place, stack, draw) plus a local LLM is a design choice, not a new capability. Its value must be shown through reliability and safety evidence.
- Mr-Span's default hardware-blocking shows that safety-by-default is already a community expectation.

### Gaps
- Star counts, activity dates and maturity of the RoboDK MCP repos were not verified.
- Whether RoboDK shipped an in-app AI assistant in 2025–26 was not confirmed.

## 4. Academic work: LLM robot programming, industrial settings, and safety

### Takeaway
The literature has moved from free-form code generation (Code as Policies) toward LLMs composing **verified skill libraries**, with reported success around 95% in narrow industrial lab tests. Safety work shows LLM-controlled robots can be jailbroken 100% of the time without external guardrails, and supports rule-based or formal plan checking outside the LLM.

### Cited Findings
**Foundational [bg]**
- SayCan: the LLM picks among pre-trained skills, weighted by affordance/value functions — [arXiv 2204.01691](https://arxiv.org/abs/2204.01691)
- Code as Policies: the LLM writes Python policy code calling perception/control APIs — [arXiv 2209.07753](https://arxiv.org/abs/2209.07753)
- ProgPrompt: programmatic prompts with available actions/objects for situated plans — [arXiv 2209.11302](https://arxiv.org/abs/2209.11302)
- Microsoft "ChatGPT for Robotics": design principles (high-level function library, human-in-the-loop feedback, simulation first) — [arXiv 2306.17582](https://arxiv.org/abs/2306.17582)
- VoxPoser: LLM + VLM compose 3D value maps for zero-shot manipulation — [arXiv 2307.05973](https://arxiv.org/abs/2307.05973)
- RoboCodeX: multimodal code generation for robot behavior synthesis — [arXiv 2402.16117](https://arxiv.org/abs/2402.16117)

**Industrial / SME-focused (2025–2026)**
- "Semi-Automated Programming of Industrial Robotic Systems Using LLMs and Standardized Data Model" (Robotics, 2026): natural language is turned into robot programs, with up to 95% success (Claude Sonnet 3.7) in its scenario. A standardized data model makes inputs deterministic. It explicitly cites SMEs being excluded by vendor languages (KRL, RAPID) — [MDPI Robotics 15(4):79](https://doi.org/10.3390/robotics15040079)
- IMR-LLM: industrial multi-robot task planning and program generation. It argues generic prompting fails to align with constrained industrial execution environments — [arXiv 2603.02669](https://arxiv.org/pdf/2603.02669)
- RoboCritics (2026): expert-informed critics for reliable end-to-end LLM robot programming (findings not retrieved) — [arXiv 2603.06842](https://arxiv.org/pdf/2603.06842)
- Fine-tuned LLMs for URScript: 20,000 synthetic samples from 514 validated human examples (2025) — [arXiv 2511.11125](https://arxiv.org/pdf/2511.11125v1)
- A KTU thesis (2026) uses an LLM planner over predefined robot skills executed via Behaviour Trees — [KTU ePubl](https://epubl.ktu.edu/object/elaba:300259047/300259047.pdf)
- Capability-driven skill generation with RAG over existing libraries/interfaces — [arXiv 2505.03295](https://arxiv.org/pdf/2505.03295); SkillComposer (reusable skills for natural-language robot programming) — [arXiv 2608.14944](https://arxiv.org/pdf/2608.14944)
- Embodied intelligent industrial robotics framework survey — [arXiv 2505.09305](https://arxiv.org/pdf/2505.09305)
- A comparative HRI study found Claude 3.5 Sonnet had about a 95% code success rate, but objects collided in more complex scenarios — [Applied AI, T&F](https://www.tandfonline.com/doi/full/10.1080/08839514.2024.2439610)

**Safety**
- RoboPAIR (UPenn, Oct 2024): the first jailbreak algorithm for LLM-controlled robots. It reached a **100% attack success rate** on a Unitree Go2, a Clearpath Jackal and NVIDIA Dolphins (driving simulator), covering harmful tasks such as bomb delivery and human collision — [arXiv 2410.13691](https://arxiv.org/abs/2410.13691); [IEEE Spectrum](https://spectrum.ieee.org/jailbreak-llm); [CMU ML blog](https://blog.ml.cmu.edu/2024/10/29/jailbreaking-llm-controlled-robots/)
- RoboGuard (Mar 2025): a two-stage guardrail. Offline, it grounds safety rules into temporal-logic specifications. Online, it checks and repairs LLM plans against them, and is resistant to jailbreaks in simulation and on a real Jackal — [arXiv 2503.07885](https://arxiv.org/abs/2503.07885)

### Inferences
- The project's architecture (the LLM chooses among tested skills via MCP, and deterministic guards sit outside the LLM) matches the literature's "safer" pattern (SayCan, skill libraries, RoboGuard). That supports the design, but it also means the architecture is **mainstream, not novel**.
- Credible differentiation would need evidence: a guard layer that is independent of the LLM (workspace limits, speed caps, reachability/collision pre-check in RoboDK simulation before execution), jailbreak/red-team tests à la RoboPAIR, and a measured success rate for non-programmer instructions.
- Industrial safety standards (ISO 10218:2025, ISO/TS 15066) still apply. An LLM layer does not replace certified safety functions, which should be stated explicitly in the evaluation.

### Gaps
- No head-to-head study was found comparing code generation and skill-library execution under identical industrial conditions. Reported success rates come from different benchmarks.
- No sources found on certification/standards bodies addressing LLM control of industrial robots.
- No user studies found with actual SME non-programmers using such systems in production.
