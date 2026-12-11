# Regulation, safety and data sovereignty for LLM agents that control industrial robots (EU/Germany, as of Dec 2026)

Scope note: 16 search/fetch calls. Legal-status claims about the Digital Omnibus come from law-firm and commentary pages that summarise the Official Journal text. I did not read the OJ text itself. Items marked "[legal text, not re-fetched]" rely on my knowledge of the published regulation and should be checked on EUR-Lex before anyone quotes them. Binding status is labelled: **[LAW]** binding regulation or directive; **[HSTD]** harmonised or recognised standard (voluntary, but gives presumption of conformity or is the state of the art); **[REC]** guidance or recommendation.

## Q1. EU AI Act: is an LLM agent that commands robot motions high-risk? Timelines and obligations

### Takeaway
After the Digital Omnibus on AI (Reg. (EU) 2026/1744, in force 27 Jul 2026), AI in machinery no longer gets the AI Act's own high-risk regime. It is regulated through the Machinery Regulation, with AI-specific requirements to be added by delegated acts that must apply by 2 Aug 2028. An LLM agent counts as "high-risk" only if it performs a **safety function** whose failure would endanger health and safety. The project's design, with deterministic guards outside the LLM, is the main argument that it does not. The flip side is that the guards then carry the whole safety case. Manufacturing robot control is not an Annex III use case.

