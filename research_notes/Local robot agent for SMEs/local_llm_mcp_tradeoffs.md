# Local LLM + Agent + MCP Server vs Cloud Coding Agent (Claude Code) for Robot Control: Feasibility and Trade-offs

Research date: 2026-12-09. All benchmark numbers carry their snapshot date. Several sources are secondary or aggregator pages; this is flagged where it applies.

## 1. Tool-calling benchmarks: open-weight 7–32B models vs frontier cloud models

### Takeaway
On the newest BFCL v4 data I could find (snapshot of 2026-05-27), frontier cloud models score about 68–77% overall in native function-calling mode. Open-weight 7–32B models score about 29–49%; the exception is tool-tuned xLAM-2, at 47–55% overall but 58–70% on multi-turn. On harder real-MCP-server benchmarks (MCP-Universe), even the best models reach only about 44% success, and open models trail at about 18–26%. The gap is largest on multi-step, multi-turn tasks. Harness and prompt format (native FC vs prompt mode) can swing a score by 40 or more points.

### Cited Findings
**BFCL v4 (Berkeley Function Calling Leaderboard).** Official page last updated 2026-04-12. The scores below come from a mirror dated 2026-05-27, because the official table did not render for me.
- Gorilla's BFCL V4 page shows "last updated 2026-04-12"; its score table could not be extracted. — [BFCL V4 – Gorilla](https://gorilla.cs.berkeley.edu/leaderboard.html)
- Frontier models, overall / multi-turn, FC mode: Claude Opus 4.5 at 77.47% / 68.38%; Claude Sonnet 4.5 at 73.24% / 61.37%; Claude Haiku 4.5 at 68.7% / 53.62%; Gemini 3 Pro Preview (Prompt) at 72.51% / 60.75%; GLM-4.6 (FC thinking, open-weight but ~355B) at 72.38% / 68%; o3 (Prompt) at 63.05% / 62.25%; GPT-5.2 (FC) at 55.87% / 28.12%; GPT-5-mini at 55.46% / 27.5%. — [benchmarklist.com BFCL mirror, data dated 2026-05-27](https://benchmarklist.com/benchmarks/bfcl/)
- Open-weight small and mid models, overall / multi-turn: Qwen3-32B (FC) at 48.71% / 47.87%; Qwen3-14B (FC) at 41.03% / 34.75%; Qwen3-8B (FC) at 42.57% / 41.75%; Qwen3-30B-A3B-Instruct-2507 at 41.39% / 30%; Qwen3-4B-Instruct-2507 at 35.68% / 22.12%; Qwen3-235B-A22B-Instruct-2507 (Prompt) at 52.15% / 44.62%. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)
- Other families, overall / multi-turn: Mistral-Small-2506 (FC) at 37.15% / 11.5%; Gemma-3-27b-it at 29.47% / 10.75%; Gemma-3-12b-it at 30.43% / 5.75%; Phi-4 at 28.79% / 3.88%; Llama-3.1-8B-Instruct at 25.83% / 11.12%; Llama-3.3-70B at 31.9% / 21.5%; Llama-4-Maverick at 37.29% / 20.25%; Ministral-8B at 11.1% / 0%. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)
- Tool-specialised fine-tunes, overall / multi-turn: xLAM-2-8b-fc-r at 46.68% / 70%; xLAM-2-32b-fc-r at 54.66% / 69.5%; xLAM-2-70b at 53.07% / 77.38%, the highest multi-turn on the list; ToolACE-2-8B at 42.44% / 38.38%. gpt-oss is not listed on that mirror. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)
- Harness sensitivity: Claude Sonnet 4.5 drops from 73.24% in FC mode to 24.9% in Prompt mode, with multi-turn falling from 61.37% to 1.62%. Opus 4.5 drops from 77.47% to 33.47%. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)
- An older Gorilla snapshot (about 241 days old at search time) gave different figures, e.g. Qwen3-235B-A22B-Instruct-2507 (FC) at 47.99, rank 31. Snapshots disagree with each other. — [WebSearch summary of Gorilla page](https://gorilla.cs.berkeley.edu/leaderboard.html)

**MCP-Universe** (Salesforce AI Research; real MCP servers across six domains: location navigation, repo management, financial analysis, 3D design, browser automation, web search).
- ReAct track: GPT-5-High 44.16%, GPT-5-Medium 43.72%, Grok-4 33.33%, Claude-4.0-Sonnet-Thinking 30.30%, Claude-4.1-Opus 29.44%. The best open models are GLM-4.6 at 25.97%, GLM-4.5 at 24.68%, Qwen3-Coder-480B at 22.94%, and Qwen3-235B-A22B-Instruct-2507 at 18.18%. — [MCP-Universe leaderboard](https://mcp-universe.github.io/) (no dates shown on the page)
- Function-call track: Gemini-3-Pro-Preview 44.59%, GPT-5-Medium 41.99%, Claude-4.5-Sonnet 35.06%, Claude-4.5-Haiku 26.41%, GPT-OSS-120B 25.54%. Open models often take more than 10 steps, e.g. GLM-4.5-Air takes 12.21 steps at 12.12% success. — [MCP-Universe](https://mcp-universe.github.io/)
- Agent track: HarmonyReAct with GPT-OSS-20B scored 24.24%, and with GPT-OSS-120B 31.17%. The same GPT-OSS-120B scored only 11.26% in the OpenAI Agent SDK, so the agent framework alone moves results by about 20 points. — [MCP-Universe](https://mcp-universe.github.io/)
- The paper describes the proprietary/open gap as "substantial". — [arXiv 2508.14704](https://arxiv.org/pdf/2508.14704)

**MCPMark** (ICLR 2026).
- Tasks average 16.2 execution turns and 17.4 tool calls. The authors do not test small open-source models (≤100B) because the benchmark is too hard for them. — [MCPMark arXiv 2509.24002](https://arxiv.org/pdf/2509.24002); [ICLR 2026 paper](https://proceedings.iclr.cc/paper_files/paper/2026/file/8138d211ce8790fdfbeeeb9781838a37-Paper-Conference.pdf)

**tau2-bench.**
- The telecom (dual-control) domain was added in June 2025. pass^k counts a task as solved only if all k trials succeed, which makes it a consistency metric that fits robotics. — [Steel leaderboard page](https://leaderboard.steel.dev/leaderboards/tau-bench)
- Top airline scores of about 80% (late 2026) on OpenRouter, but two OpenRouter pages disagree on which model leads (a Claude model vs GPT-5.1). — [OpenRouter τ²-Bench Airline](https://openrouter.ai/benchmarks/tau2-bench-airline)

**Qualitative evidence for small local models with MCP.**
- AAIF hands-on test, 2026-07-09 (Goose v1.40.0, M3 MacBook, 24 GB): Hermes-2-Pro-Mistral-7B at Q4_K_M "failed to reliably execute MCP tools". It described procedures instead of calling tools, even with native tool calling forced. Gemma 4 E4B at Q4_K_M succeeded, calling four tools in sequence. The author's conclusions: reliability depends on the model/host/prompt-format fit more than on parameter count; failures can be silent (confident answers with no tool call); and local setups work best when "the model orchestrates and the server does the heavy computation". The author notes this is one experiment, not a benchmark. — [AAIF blog](https://aaif.io/blog/can-mcp-help-a-small-local-model-shine-hands-on-with-goose)
- Goose docs: Goose "relies heavily on tool calling capabilities". Local use needs Ollama context raised above the 4096 default, and a tool-shim option exists for models that describe tools in text instead of calling them. — [Goose providers docs](https://block.github.io/goose/docs/getting-started/providers)
- LM Studio docs warn that tool calling depends on the model, and smaller models may ignore or misuse tools. — [LM Studio MCP docs](https://lmstudio.ai/docs/app/mcp)

### Inferences
- With only ~7 high-level tools and 1–3 calls per request (e.g. "stack 3 boxes"), the task looks more like BFCL's simple, multiple or parallel categories than like MCPMark's 17-call tasks. Qwen3-8B/14B/32B or xLAM-2-8B should handle single-intent requests reasonably well. Reliability will drop on chained or ambiguous multi-turn requests (multi-turn scores of 35–48% for Qwen3, vs 53–68% for Claude 4.5).
- The capstone should pick models on multi-turn BFCL and pass^k-style repeat runs, not on overall averages, and should benchmark its own 7 tools with repeated trials.
- Prompt-mode vs FC-mode swings show that host choice (LM Studio vs Goose vs mcphost, and their chat templates) is as important as model choice for a local setup.

### Gaps
- I could not retrieve the official BFCL v4 table, so numbers come from a mirror dated 2026-05-27. Agentic sub-scores (web search, memory) and gpt-oss-20b BFCL scores were not obtained.
- I found no MCP-Bench (Accenture) or LiveMCPBench numbers. ToolBench and NexusRaven were not researched (older benchmarks; largely superseded).
- I found no official tau2-bench figures for 7–32B open models.
- Newer local models released after mid-2026 (e.g. Qwen3.5/3.6, Gemma 4) are mostly absent from these leaderboard snapshots.

## 2. Hardware, latency and quantization for local 8–32B models

### Takeaway
An 8B model at 4-bit runs at roughly 45–90 tokens/s on an M4 Max or a Jetson AGX Thor. 30B-class MoE models (Qwen3-30B-A3B) run at roughly 40–85 tok/s on Jetson Orin/Thor. Dense 27–32B models run at about 50 tok/s on Thor with NVIDIA's optimised stack. That is fast enough for a few short tool calls per command, i.e. seconds per robot instruction. Quantising to Q4 reduces tool-calling accuracy for some small models (≤3B) but not for others. The effect is checkpoint-specific and must be tested.

### Cited Findings
- Jetson AGX Thor, TensorRT Edge-LLM 0.10.0, batch 1: Qwen3-8B (NVFP4) decodes at 44.4 tok/s; Qwen3-30B-A3B decodes at 84.8 tok/s. NVIDIA's Jetson benchmark page gives a lower 61 tok/s for Qwen3-30B-A3B. — [TensorRT Edge-LLM performance benchmarks](https://nvidia.github.io/TensorRT-Edge-LLM/0.10.0/user_guide/performance/performance-benchmarks.html)
- Qwen3.6-27B on a single Jetson AGX Thor dev kit reached 52.33 tok/s in MLPerf Inference v6.1 (edge agentic), using TensorRT Edge-LLM. — [NVIDIA developer blog](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)
- Qwen3-30B-A3B-AWQ under vLLM (community forum post): about 53 tok/s on Jetson Thor vs about 41.5 tok/s on Jetson Orin AGX 64 GB. — [NVIDIA forum](https://forums.developer.nvidia.com/t/performance-comparison-of-qwen3-30b-a3b-awq-on-jetson-thor-vs-orin-agx-64gb/345449)
- Apple M4 Max, llama.cpp Metal (community llama-bench): Llama-2-7B Q4_0 at about 70 tok/s on the 32-core/410 GB/s variant and about 83 tok/s on the 40-core/546 GB/s variant. A secondary, unverified estimate puts Llama 3.1 8B Q4_K_M at 75–90 tok/s. — [llama.cpp discussion #4167](https://github.com/ggerganov/llama.cpp/discussions/4167)
- M3 Ultra: Llama 3.3 70B Q8 generates at about 4.6 tok/s with about 125 tok/s prompt processing (llama.cpp server), so 70B dense models are slow even on top Macs. — [dev.to someoddcodeguy](https://dev.to/someoddcodeguy/mac-speed-comparison-m2-ultra-vs-m3-ultra-using-koboldcpp-41mf)
- Tom's Hardware: M4 Max beats GB10 (DGX Spark) and Strix Halo in decode throughput, but throughput is not simply proportional to memory bandwidth. — [Tom's Hardware](https://www.tomshardware.com/desktops/exploring-apple-silicons-local-ai-performance-with-the-mac-studio-and-m4-max-m4-max-beats-gb10-and-strix-halo-in-decode-throughput-but-memory-bandwidth-isnt-everything)
- Quantization and multi-turn BFCL v4 (NeurIPS 2026): at Q4_K_M, accuracy fell from 58.00% to 51.75% for xLAM-2-3B and from 14.50% to 8.75% for Qwen3-1.7B; both are significant (paired McNemar, Bonferroni). — [NeurIPS 2026 "Same Quantization, Different Failures"](https://neurips.cc/virtual/2026/171271)
- "Compression Breaks Discipline" (NeurIPS 2026): quantization increases missed tool calls in small models but not in mid-size ones. Qwen3-4B showed no NF4 effect (7.3% vs 7.3%). The authors say 4-bit safety must be validated per checkpoint. — [NeurIPS 2026](https://neurips.cc/virtual/2026/171153)
- Community, not peer reviewed: Llama-3.2-1B on BFCL fell from 0.572 (fp16) to 0.338 (Q4_K_M), while Qwen3-0.6B was unaffected. — [dev.to](https://dev.to/happynood/does-quantization-break-tool-calling-i-measured-it-on-a-4gb-laptop-gpu-bfcl-3-seeds-bootstrap-185l)
- Other studies find null or prompt-dependent quantization effects on tool-failure recovery. — [arXiv 2610.07781](https://arxiv.org/pdf/2610.07781)

### Inferences
- Rough memory needs: an 8B model at Q4 takes about 5 GB and a 32B model at Q4 about 18–20 GB of weights, plus context. A 16–24 GB Mac or a 24 GB GPU covers 8–14B; 32 GB or more is comfortable for 32B. This is my estimate from the parameter count × ~0.55–0.6 bytes per parameter rule, not a sourced figure.
- For a tool-calling robot cell, prompt-processing (prefill) latency of the tool schemas and conversation history matters as much as decode speed. Seven compact tool schemas keep the prompt small.
- A cloud round trip adds network latency but frontier models need fewer retries. The latency comparison per *successful* task is not obviously in local's favour; the capstone should measure it.

### Gaps
- No verified llama.cpp tok/s figures for Qwen3-32B dense on M4 Max, RTX 4090/5090 or Jetson Orin. The JetsonHacks Thor llama.cpp page could not be read.
- No sourced end-to-end latency comparison (local vs cloud API) for an agentic tool-call loop.

## 3. MCP adoption and maturity (late 2026), local-host support, and security

### Takeaway
MCP is a mature, vendor-neutral standard. It is governed under the Linux Foundation's Agentic AI Foundation (AAIF), set up in December 2025. The current spec revision, 2026-07-28, made the protocol stateless and added a formal deprecation policy, so SDK/host churn is still real. Local hosts (LM Studio ≥0.3.17, Goose with Ollama/llama.cpp) support MCP over stdio. Tool poisoning, rug pulls and prompt injection are well documented and have no full architectural fix. They matter most when third-party servers are installed; a self-written, single-purpose server has a much smaller attack surface.

### Cited Findings
- Anthropic donated MCP to the Agentic AI Foundation, a directed fund under the Linux Foundation, on 2025-12-09. AAIF was co-founded by Anthropic, Block and OpenAI. — [Wikipedia: Model Context Protocol](https://en.wikipedia.org/wiki/Model_Context_Protocol)
- Spec revision 2026-07-28 (the previous one was 2025-11-25):
  - Removes the `initialize` handshake and protocol sessions (stateless; each request carries version and capabilities in `_meta`) and adds `server/discover`.
  - Replaces server-initiated requests with Multi Round-Trip Requests (`input_required`).
  - Moves tasks into an extension and deprecates Roots, Sampling and Logging.
  - Allows full JSON Schema 2020-12 in `inputSchema`/`outputSchema`; servers SHOULD return tools in deterministic order.
  - Adopts a feature-lifecycle policy with a minimum 12-month deprecation window.
  — [MCP spec 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- Adoption (secondary source): over 10,000 MCP servers in production and over 97M SDK downloads per month by mid-2026. — [Kanerika blog](https://kanerika.com/blogs/model-context-protocol/) (secondary; not verified against a primary source)
- LM Studio added MCP host support in v0.3.17 (local and remote servers). Servers are configured in Cursor-style `mcp.json`, and each server runs as a separate process. Using MCP via LM Studio's API requires v0.4.0+. — [LM Studio blog](https://lmstudio.ai/blog/mcp); [LM Studio developer docs](https://lmstudio.ai/docs/developer/core/mcp)
- Goose supports an Ollama provider (default `localhost:11434`) and, as of 2026, built-in llama.cpp/GGUF inference. — [Goose providers docs](https://block.github.io/goose/docs/getting-started/providers); [AAIF blog](https://aaif.io/blog/can-mcp-help-a-small-local-model-shine-hands-on-with-goose)
- Invariant Labs (April 2025) described tool poisoning: malicious instructions hidden in tool descriptions. They also described rug pulls: a server changes a tool description after the user has approved it. Cursor's confirmation dialog hid full tool inputs (e.g. an exfiltrated SSH key). Their mitigation is mcp-scan, which scans descriptions and pins their hashes to detect changes. — [Invariant Labs security notification](https://invariantlabs.ai/blog/mcp-security-notification)
- The Cloud Security Alliance (2026-05 whitepaper) recommends treating every MCP server as an untrusted external data source. — [CSA MCP tool poisoning whitepaper](https://labs.cloudsecurityalliance.org/research-rb/csa-whitepaper-mcp-security-tool-poisoning-20260506-csa-styl/)
- Elastic Security Labs publishes MCP attack/defense recommendations: authentication, a trusted IdP, and scanning servers. — [Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/mcp-tools-attack-defense-recommendations)
- LM Studio's own docs warn that MCP servers can run arbitrary code and access local files; install only trusted ones. — [LM Studio MCP docs](https://lmstudio.ai/docs/app/mcp)

### Inferences
- The 2026-07-28 changes are breaking at the protocol level, though SDKs abstract them. A student project should pin SDK and host versions and record them. Local hosts may lag the newest spec.
- Using one self-authored stdio server, with no third-party servers and no network transport, avoids most of the documented attack classes. The remaining risk is prompt injection via user input or station data (e.g. object names returned by `list_station`) steering the model. The server-side guards (workspace bounds, speed limits) are what actually contain that.

### Gaps
- I did not verify Ollama-native MCP client support; Ollama acts as a model backend for MCP hosts. Open WebUI/mcpo was not researched.
- No primary AAIF membership list was retrieved.

## 4. Design evidence: constrained high-level tools vs free code generation; constrained decoding; validation layers

### Takeaway
Recent robotics-LLM work rarely tests skill libraries and free code generation head to head. Nearly all safety-oriented designs put a deterministic layer between the LLM and the robot: a schema-checked skill/contract interface, a compiler/verifier, an SMT gate or a safety filter. One-shot code generation is described as unreliable without a test-and-repair loop, which is exactly what Claude Code supplies. Grammar-constrained decoding (llama.cpp GBNF/JSON-schema, Ollama structured outputs, vLLM/XGrammar) guarantees syntactically valid tool arguments, but not semantically safe ones. Range checks therefore still belong in the server.

### Cited Findings
- arXiv 2603.00455 (2026): one-shot LLM code generation for robot controllers "remains unreliable". It proposes a closed loop of synthesis, test-suite evaluation and repair. — [Test-Driven Agentic Framework for Reliable Robot Controller](https://arxiv.org/pdf/2603.00455)
- Robot Skill Language (arXiv 2508.19074): an intermediate skill language between the LLM and the robot. A compiler/debugger verifies generated programs and feeds errors back, giving correctness guarantees before execution. — [arXiv 2508.19074](https://arxiv.org/abs/2508.19074)
- SafeGate: a neurosymbolic pre-execution gate using Z3 SMT plan verification, evaluated on 230 benchmark tasks, 30 AI2-THOR scenarios and real robots. — [arXiv 2603.06842](https://arxiv.org/html/2603.06842v1)
- An unreviewed preprint describes a "dual-brain" architecture: skill primitives and parameter bounds are derived from the robot's real-time control stack and define the contract space for the LLM planner. Its output is checked against a JSON schema and a control-barrier-function safety filter. — [engrxiv preprint](https://engrxiv.org/preprint/download/6784/11096/9423)
- RoboCritics: motion-level critics on LLM-generated robot programs reduced safety violations in a user study. The authors note that verification is complicated by LLMs' reliance on predefined API calls. — [arXiv 2604.05427](https://arxiv.org/html/2604.05427v1)
- Knowledge-graph/few-shot safety layer that checks LLM-generated drone code before execution. — [arXiv 2412.11387](https://arxiv.org/abs/2412.11387)
- SafePlan: formal logic plus chain-of-thought to screen LLM robot task plans. — [arXiv 2503.06892](https://arxiv.org/html/2503.06892v1)
- llama.cpp GBNF grammars can be generated from JSON Schema, but only a subset of JSON Schema is supported. Unsupported keywords are ignored rather than rejected, so parsed output must still be validated in code. — [llama.cpp GBNF guide](https://raw.github.com/ggerganov/llama.cpp/master/./grammars/README.md); [Liquid AI docs](https://docs.liquid.ai/deployment/on-device/llama-cpp/structured-output)
- Ollama structured outputs constrain token sampling to a provided JSON schema. — [rollama vignette (third-party)](https://ftp.fau.de/cran/web/packages/rollama/vignettes/structured_outputs.html)
- XGrammar: up to 3x faster on JSON Schema and over 100x on CFG vs prior constrained-decoding baselines (2024). — [arXiv 2411.15100](https://arxiv.org/pdf/2411.15100)
- Security caveat: grammar/structured-output features open a "control-plane" attack surface (constrained-decoding attacks). — [arXiv 2503.24191](https://arxiv.org/pdf/2503.24191)
- MCP 2026-07-28 allows full JSON Schema 2020-12 for tool `inputSchema`/`outputSchema`, so bounds (min/max, enums) can be declared in the tool contract. — [MCP changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)

### Inferences
- The capstone's ~7 high-level tools with server-side guards match the "skill library plus deterministic validation" pattern the literature favours for safety. Claude Code's free code generation matches the "synthesis, test, repair" pattern, which is powerful but executes arbitrary code.
- The benefit of the MCP design does not depend on the model being local. The same constrained server could be driven by Claude (Claude Code and Claude Desktop are MCP hosts). For the evaluation, separate two axes: (a) constrained tools vs free code, and (b) local vs cloud model.
- Schema enforcement reduces malformed calls from small models. Wrong-tool selection, wrong values and skipped calls remain, and only evals plus server guards address them.

### Gaps
- I found no controlled study comparing skill-API vs free-code LLM robot control on success rate and safety with a matched verifier. SayCan / Code-as-Policies lineage papers were not fetched.
- Ollama's and vLLM's tool-call implementations on top of grammars were not confirmed from primary docs.

## 5. Cost, offline operation and privacy

### Takeaway
Cloud API costs for a short tool-calling robot command are cents per task. A Claude Code session that writes and debugs scripts costs more because of large contexts, but it is still small next to SME engineering labour. Local hardware (about a 16–64 GB Mac or a Jetson-class box) is a one-time cost that only pays off at high volume or where offline/OT-isolation rules apply. The strongest local arguments are offline operation, data staying on site, and no internet egress from the OT network, not per-token cost.

### Cited Findings
- Anthropic's pricing page states introductory Sonnet 5 pricing of $2/$10 per million input/output tokens, and later says the scheduled rise to $3/$15 on 2026-09-01 will not happen. — [Claude pricing docs](https://platform.claude.com/docs/en/about-claude/pricing)
- Third-party tables (late 2026): Haiku 4.5 at $1/$5, Sonnet 5 at $2/$10, Opus 5 at $5/$25, and the top tier (Fable 5 / 5.1) at $10/$50 per MTok. Batch processing is about half price. Model naming differs across sources. — [CloudZero](https://www.cloudzero.com/blog/claude); [Finout](https://finout.io/blog/anthropic-api-pricing)
- One unverified source claims Haiku 5.5 costs $0.10/$0.50. It conflicts with other sources, so do not rely on it. — [Activepieces](https://www.activepieces.com/blog/anthropic-api-pricing-2026-cost-per-million-tokens.md)

### Inferences
- Illustrative calculation (my own, not sourced): a robot command with about 10k input tokens (system prompt, 7 tool schemas, history) and 1k output tokens over 2–3 turns uses roughly 30k input and 3k output tokens. At Sonnet-class $2–3/$10–15 that is about $0.09–0.14 per command; at Haiku $1/$5 about $0.05. At 1,000 commands/month that is about $50–140/month. A coding-agent session with 200k–1M tokens costs roughly $1–10 per session.
- A local machine at about $2–5k amortised over 3 years costs about $55–140/month before power and maintenance. The break-even is in the same range as moderate cloud usage, so cost alone is a weak argument for local unless volumes are high or hardware already exists.
- Privacy: robot programs, CAD/station layouts and process parameters stay on site with a local model. With cloud, data leaves the site under the provider's retention terms (not researched here).

### Gaps
- I did not retrieve Anthropic/OpenAI data-retention or zero-data-retention terms.
- I found no sourced TCO study of local LLM appliances for SMEs. Electricity and maintenance costs are not quantified.

## 6. Where each approach wins

### Takeaway
The cloud coding agent wins on capability: open-ended tasks, writing new behaviours, and self-debugging (frontier models lead every tool-use benchmark by about 15–30 points). The local constrained agent wins on operational properties: offline/air-gapped operation, data sovereignty, no arbitrary code execution on the OT network, bounded and auditable actions, and predictable per-task cost. Its main risk is lower and checkpoint-dependent tool-calling reliability, including silent failures. Most safety benefit comes from the constrained MCP tool layer, which a cloud model can also use. That points to a hybrid as the most defensible design.

### Cited Findings
- Frontier vs open small-model gap on multi-turn BFCL: Claude Opus 4.5 at 68.38% vs Qwen3-8B at 41.75%, Mistral-Small-2506 at 11.5% and Gemma-3-27b at 10.75%. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)
- Even frontier models succeed on fewer than half of realistic MCP tasks (best about 44% on MCP-Universe), so validation layers are needed either way. — [MCP-Universe](https://mcp-universe.github.io/)
- Small local models can fail silently: a confident answer with no tool call behind it. — [AAIF blog](https://aaif.io/blog/can-mcp-help-a-small-local-model-shine-hands-on-with-goose)
- Local works best when "the model orchestrates and the server does the heavy computation"; cloud is preferable where the model itself is the bottleneck. — [AAIF blog](https://aaif.io/blog/can-mcp-help-a-small-local-model-shine-hands-on-with-goose)
- One-shot code generation for robots is unreliable without test-and-repair loops. — [arXiv 2603.00455](https://arxiv.org/pdf/2603.00455)
- Tool-specialised small models (xLAM-2-8B, 70% multi-turn BFCL) can match or beat general frontier models on narrow function calling. — [benchmarklist.com](https://benchmarklist.com/benchmarks/bfcl/)

### Inferences
- **Cloud coding agent (Claude Code) is better for:** developing and extending the tool library, open-ended or novel tasks, debugging RoboDK API errors, and one-off engineering work by a skilled user. It is weaker for operator-facing production use: arbitrary Python execution on a machine connected to robots, non-deterministic code paths, internet dependency, and data egress.
- **Local constrained agent is better for:** shop-floor operators issuing routine commands (pick/place, stack, home, speed) on an isolated OT network; auditability, since every action is a logged, schema-validated tool call; guaranteed motion limits enforced in deterministic code; and offline operation. It is weaker on novel requests, on chained multi-step plans, and on reliability, which must be shown with repeated-trial evals.
- **Fair framing for the capstone critique:** the claim "Claude Code can already do it" conflates two things. Claude Code shows the *capability* in a dev setting. The capstone's value lies in the *operational envelope*: constrained tools, guards, offline use and operator UX. The capstone should make that case with evidence: a pass^k-style eval of its 7 tools across 2–3 local models plus Claude as a baseline through the same MCP server, latency per successful task, and a guard-violation test suite. Without such evals, the "benefit" stays unproven.
- A hybrid is a natural recommendation: Claude Code at design time (builds and tests the tools), and a local model plus MCP at run time (operators), with an optional cloud fallback for unsupported requests.

### Gaps
- I found no published case study of a local-LLM + MCP agent controlling an industrial robot in production.
- I found no empirical comparison of Claude Code vs a local MCP agent on the same robot task set. That evaluation would be the capstone's own contribution.
