# SME Robot Economics and Pain Points (programming, re-programming, changeover)

Scope note: about 25 tool calls (searches and fetches). Two primary PDFs were decoded in full: NIST GCR 24-054 (June 2024) and the Bitkom Industrie 4.0 2026 study report. Several figures came only from search-result summaries and could not be opened. These are marked "(snippet-level)" and should be checked before anyone quotes them. Vendor sources are marked [VENDOR].

## Q1. Robot adoption in SMEs vs large firms, and the most-cited adoption barriers

### Takeaway
Robot use depends strongly on firm size. In the US, about 2% of all firms use robots, yet these firms employ about 16% of workers. In the EU, roughly 1 in 5 large firms use industrial robots, against a few percent of small firms. The most-cited barriers are capital cost and ROI, lack of in-house expertise and experience, and integration cost and complexity. Programming difficulty appears inside the "expertise" and "integration" items rather than as a separate top barrier in most surveys.

### Cited Findings
- **Global/national density (IFR World Robotics 2025, 2024 data):** Germany has 449 robots per 10,000 manufacturing employees (rank 3). The US has 307 (rank 8). Shares of the world operational stock: China 43.5%, Japan 9.7%, US 8.4%, Korea 8.4%, Germany 6.0%. US installations were 34,200 units in 2024 (-9%). — [IFR press release WR 2025](https://ifr.org/ifr-press-releases/news/global-robot-demand-in-factories-doubles-over-10-years); [IFR Americas press release 2025-09-25](https://ifr.org/downloads/press_docs/2025-09-25-IFR_press_release_Americas_in_English.pdf)
- A secondary A3 write-up of newer IFR data gives different densities (US 323, Germany 469, Japan 452, China 193). These could not be checked against the IFR primary source, so treat them as provisional or conflicting. — [Automate/A3](https://www.automate.org/robotics/industry-insights/the-global-robot-density-race-the-u-s-is-gaining-ground-but-the-leaders-remain-far-ahead/boa)
- **US firm-level data (Census Annual Business Survey, about 300,000 firms, reference period 2016–2018, published 2022):** About 2% of US firms use robotics, compared with 3.2% for AI, 34% for cloud and 40.2% for specialised software. Adopting firms account for 15.7% of employment. In manufacturing, 45% of workers are at firms using robotics. Robot adoption and intensity depend much more on establishment size than on firm age. — [Acemoglu et al., NBER w30659](https://www.nber.org/papers/w30659); [Census Research Matters blog 2023](https://census.gov/newsroom/blogs/research-matters/2023/09/advanced-technology-use-and-automation-results.html) (snippet-level)
- **US factory structure:** In 2020, 93.1% of the 239,524 US factories had fewer than 100 employees (NAM data cited by NIST). — [NIST GCR 24-054, 2024](https://doi.org/10.6028/NIST.GCR.24-054)
- **EU:** About 1 in 5 large EU enterprises use industrial robots. The share of all EU enterprises using robots fell slightly, from 6.7% (2018) to 6.3% (2022). — [Eurofound data catalogue](https://www.eurofound.europa.eu/en/data-catalogue/share-enterprises-using-industrial-or-service-robots-eu-2018-2022); [Eurostat news (older, 2019)](https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20190121-1)
- **Ireland 2022 (all sectors, any robot type):** 20% of large firms, 8% of medium firms and 2% of small firms use robots. — [CSO Ireland 2022](https://www.cso.ie/en/releasesandpublications/ep/p-isse/informationsocietystatistics-enterprises2022/useofrobots/)
- **Spain Q1 2022 (any robot):** About 6.8% of firms with 10–49 employees, 13.6% with 50–249 and 26.3% with 250+. The extracted table was garbled, so treat these values as provisional. — [INE Spain](https://ine.es/jaxi/Tabla.htm?L=1&tpx=53913)
- **Germany (KfW, July 2026):** Autonomous robots are rare in the Mittelstand. KfW states that (industrial) robots mainly come into question for larger companies. The exact share could not be extracted. — [KfW Fokus Nr. 554](https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Fokus-Volkswirtschaft/Fokus-2026/Fokus-Nr.-554-Juli-2026-KI_Mittelstand.pdf) (snippet-level)
- **McKinsey Global Industrial Robotics Survey 2022 (global, mostly larger firms):** The top adoption barriers were capital cost of robots (71%) and general lack of experience with automation (61%). Firms that had already committed capital struggled with lack of knowledge, ROI, and technological immaturity. — cited in [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **Peerless Research / Modern Materials Handling 2022 (US, warehousing/manufacturing):** The top challenges in ranked order were (1) identifying and achieving ROI, (2) lack of internal robotics expertise and experience, (3) cultural issues, and (4) long lead times. 23% currently used automation/AMRs, 21% planned to within 3 years, and 40% had no plans. — cited in [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **NIST cobot-integration study of small enterprises (Horst, Messina, Marvel 2021, NIST AMS 100-41):** Barriers listed include:
  - lack of robot adaptability to a wide enough variety of workcells
  - **length of time to change between different part batch types**
  - **length of time to reprogram vision systems**
  - **cost of multiple different and incompatible programming languages and connectors**
  - difficulty finding technical person(s) to keep the robot running
  - concern about the long-term support of startup vendors
  - union challenges

  This is the most direct evidence for project pain points (b) and (c). It dates from 2021. — cited in [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **MHI/MMH survey:** One hurdle is the perception that robotics does not suit customised, unpredictable-order operations. NIST adds that greater flexibility would let more SMEs use robots, "since they tend to work in high-mix, low-volume production". — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **MIT Work of the Future (Sanneman, Fourie, Shah 2020/2021; interviews mostly in the European ecosystem):** Industrial robots pay off mainly in high-volume production at large firms and make less economic sense for SMEs doing high-variety, low-volume work. — [arXiv 2010.14537](https://arxiv.org/abs/2010.14537); [MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/how-smaller-firms-can-harness-potential-collaborative-robots)
- **Academic (SME/I4.0 systematic review):** SMEs face pronounced early-stage barriers: limited knowledge, limited resources, and uncertainty about how to implement and what the outcome will be. — [ResearchGate SLR](https://www.researchgate.net/publication/360094615_Drivers_and_barriers_of_Industry_40_technology_adoption_among_manufacturing_SMEs_a_systematic_review_and_transformation_roadmap)
- **Swedish SME cobot interviews (thesis):** Challenges cover safety, performance, strategy, involvement and training. With small lot sizes, a robot cell can be hard to justify. — [DiVA thesis](https://www.diva-portal.org/smash/get/diva2:1568656/FULLTEXT01.pdf)
- **[VENDOR] ABB survey:** Almost one-third of respondents named ease of use and simple programming as their key criteria when investing in robotic automation. — [ABB news](https://new.abb.com/news/detail/103697/prsrl-working-together-without-barriers-collaborative-robotics-and-the-growing-appeal-of-cobots) (snippet-level)

### Inferences
- SMEs clearly adopt fewer robots, which supports the project's choice of target market. However, the top-ranked barriers in surveys are cost/ROI and lack of expertise. Programming ease is one route to lowering both, but it is rarely the first-named barrier.
- The project's target customer ("SME with a few robots") is a minority within a minority: about 2–8% of small/medium firms use robots at all. The project addresses existing robot users, not the far larger group of non-adopters. Most of the barrier evidence above concerns non-adopters.

### Gaps
- No EU-wide Eurostat breakdown of *industrial* robot use by size class was retrieved; dataset isoc_eb_p3d holds it. No German (Destatis) size-class figure was found.
- No primary VDMA or Fraunhofer survey of SME robot barriers was retrieved.

## Q2. Integration and programming share of cell cost; integrator rates; programming and changeover times

### Takeaway
The robot arm is commonly put at about 25–40% of an installed cell. Integration (engineering, programming, safety, tooling, commissioning) makes up most of the rest. Multiples of up to 4–6x the robot price are quoted, but they rest on interviews and trade press, not audited data. Programming and commissioning on its own is quoted at about 25–35% of project cost. Hard, independent data on re-programming and changeover times in high-mix/low-volume settings is scarce.

### Cited Findings
- "Many types of robots are now inexpensive, but integration is not. Integration accounts for up to five times the cost of the actual robot." Firms also need to keep the integrator involved "if small changes must be made to the line". Some firms find it cheaper to dispose of a line's robots because they cannot be reused. There is also a scarcity of integrators. — [NIST GCR 24-054 (2024), citing Sanneman et al. 2021](https://doi.org/10.6028/NIST.GCR.24-054)
- The MIT interviews found integration at 4–5x the robot price. Integrators are needed "even for small updates" to lines, which costs time and capital. — [MIT Work of the Future brief](https://workofthefuture-taskforce.mit.edu/research-post/the-state-of-industrial-robotics-emerging-technologies-challenges-and-key-research-directions); [MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/how-smaller-firms-can-harness-potential-collaborative-robots)
- The robot is about 25% of total implementation cost (older study, about 2010). — [Industrial Robot / Emerald](https://www.emeraldinsight.com/insight/content/doi/10.1108/ir.2010.04937aaa.002/full/html)
- [INTEGRATOR/VENDOR guides] The robot arm is "rarely more than a third" of an integrated cell. Controls, integration and programming make up 25–35% of installed cost, and commissioning and training 5–8%. Another guide puts the robot at 25–40% of project cost. A trade publication gives integration (safety, tooling, programming) as 4–6x the robot cost. An IFR official, quoted second-hand, says programming plus integration is 50–70% of application cost. — [lanpdt](https://lanpdt.com/tech-talk-episode-19/); [engineering.com](https://www.engineering.com/story/time-and-money-how-much-do-industrial-robots-cost); [Robotiq palletizing](https://blog.robotiq.com/the-true-cost-of-robotic-palletizing)
- [VENDOR] The drag&bot founder said programming and commissioning are typically about 30% of project costs. — [automationspraxis](https://automationspraxis.industrie.de/robotik/roboter-ganz-einfach-programmieren-mit-wandelbots-artiminds-und-dragbot/) (snippet-level)
- **Programming time examples:**
  - IFR: teach-pendant programming took 1 h 35 min to weld three seams, and the cell does not produce during this time.
  - [VENDOR via IFR] Programming a welding robot for one excavator bucket previously "took days or weeks" and now takes 10 minutes using AI/vision.
  - Arc-welding case (Crown): manual programming of a part fell from "several days" to "a few hours" with offline programming.

  — [IFR blog](https://ifr.org/post/traditional-robot-programming-vs-ai-machine-vision); [Automate OLP article (OLP-vendor input)](https://www.automate.org/robotics/industry-insights/demystifying-robot-offline-programming)
- **Teach vs offline programming (Sirris, Belgian research centre):** Teach-in remains the benchmark and is preferred for simple programs. Offline programming is preferred for complex programs, but rebuilding the workcell virtually takes time and needs calibration (millimetre errors make offline programs fail). Reducing programming complexity is "essential" for robot adoption in high-mix low-volume production. — [Sirris](https://sirris.be/en/inspiration/teach-or-not-teach-thats-question-robotic-programming-smaller-series)
- [VENDOR] Cobot reprogramming cost "typically $500–$2,000". This is unverified. — [SZGH ROI guide](https://www.szghtech.com/robot-guide-cobot-roi-calculator-payback-period)
- **Rates (US, employee wages, not integrator billing rates):** Robot programmer average $21.50/h (Payscale 2026) or $31/h (Salary.com). Robotics integrator average $52.66/h (ZipRecruiter). Integrator billing rates are presumably higher, but no source was found. — [Payscale](https://www.payscale.com/research/US/Job=Robot_Programmer/Hourly_Rate); [ZipRecruiter](https://www.ziprecruiter.com/Salaries/Robotics-Integrator-Salary)

### Inferences
- If programming and commissioning are about 25–35% of the initial cell cost, a natural-language layer can only reduce that slice. Safety, tooling, fixturing, grippers and perception (most of the cost) stay untouched. The project's value case should therefore rest on recurring re-tasking cost and downtime, not on initial integration.
- The "minutes instead of days" claims mostly come from vendors, apply to welding and path-heavy tasks, and are achieved with CAD/vision automation rather than with a language interface.

### Gaps
- No integrator billing rates (USD or EUR per hour or per day) were found from a credible source. Searching German sources ("Stundensatz Roboterprogrammierung") is a recommended next step.
- No peer-reviewed measurement of re-programming or changeover time per product variant in SME high-mix/low-volume cells was found.

## Q3. Scarcity of robot programmers and automation skills

### Takeaway
There is strong general evidence of manufacturing labour and skills shortages. Automation, controls and simulation skills are named among the scarcest. However, no robot-programmer-specific shortage statistic from a primary source was found.

### Cited Findings
- **Deloitte & Manufacturing Institute 2024 (US):** The US will need up to 3.8 million net new manufacturing workers in 2024–2033, and about 1.9 million of these jobs could go unfilled. Demand for simulation and software skills is up 75%. — [Manufacturing Dive](https://www.manufacturingdive.com/news/manufacturing-labor-shortage-2033-deloitte-mi-report-2024/713133/); [MI Digital Skills report PDF](https://themanufacturinginstitute.org/wp-content/uploads/2024/04/Digital_Skills_Report_April_2024.pdf)
- A secondary source says the shortest-supplied skills are simulation, automation, controls and maintenance of automated equipment. It also cites 2.3 million US technician openings for 2025–2030, which is unverified. — [Edwartens blog](https://edwartens.com/blog/manufacturing-skills-gap-2026) (secondary, low reliability)
- NIST (2024) notes a "scarcity of integrators, which is seen as a liability". In NIST's small-firm cobot study, "difficulty in finding technical person(s) to keep the robot running correctly" is listed as a barrier. — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- MIT (Shah): small and medium firms find it very difficult to take robot programming in-house because of the technical expertise required. — [MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/how-smaller-firms-can-harness-potential-collaborative-robots)
- A study cited in a TUM thesis says small firms (fewer than 30 employees) often lack a dedicated IT department able to maintain robotic workcells. — [TUM mediatum](https://mediatum.ub.tum.de/doc/1729936/1729936.pdf) (snippet-level)
- **Germany (Bitkom 2026, n=555 industrial firms with 100+ employees):** 48% agree that current job cuts at other industrial firms help them close their skilled-worker gaps (2025: 34%). Skills gaps persist even in a downturn. — [Bitkom Industrie 4.0 2026](https://www.bitkom.org/sites/main/files/2026-07/09072026-bitkom-studienbericht-industrie-40-2026_0.pdf)
- KfW (secondary): for AI in the Mittelstand, the main hurdles are lack of skilled staff, limited time and insufficient data. — [KfW Fokus 554](https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Fokus-Volkswirtschaft/Fokus-2026/Fokus-Nr.-554-Juli-2026-KI_Mittelstand.pdf) (via blog, snippet-level)

### Inferences
- Pain point (a), "every change needs a scarce programmer/integrator", is qualitatively supported by NIST and MIT: integrators are needed even for small changes, and integrators are scarce. It lacks a quantified "how many changes per year at what cost" figure.

### Gaps
- No primary statistic on vacancies or time-to-fill for robot programmers, in either the US or Germany (for example from the IAB or the Bundesagentur Engpassanalyse for Mechatronik/Automatisierungstechnik).

## Q4. How often do SMEs re-task robots? Is re-programming the main pain, or are integration, safety, financing, part variability or gripping bigger?

### Takeaway
There is no systematic data on how often SMEs re-task robots. The evidence suggests most robots, cobots included, stay dedicated to one task, *because* redeployment is hard. Low utilisation is the result. Survey rankings put ROI/capital, expertise and integration ahead of re-programming. Part variability, vision and gripper changeover appear as distinct technical barriers that a language interface does not remove.

### Cited Findings
- [VENDOR, OMRON UK] Cobots are "usually dedicated to a single task, as redeploying them is time-consuming and complex". It is "not uncommon for a cobot to be used for as little as 20% of the time". This is anecdotal and comes from a seller of a redeployment product. — [CDA Magazine](https://www.controlsdrivesautomation.com/Cobot-innovation-resolves-redeployment-challenge)
- The NIST small-firm study lists changeover time between part batch types, vision reprogramming time and robot adaptability across workcells as barriers. This is qualitative support for pain point (b). — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- MIT: ease of programming alone may not cut integration time. Robots that can be reconfigured and reprogrammed help offset high integration costs. — [arXiv 2010.14537](https://arxiv.org/abs/2010.14537) (snippet-level)
- An academic analysis of SME manufacturing says current robot programming techniques do not suit frequent changes to highly customised products made in small batches. — [TUM mediatum](https://mediatum.ub.tum.de/download/1470882/1470882.pdf) (snippet-level)
- Contradicting or competing barriers:
  - McKinsey's top barriers are capital cost (71%) and lack of experience (61%), not re-programming.
  - Peerless ranks ROI first.
  - NIST also lists hazardous environments, unions and vendor longevity.

  — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **Most automated applications:** McKinsey 2022 shows the highest planned or implemented adoption for palletising/packaging and goods receiving, then sorting, picking and machine tending. Assembly, surface treatment and welding come lower. — [NIST GCR 24-054 Fig. 5–6](https://doi.org/10.6028/NIST.GCR.24-054)

### Inferences
- The project's demo task ("stack boxes 2 to 10 on the green box") is palletising-like. That is the most-adopted application class, and also the one where existing vendor palletising wizards (pattern configurators) already give no-code changeover. The incremental value of natural-language control there may be small.
- Plausible counter-thesis: in real SME cells the binding constraint on changeover is physical (grippers, fixtures, part presentation, vision recalibration, safety re-validation), not the program logic. The project's skill library with safety checks addresses program logic and some safety checks, but not grippers or fixtures.
- Low utilisation of dedicated robots (if the about 20% anecdote holds) is a real opportunity, but the claim needs independent evidence.

### Gaps
- No survey or dataset was found on re-tasking frequency (for example changes per robot per year, or the share of robots on one fixed program for over 1 year). This is a key evidence gap for the project's value proposition, and customer interviews with target SMEs are recommended to fill it.

## Q5. Demonstrated value of no-code/low-code robot programming tools for SMEs

### Takeaway
Quantified savings come almost entirely from vendor marketing and are often measured at large automotive firms, not SMEs. Academic studies show usability gains for non-experts in lab settings. No independent, SME-specific, field-measured cost or time reduction was found.

### Cited Findings
- [VENDOR] Wandelbots claims robots can be programmed 70x faster and with up to 90% lower cost. The pilots were at large automakers, not SMEs. — [automationspraxis](https://automationspraxis.industrie.de/robotik/roboter-ganz-einfach-programmieren-mit-wandelbots-artiminds-und-dragbot/); [mrk-blog](https://mrk-blog.de/en/teachen-mit-wandelbots/)
- [VENDOR] ArtiMinds automotive plastic-rivet insertion: about 200 senior-expert hours (about EUR 20,000) with conventional programming vs under EUR 500 with ArtiMinds. A force-controlled task was set up in "five minutes instead of days". — [automation.com case study](https://www.automation.com/article/case-study-future-software-supported-robotics); [machinebuilding.net](https://www.machinebuilding.net/easier-faster-robot-programming-for-assembly-operations)
- [VENDOR] drag&bot aimed to halve automation costs. No measured result was found. A Fraunhofer-linked project page only "promises" quick programming by non-experts. — [KI-Fortschrittszentrum](https://www.ki-fortschrittszentrum.de/en/project/drag-and-imitate-human-centered-robot-programming/)
- [ACADEMIC] A TUM thesis on SME robot adoption found spatial, movement-based programming improved non-expert usability by 51% over similar methods (lab study). — [TUM mediatum](https://mediatum.ub.tum.de/download/1470882/1470882.pdf) (snippet-level)
- [ACADEMIC] Voice programming of cobots, a web-based pragmatic approach (Int. J. Computer Integrated Manufacturing, 2022), is a direct precedent for natural-language robot instruction. — [Taylor & Francis](https://www.tandfonline.com/doi/pdf/10.1080/0951192X.2022.2148754)
- Example of SME self-integration without integrators: a NIST case of a small firm doing cobot machine tending in-house to stay agile and add products rapidly. — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)

### Inferences
- No-code tools (UR PolyScope, Wandelbots, drag&bot, ArtiMinds, palletising wizards) already compete for the "non-programmer" user. The project must show advantages over these, such as cross-vendor abstraction, natural language and safety-checked skill composition, not just over raw vendor languages.
- drag&bot was acquired by ArtiMinds and Wandelbots later pivoted toward a developer platform. This suggests SME no-code robot programming has been a hard business, but both points are unverified here and should be checked.

### Gaps
- No independent ROI study of UR PolyScope or RoboDK use in SMEs was found. No published field data on LLM-based robot instruction in production was found.

## Q6. Willingness to pay and ROI/payback thresholds

### Takeaway
SMEs and manufacturers typically expect automation to pay back within about 1–3 years. About half of surveyed decision-makers want 2 years or less. Small batches make that harder to reach for conventional cells.

### Cited Findings
- **Robot Magazine (France) Robotics Barometer 2026, business decision-makers (sample size not given):** 48% expect payback within 2 years (14% under 1 year, 34% in 1–2 years). 20% have no target. — [Robot Magazine](https://www.robot-magazine.fr/en/robotics-barometer-2026-what-businesses-want/)
- **US MEP (Pennsylvania, Mantec):** A well-selected cobot pays back in 12–18 months, and AMR/AGV payback is 18–30 months. This is guidance, not survey data. — [Mantec](https://mantec.org/news/robotics-on-the-line-simple-roi-calculator-adoption-roadmap/)
- An 18–36-month typical target is attributed to A3 by a secondary site, and McKinsey is said (second-hand) to have found payback compressing from 5–8 years to 1–3 years. Neither could be verified. — [oxmaint](https://oxmaint.com/industries/manufacturing-plant/manufacturing-automation-roi-calculation-framework) (low reliability)
- In surveys, ROI is the top challenge for 2022 respondents (Peerless) and capital cost the top barrier (McKinsey, 71%). — [NIST GCR 24-054](https://doi.org/10.6028/NIST.GCR.24-054)
- **Germany (Bitkom 2026):** 58% of industrial firms expect the current economic situation to slow their digitalisation (2025: 44%). This is a financing and timing headwind for new automation software. — [Bitkom Industrie 4.0 2026](https://www.bitkom.org/sites/main/files/2026-07/09072026-bitkom-studienbericht-industrie-40-2026_0.pdf)

### Inferences
- A natural-language programming layer would need to show payback inside 1–2 years, mainly through avoided integrator call-outs and reduced changeover downtime. Without re-tasking frequency data (Q4 gap), this ROI case cannot yet be quantified.

### Gaps
- No SME-specific, primary willingness-to-pay figure for robot programming software was found.

## Q7 (pain point d). Acceptability of cloud AI vs on-premise for manufacturers

### Takeaway
German firms show strong data-security and sovereignty concerns about cloud AI. The evidence that cloud AI is "not acceptable" is mixed, though: cloud AI use is growing, and many industrial firms already use AI.

### Cited Findings
- **Bitkom cloud survey (about 2024, 603 German firms with 20+ employees):** 64% see AI from the cloud as a security risk and 62% as incompatible with data protection. Only 17% used cloud AI. — [heise on Bitkom](https://www.heise.de/en/news/Bitkom-Everyone-wants-the-German-cloud-9788359.html) (snippet-level)
- **Bitkom Cloud Report 2026 (all sectors):** 42% use AI services from the cloud and 69% expect them to be relevant in 5 years. Three-quarters pursue IT security as a goal of cloud use. — [Bitkom Cloud Report 2026](https://www.bitkom.org/sites/main/files/2026-09/bitkom-study-report-cloud-report-2026-en.pdf) (snippet-level)
- **Bitkom industry surveys:** 40–42% of German industrial firms (100+ employees) use AI, for example for machine monitoring or robot control, and more than a third plan to. 79% say AI will be decisive for competitiveness, and 55% fear German industry will "oversleep" the AI revolution (2025: 46%). — [GTAI](https://www.gtai.de/en/invest/industries/digital-economy/industrie-4-0-goes-mainstream-as-ai-shows-the-manufacturing-way-ahead-1993066); [Silicon Saxony](https://silicon-saxony.de/en/bitkom-three-quarters-of-the-industry-are-missing-out-on-ai-opportunities/); [Bitkom Industrie 4.0 2026](https://www.bitkom.org/sites/main/files/2026-07/09072026-bitkom-studienbericht-industrie-40-2026_0.pdf)
- **Older (2020) Bitkom data:** Two-thirds of industrial firms cite data protection and data security as significant obstacles to Industrie 4.0. — [Weyer summary of Bitkom 2020](https://www.weyer-gruppe.com/en/2020/05/26/bitkom-survey-on-industry-4-0-germanys-factories-become-more-digital/) (older)

### Inferences
- An on-premise LLM is a credible differentiator for German and EU manufacturers. Still, "cloud AI not acceptable" overstates the case: 42% already use cloud AI services. A sovereign or EU cloud option may satisfy many customers. On-premise also brings its own SME cost (GPU hardware, IT maintenance), which conflicts with the "no IT department" finding in Q3.

### Gaps
- No manufacturing-specific figure on accepting cloud connectivity for robot or OT control was found (as opposed to IT or AI generally). The safety and OT-security angle (IEC 62443) was not researched.