### Cited Findings
- **[LAW] Omnibus adopted:** Digital Omnibus on AI = Regulation (EU) 2026/1744. Signed 8 Jul 2026, published in the OJ 24 Jul 2026, in force 27 Jul 2026. — [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/); [Law & Technology](https://lawandtechnology.eu/en/digital-omnibus-on-ai-official-journal-regulation-2026-1744/); [Cuatrecasas](https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published)
- **Political history:** the trilogue collapsed on 28 Apr 2026. Provisional agreement came on 6/7 May 2026 and the Council confirmed it on 13 May 2026. — [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/); [EU Transition Pathways (europa.eu)](https://transition-pathways.europa.eu/adv-man/legislation/ai-act-digital-omnibus-high-risk-deadlines-postponed-machinery-carved-out)
- **New high-risk dates (fixed):**
  - Annex III standalone high-risk systems: **2 Dec 2027** (originally 2 Aug 2026).
  - Annex I product-embedded systems (Art. 6(1)): **2 Aug 2028** (originally 2 Aug 2027).
  - The Commission's proposed mechanism linking these dates to availability of standards was dropped.
  - Notified bodies under Annex I legislation must apply for AI Act designation by 28 Jan 2028.
  - Source: [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/); [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)
- **Machinery carve-out:**
  - The Omnibus deletes the old Machinery Directive 2006/42/EC from Annex I Section A and adds Machinery Regulation (EU) 2023/1230 as point 21 of **Section B**. Section B products are not directly subject to the AI Act's high-risk requirements.
  - The Commission must adopt delegated acts that insert the requirements for high-risk AI systems into **Annex III of the Machinery Regulation** (essential health and safety requirements). These cover AI Act Ch. III Sec. 2 plus Arts. 17, 19, 72 and 73 (QMS, logs, post-market monitoring, serious-incident reporting). The delegated acts must apply by **2 Aug 2028**.
  - Source: [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/); [EU Transition Pathways](https://transition-pathways.europa.eu/adv-man/legislation/ai-act-digital-omnibus-high-risk-deadlines-postponed-machinery-carved-out) ("AI embedded in machinery will no longer sit under the AI Act's separate high-risk regime")
- **Interim bridge:** new Art. 20(10) of the Machinery Regulation. Compliance with harmonised standards or common specifications under AI Act Arts. 40/41 gives presumption of conformity with the Machinery Regulation's Annex III requirements. — [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/)
- **Narrower "safety component" definition (new Art. 6(1a)–(1c), Recital 7):**
  - AI used *solely* for non-safety purposes is excluded: user assistance, performance optimisation, convenience, quality control.
  - Systems "whose failure or malfunctioning would endanger health and safety" remain in scope.
  - Integration into a regulated product "does not in itself mean that it fulfils a safety function."
  - Source: [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/)
- **Sources disagree on wording:** one says embedded AI in machinery is "largely exempted" from AI Act obligations ([Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)). Others describe machinery simply as Annex I with the 2028 date ([Legalithm](https://www.legalithm.com/en/blog/eu-ai-act-deadlines-after-digital-omnibus-2026)). The NicFab reading of the OJ text (move to Section B plus delegated acts) reconciles the two: requirements still arrive by 2028, but through the Machinery Regulation.
- **[LAW] Obligations that already apply:**
  - AI literacy (Art. 4) was rewritten and applies from 27 Jul 2026. Providers and deployers must "take measures to support the development" of AI literacy. They no longer have to "ensure" it, and there is no guaranteed level.
  - Art. 50 transparency applies from 2 Aug 2026.
  - Source: [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/)
- **SME and small mid-cap (SMC) relief:** simplified technical documentation template (Art. 11(1)), proportionate QMS (Art. 17(2)), priority sandbox access (Art. 57(3a)), fine caps for SMCs (Art. 99(6a)). — [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/)
- **[LAW] Annex III does not list manufacturing robot control** [legal text, not re-fetched]. The closest category, Annex III point 2 "critical infrastructure", covers safety components in critical digital infrastructure, road traffic and water/gas/heating/electricity supply. The employment category (point 4) covers recruitment, task allocation and monitoring of workers, and could matter only if the agent allocated tasks to, or monitored, workers. — [EUR-Lex AI Act 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- **[LAW] Provider vs deployer** [legal text, not re-fetched]:
  - Providers of high-risk systems carry most duties: risk management, data governance, technical documentation, logging, human-oversight design, accuracy/robustness/cybersecurity, QMS, conformity assessment, post-market monitoring.
  - Deployers must use systems according to the instructions, assign competent human oversight, keep logs and monitor operation.
  - Anyone who substantially modifies a system or changes its intended purpose becomes a provider (Art. 25). This matters for an integrator who wraps an open-weight LLM into a robot agent.
  - Source: [EUR-Lex AI Act 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)

### Inferences
- If the LLM only selects and parameterises pre-validated skills, and every safety-relevant limit is enforced by deterministic code and certified robot safety functions, a credible argument can be made that the LLM is not a "safety component" (it falls under the Art. 6(1a)-style exclusions for user assistance). The project's guard layer, in contrast, *is* safety-relevant software, so the safety case rests entirely on the guards and the robot's own safety controller.
- If the LLM itself were the only thing preventing hazardous motions, it would plausibly be a safety function. From 2027/2028 that triggers the Machinery Regulation Annex I Part A third-party route (see Q2) and the AI-specific requirements delegated in by 2028.
- For an SME **deployer** using a vendor's product, AI Act duties are light: literacy, using the system as instructed, logs. An SME or integrator that **builds** the agent itself becomes the manufacturer/provider of the machinery modification.
- Claim check: the AI Act does not by itself mandate local or on-premise AI.

### Gaps
- I did not verify the Omnibus text on EUR-Lex directly. Article numbering (6(1a)–(1c), Machinery Regulation Art. 20(10)) comes from one detailed commentary.
- I found no Commission guideline (Art. 6 high-risk classification guidelines) that addresses LLM agents commanding robots specifically.
- The content of the 2028 Machinery Regulation delegated acts is not yet known.

## Q2. EU Machinery Regulation (EU) 2023/1230: AI and self-evolving behaviour, safety components, conformity assessment

### Takeaway
The Machinery Regulation is binding from **20 January 2027**. It is the decisive law for this project. It puts machinery or safety components with ML-based, "fully or partially self-evolving" safety functions into Annex I Part A, which requires a **mandatory notified body**. It also adds essential requirements on control-system safety, protection against corruption (cyber), and limits on the task and movement space of self-evolving machinery.

### Cited Findings
- **[LAW] Application date:** 20 Jan 2027 according to [UL](https://www.ul.com/resources/navigating-new-eu-machinery-regulation-eu-20231230). The EP Legislative Observatory summary says 14 Jan 2027 ([OEIL](https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1749182)). UL's date matches Art. 54 of the text [legal text, not re-fetched], so prefer 20 Jan 2027. — [EUR-Lex 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/en)
- **[LAW] Annex I Part A (high-risk machinery, third-party assessment) includes:**
  - safety components with fully or partially self-evolving behaviour using ML approaches that ensure safety functions;
  - machinery with embedded systems of that kind that are not placed on the market independently.
  - For Part A, internal production control (self-assessment) is **not** allowed and a notified body must be involved.
  - Source: [UL](https://www.ul.com/resources/navigating-new-eu-machinery-regulation-eu-20231230); [Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/resources/product-risk-radar-articles/machinery-regulation); [Taylor Wessing](https://taylorwessing.com/-/media/taylor-wessing/files/germany/2025/tw24_eu_machinery_regulation.pdf)
- **"Self-evolving" is undefined.** Intertek (a practitioner reading, not official guidance) argues that even static, pre-trained ML in safety systems could fall under it. — [Intertek](https://www.intertek.com/blog/2025/09-25-eu-machinery-self-evolving-behaviour/)
- **[LAW] Relevant Annex III essential requirements** [legal text, not re-fetched; check wording on EUR-Lex]:
  - §1.1.9 protection against corruption. Connections or remote devices must not lead to hazardous situations. Safety-relevant software and data must be identified and protected, and interventions logged.
  - §1.2.1 safety and reliability of control systems:
    - control systems must withstand intended operating stresses and external influences, including malicious attempts by third parties;
    - for machinery with self-evolving behaviour: it must not perform actions beyond its defined task and movement space; data on safety-related decisions must be logged and kept (one year after upload); it must be possible to correct the machinery at any time to maintain its inherent safety.
  - §1.3.7 (and related): risks from contact with moving parts, including for machinery that collaborates with persons.
  - Source: [EUR-Lex 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/en)
- **[LAW] Interaction with the AI Act:** after the Omnibus, AI requirements for machinery flow into Machinery Regulation Annex III via delegated acts applying by 2 Aug 2028 (see Q1). Commentary notes that AI-enabled machinery is assessed under the Machinery Regulation, which avoids overlap. — [NicFab](https://www.nicfab.eu/en/posts/digital-omnibus-ai-official-journal/); [Intertek](https://www.intertek.com/blog/2025/09-25-eu-machinery-self-evolving-behaviour/)
- **[LAW] Substantial modification** [legal text, not re-fetched]: a person who substantially modifies machinery in a way that creates a new hazard or increases risk is treated as the manufacturer and must redo conformity assessment (Art. 18). Bolting a new AI command layer onto an existing robot cell may qualify. — [EUR-Lex 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/en)

### Inferences
- **Architecture choice decides the regulatory path.** If the LLM is not used for safety functions, it does not trigger Annex I Part A. If deterministic guards plus the robot's certified safety controller provide every safety function, the cell stays on the normal route: risk assessment, harmonised standards, CE marking.
- The project's guards (reach checks, workspace limits, speed caps, single-controller lock) map well onto §1.2.1 ("not beyond defined task and movement space") and §1.1.9 (corruption protection). They are in non-safety-rated Python, though, so they are a **second layer, not a substitute** for safety-rated limits in the robot controller.
- An SME that integrates such an agent into an existing cell will likely need to reassess the cell, which may count as a substantial modification. That is a real cost not covered in the project.
- Machinery Regulation Annex III §1.1.9 requires protection of safety-relevant software against corruption and logging of interventions. That is a cybersecurity requirement, not a requirement to run AI locally.

### Gaps
- No Commission guidance on "self-evolving behaviour" was found. Notified-body practice for LLM-based control is unknown.
- Harmonised standards under 2023/1230 that address AI are not yet listed (as far as I found).

## Q3. Robot and functional safety standards: implications for software that sends motion commands

### Takeaway
The state of the art (ISO 10218-1/-2:2025, ISO 13849-1, IEC 62061, IEC 61508) expects safety functions to run on safety-rated hardware and software with a defined PL or SIL. Non-deterministic AI is not an accepted way to implement a safety function today; guidance such as ISO/IEC TR 5469 points to external supervision functions that keep the system within safe limits. An LLM agent therefore has to sit **above** a safety-rated layer: safety-rated soft axis/space limiting, speed and separation monitoring or power-and-force limiting, monitored standstill, and an e-stop on a safety PLC or the robot safety controller.

### Cited Findings
- **[HSTD] ISO 10218-1:2025 and ISO 10218-2:2025:**
  - Third edition, published February 2025, replacing the 2011 edition. First major revision since 2011.
  - Functional safety requirements are made explicit rather than implied.
  - New robot classes (Class I / Class II) with class-specific functional safety requirements and test methods.
  - Collaborative-application requirements are folded in from ISO/TS 15066.
  - **Cybersecurity requirements added** to the extent they affect safety.
  - Source: [ANSI blog](https://blog.ansi.org/iso-10218-1-2025-robots-and-robotic-devices-safety/); [The Robot Report](https://www.therobotreport.com/iso-10218-industrial-robot-safety-standard-receives-major-overhaul/); [Control Design](https://www.controldesign.com/industry-news/news/55268769/iso-10218-update-makes-functional-safety-requirements-more-explicit); [Automation World](https://www.automationworld.com/factory/safety/news/55271049/a3-updates-industrial-robot-safety-standards)
- **US [HSTD]:**
  - ANSI/A3 R15.06-2025 is the national adoption of ISO 10218-1/-2:2025 in full, replacing R15.06-2012. Parts 1+2 were published 29 Oct 2025. A Part 3 (R15.06-3-2025) exists; its date is unclear.
  - The revision brings cybersecurity into safety planning, and "monitored standstill" replaces "safety-rated monitored stop".
  - Source: [ANSI webstore](https://webstore.ansi.org/standards/ria/ansia3r15062025); [ANSI blog](https://blog.ansi.org/ansi/ansi-a3-r15-06-2025-robot-safety/); [A3/Automate](https://www.automate.org/robotics/industry-insights/ansi-a3-publish-revised-r15-06-industrial-robot-safety-standard/anc)
- **[REC] ISO/IEC TR 5469:2024 (Functional safety and AI systems):**
  - A technical report, not a normative standard.
  - Covers three cases: AI inside safety functions; non-AI safety functions protecting AI-controlled equipment; AI used to design safety functions.
  - Discusses supervision functions that keep a system within safe limits, redundancy and diversity, and resilience to adversarial inputs.
  - Source: [ISO](https://www.iso.org/standard/81283.html); [iTeh sample](https://cdn.standards.iteh.ai/samples/81283/a480bab0b69c4335986c2b0de971308d/ISO-IEC-TR-5469-2024.pdf)
- **[HSTD] ISO 13849-1 / IEC 62061 / IEC 61508** [general knowledge, not re-fetched]: safety functions are specified, designed and validated to a Performance Level or SIL. This requires systematic-capability evidence (deterministic, verifiable software development) that general LLMs cannot provide. — [ISO 13849-1 catalogue](https://www.iso.org/standard/73481.html)

### Inferences
- What "safe by design" requires in standards terms:
  1. All hazard-limiting functions (speed caps, workspace limits, stop) implemented in the robot's **safety-rated** controller (e.g. ABB SafeMove, FANUC DCS, KUKA SafeOperation) or a safety PLC, at the PL/SIL required by the cell's risk assessment.
  2. The LLM agent and MCP guards treated as non-safety "operational" control, so a guard failure cannot create a hazard.
  3. A collaborative-operation mode per ISO 10218-2:2025 (ex-TS 15066) if people share the space.
  4. A cell-level risk assessment (ISO 12100) and validation.
- The project's guards run in Python inside RoboDK simulation. They are useful defence in depth and good engineering practice, but in standards terms they are **not safety functions**. "Safe by design" is overstated unless it is restated as "designed to be compatible with a safety-rated layer."
- RoboDK reach checks are a simulation-model artefact. On real hardware they depend on calibration and tool/frame accuracy. ISO 10218 needs validation on the real cell.

### Gaps
- I did not find an IFA/DGUV or BAuA statement that explicitly prohibits ML or LLMs in safety functions. The claim that "safety functions must be independent of AI" is the consensus engineering reading (TR 5469 supervision approach), not a quoted rule.
- The ISO/IEC TS 22440 (AI functional safety) status is unverified.
- No OSHA-specific source was retrieved. OSHA has no robot-specific standard and relies on the General Duty Clause and machine-guarding rules (general knowledge, unverified here).

## Q4. OT security, NIS2, cloud attitudes, data residency, GDPR

### Takeaway
NIS2 (in force in Germany since 6 Dec 2025) covers medium and large machinery and equipment manufacturers as "important entities". It requires risk management and supply-chain security, but it **does not ban cloud**. German companies strongly prefer European or German cloud and worry about US dependence. Cloud AI use is growing (26% in 2025, 51% expect it to become relevant). "Data must stay on site" is a widespread preference and a risk-driven choice, not a legal requirement.

### Cited Findings
- **[LAW] NIS2 in Germany:**
  - The NIS2UmsuCG was published in the Federal Law Gazette on 5 Dec 2025 and entered into force on 6 Dec 2025.
  - Manufacturing of electrical equipment, machinery and equipment, and motor vehicles is in scope. "Important entities" are typically medium-sized firms in these sectors.
  - BSI registration is due within 3 months.
  - Fines for important entities: up to €7m or 1.4% of turnover, per final-law summaries. A draft-era source says €10m.
  - About 29,850 entities are affected.
  - Source: [Taylor Wessing](https://www.taylorwessing.com/en/insights-and-events/insights/2025/11/germanys-implementation-of-nis2); [usd AG](https://www.usd.de/en/nis2umsucg-officially-in-force/); [Morrison Foerster](https://www.mofo.com/resources/insights/251208-flipping-the-nis2-switch-what-germanys-implementation); [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/germany-implements-nis2-what-you-need-to-know-now-102lwz4)
- **[LAW] Cyber Resilience Act (EU) 2024/2847** [legal text, not re-fetched]: applies to products with digital elements, which could include commercial agent/MCP software sold to SMEs. Vulnerability reporting applies from 11 Sep 2026; the main obligations apply from 11 Dec 2027. — [EUR-Lex 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)
- **[HSTD] IEC 62443** is the industrial-automation security series (zones and conduits, security levels). ISO 10218:2025 now pulls cybersecurity into robot safety ([ANSI blog](https://blog.ansi.org/ansi/ansi-a3-r15-06-2025-robot-safety/)). I did not fetch an IEC 62443-specific source.
- **Bitkom Cloud Report 2025 (604 firms, 20+ employees):**
  - 78% say Germany is too dependent on US cloud providers.
  - 82% want large German cloud providers.
  - 60% must use cloud because the software they need is only offered as cloud.
  - Only 4% could explain "sovereign cloud".
  - **26% use AI services from the cloud; 51% expect cloud AI to become interesting within five years.**
  - Source: [Bitkom press release](https://www.bitkom.org/Presse/Presseinformation/Wirtschaft-ruft-nach-deutscher-Cloud); [it-finanzmagazin](https://www.it-finanzmagazin.de/bitkom-cloud-report-2025-228553/); [Computerwoche](https://www.computerwoche.de/article/4005857/bitkom-studie-cloud-boom-trifft-sicherheitsbedenken.html)
- **Bitkom AI survey (year unclear):** 77% of those who see data protection as a brake mostly have in mind cloud AI tools where data leaves the company. Verify against the primary source before citing. — [Bitkom, via search summary](https://www.bitkom.org/Presse/Presseinformation/Wirtschaft-ruft-nach-deutscher-Cloud)
- **Bitkom Cloud Report 2026:** 75% say digital-sovereignty initiatives have had too few concrete effects; 51% criticise the lack of uniform European cloud certifications. — [Bitkom Cloud Report 2026 PDF](https://www.bitkom.org/sites/main/files/2026-06/17062026-bitkom-studienbericht-cloud-report-2026.pdf); [Bitkom: 4 in 10 would accept trade-offs for German cloud](https://www.bitkom.org/Presse/Presseinformation/Deutsche-Cloud-4-von-10-Unternehmen-wuerden-Abstriche-in-Kauf-nehmen)
- **Manufacturer security concerns (mostly US data):**
  - RSM 2026: security and privacy are the top AI challenge (37%).
  - Thales 2026 manufacturing edition: only 42% of sensitive cloud data is encrypted.
  - Netskope: IP accounts for 32% of AI/cloud data-policy violations.
  - Lucidworks 2024: accuracy is the top GenAI concern (44%).
  - Source: [RSM](https://rsmus.com/insights/industries/manufacturing/manufacturers-using-ai-2026.html); [The Manufacturer (Thales)](https://www.themanufacturer.com/articles/manufacturers-face-new-data-security-risks-as-ai-adoption-accelerates/); [SDCExec (Netskope)](https://www.sdcexec.com/safety-security/risk-compliance/news/22954160/netskope-threat-labs-authorized-ai-usage-in-manufacturing-sector-on-the-rise-study); [Lucidworks](https://lucidworks.com/post/manufacturers-are-concerned-about-gen-ai-response-accuracy)
- **[LAW] GDPR** [general knowledge]: robot trajectories and production data are generally not personal data. Operator prompts, voice, user IDs and logs that link actions to workers are. In Germany, works-council co-determination (BetrVG §87(1) no. 6) applies to systems able to monitor employee performance. — [EUR-Lex GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

### Inferences
- No binding EU or German rule requires production data or robot control to stay on site. The drivers are IP and trade-secret protection, US-provider dependence (CLOUD Act concerns), OT availability (no WAN dependence for real-time control), and NIS2 or customer supply-chain security demands.
- The strongest *technical* argument for local inference is availability and latency for shop-floor control, plus a smaller OT attack surface (no inbound or outbound internet path to the cell, consistent with IEC 62443 zoning). That is stronger than the data-residency argument.
- NIS2 obligations apply to the company as a whole, whether its AI runs locally or in the cloud. A local LLM does not exempt it; it changes which supply-chain risks must be managed (model provenance, open-weight model integrity, patching of the local server).

### Gaps
- I found no VDMA, Deloitte or McKinsey survey that quantifies on-prem versus cloud preference for *shop-floor* AI specifically. No German SME-specific (Mittelstand) figures on LLMs at the OT level.
- IEC 62443 and LLM-specific guidance (e.g. BSI publications on LLMs in OT) were not retrieved.

## Q5. Counter-evidence: is cloud AI being accepted in manufacturing?

### Takeaway
Yes, for engineering and assistance use cases. Siemens Industrial Copilot runs on Azure OpenAI, including at thyssenkrupp in a private Azure tenant. But even Siemens offers an edge/on-prem variant for *operations* explicitly "so that data doesn't leave the shopfloor." The market is hybrid: cloud for engineering and code generation, edge for runtime and shop-floor operations. "Cloud is off the table for SMEs" is too absolute.

### Cited Findings
- **Siemens Industrial Copilot:**
  - Natural-language processing runs on Azure OpenAI Service. Customers can use a private instance that does not use customer data for retraining.
  - thyssenkrupp keeps all data in its private Azure cloud, not shared with Siemens.
  - Source: [Siemens press release Nov 2024](https://press.siemens.com/global/en/pressrelease/siemens-industrial-copilot-expanded-adopted-thyssenkrupp); [Microsoft](https://news.microsoft.com/source/2024/10/24/siemens-and-microsoft-scale-industrial-ai/); [Microsoft EMEA feature](https://news.microsoft.com/source/emea/features/how-ai-is-helping-siemens-and-thyssenkrupp-bridge-skilling-gaps-in-manufacturing/)
- **Siemens Industrial Copilot for Operations:**
  - Planned as an on-prem hardware/software bundle on a Simatic IPC "to make sure that data doesn't leave the shopfloor."
  - An all-edge version runs on soldering machines at Siemens' Erlangen electronics factory.
  - General availability in 2026 was not confirmed.
  - Source: [Siemens press PDF](https://assets.new.siemens.com/siemens/assets/api/uuid:dfb94c91-d98e-4ab1-8015-b15a7216c1d7/HQDIPR202411117042EN.pdf); [Manufacturing.net](https://www.manufacturing.net/operations/news/22926249/siemens-expands-generative-aipowered-industrial-copilot)
- **Cloud AI demand is rising:** 26% of German firms use cloud AI and 51% expect relevance within five years ([Bitkom](https://www.bitkom.org/Presse/Presseinformation/Wirtschaft-ruft-nach-deutscher-Cloud)). 60% are already forced into cloud by software availability ([it-finanzmagazin](https://www.it-finanzmagazin.de/bitkom-cloud-report-2025-228553/)).

### Inferences
- A fair framing: "local-first is a strong preference and a sensible default for runtime robot command in SMEs; it is not a legal requirement." EU-hosted or sovereign clouds and private tenants are viable for non-real-time tasks such as skill authoring, programme generation and documentation.
- Competitive positioning: the project overlaps with Siemens' edge Copilot for Operations. Its differentiation is likely vendor-neutrality and SME cost, not "local" as such.
- Trade-off the project should acknowledge: local open-weight models are typically less capable and less robust to adversarial prompts than frontier cloud models. That cuts against the safety claim unless the guards are fully deterministic.

### Gaps
- No data on what share of German SMEs reject cloud AI outright for production. No current 2026 availability data for Siemens' edge Copilot.

## Q6. Prompt injection and agent security for physically acting agents

### Takeaway
Jailbreaks of LLM-controlled robots are demonstrated, with up to 100% success in research. OWASP's LLM Top 10 (2025) and Agentic Top 10 (2026) both identify prompt injection, excessive agency or tool misuse, and MCP/tool supply-chain risk as top risks. The recommended mitigations map to the project's design: least agency, schema- and policy-checked tool calls, hard physical constraints outside the model, and authenticated, pinned MCP servers. These must be enforced deterministically, never by the LLM.

### Cited Findings
- **RoboPAIR (UPenn, 2024):**
  - The first algorithm to jailbreak LLM-controlled robots, with **100% attack success** in white-box, gray-box (Clearpath Jackal with GPT-4o planner) and black-box (Unitree Go2) settings.
  - Induced actions included blocking emergency exits and colliding with people.
  - The authors say text-chatbot defences may not generalise and call for robot-specific filters and hard physical constraints.
  - Source: [arXiv 2410.13691](https://arxiv.org/abs/2410.13691v2); [CMU ML blog](https://blog.ml.cmu.edu/2024/10/29/jailbreaking-llm-controlled-robots/); [IEEE Spectrum](https://spectrum.ieee.org/jailbreak-llm)
- **VLA safety survey (2026):** text-modality jailbreaks can reach the full action space of common vision-language-action models, and attacks persist over long horizons. — [arXiv 2604.23775](https://arxiv.org/pdf/2604.23775)
- **[REC] OWASP Top 10 for LLM Applications 2025:** includes Prompt Injection, Supply Chain and Excessive Agency. — [OWASP GenAI](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- **[REC] OWASP Top 10 for Agentic Applications (Dec 2025, "2026"):**
  - ASI02 Tool Misuse. Mitigations: validate tool arguments against schemas; apply policy controls to every tool call; monitor tool-chain sequences.
  - ASI03 Identity and Privilege Abuse.
  - ASI04 Agentic Supply Chain. Example: CVE-2025-6514 in mcp-remote (command execution). Mitigations: pin and verify tool versions; validate tool descriptors; treat MCP servers as untrusted until authenticated.
  - Guiding principle: **"least agency."**
  - Source: [OWASP GenAI](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/); [WorkOS summary](https://workos.com/blog/the-owasp-top-10-for-agentic-applications-what-developers-building-with-ai-agents-need-to-know); [Palo Alto Networks](https://www.paloaltonetworks.com/blog/?p=349925)
- **[REC] NIST agentic AI threat work (2026 presentation)** exists. Not reviewed in detail. — [NIST CSRC](https://csrc.nist.gov/csrc/media/presentations/2026/agentic-ai-emerging-threats%2C-mitigations%2C-and-cha/1.3-agentic_ai-sotiropoulos.pdf)
- **[LAW] Cybersecurity is also a binding safety requirement:** Machinery Regulation Annex III §1.1.9 and §1.2.1 (malicious third-party attempts); ISO 10218:2025 cybersecurity clauses. See Q2 and Q3.

### Inferences
- **What the project already gets right:** a fixed set of tested skills instead of free code generation (least agency), parameter guards (reach, workspace, speed), and a single-controller lock (one source of truth).
- **What it still needs for deployment:**
  1. Guards enforced *server-side* and duplicated in the robot safety controller.
  2. MCP server authentication and local-only binding; pinned dependencies and model hashes.
  3. No untrusted content (documents, emails, web, OCR labels) flowing into the agent context without isolation, because indirect prompt injection is the main path.
  4. Human confirmation for each motion or plan in early phases, plus enabling-device and hold-to-run in manual modes.
  5. Tamper-evident logs of prompts, tool calls and robot commands (this also serves Machinery Regulation logging for self-evolving systems and NIS2 incident handling).
  6. Red-team tests using RoboPAIR-style attacks.
- "Local/offline" reduces exfiltration and remote-attack exposure but does **not** remove prompt injection. Operators, insiders, or poisoned files and labels can still inject.

### Gaps
- No standardised test method or benchmark for "LLM agent safety" in industrial robotics was found. No published incident of a prompt-injected industrial (non-research) robot was found.
- The MCP specification's own security-best-practices document was not fetched.
