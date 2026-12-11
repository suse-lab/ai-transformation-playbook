# 3 Method library

27 methods, one entry each. The full working version of every method (inputs, steps, output template, review rubric) lives in the toolkit. Each method starts with a **first judgment written by the consultant**, before any AI input.

Reading key: **Step** = where it sits in the process (chapter 2) · **Source** = primary source; models from training material are labelled as such.

## Orient

<a id="reifegrad-assessment"></a>
### Digital maturity assessment
- **Purpose:** know the starting point before choosing use cases.
- **Step:** 2
- **How:** two pieces of evidence per dimension (strategy, technology, data, culture, processes, people); score 1 (ad hoc) to 5 (optimised); name the dimension that slows AI most.
- **Output:** radar profile, the one bottleneck, the role that fixes it.
- **Source:** capability maturity logic (CMM); six-dimension model from training material (neue fische), not an external standard.

<a id="kotter-fehler"></a>
### Why change fails (Kotter)
- **Purpose:** learn from earlier failed projects before starting the next.
- **Step:** 1
- **How:** check the eight errors against the company's history, each with evidence; write a countermeasure for the new project; flag errors that did not occur before but threaten now (for example declaring victory too early at a board meeting).
- **Output:** eight-row table with evidence and countermeasure.
- **Source:** Kotter, *Leading Change: Why Transformation Efforts Fail*, HBR, March/April 1995.

<a id="ki-kompetenz-art4"></a>
### AI literacy plan (Art. 4 AI Act)
- **Purpose:** plan provable literacy measures for the people who use, oversee, operate or own an AI system.
- **Step:** 2
- **How:** group people by role; define content per role (check a suggestion, spot fake sources and hidden instructions, work without the system); access only after training with proof.
- **Source:** Regulation (EU) 2024/1689 Art. 4, as amended by the Digital Omnibus on AI (Regulation (EU) 2026/1744).

## Choose

<a id="prompt-vergleich"></a>
### Prompt comparison with criteria
- **Purpose:** choose between prompt versions with criteria, not taste.
- **Step:** 3
- **How:** write yes/no criteria per reader first; run each version in a fresh chat with a fixed model (never "auto", never inside an agent with its own system prompt); score; iterate on the prompt, not the answer.
- **Output:** criteria table, both versions, scores, the difference in three sentences.
- **Source:** success criteria and evaluation before prompt changes (Anthropic, *Define your success criteria*: https://docs.claude.com/en/docs/test-and-evaluate/define-success); prompt structure ACTION and ACTION+ (Leaders of AI).

<a id="datenqualitaet"></a>
### Measure data quality
- **Purpose:** measure whether data is fit for AI instead of estimating it.
- **Step:** 4
- **How:** write the expectation first; run checks per dimension as a script, never by hand (completeness, uniqueness, validity, consistency, timeliness); interpret each finding for the use case.
- **Output:** measurement table, what must be fixed before the pilot.
- **Source:** DAMA-DMBOK2 (2017).

<a id="risikoklassifizierung-ai-act"></a>
### Risk classification (EU AI Act)
- **Purpose:** determine risk class, path and role of an AI system, with reasons.
- **Step:** 4
- **How:** prohibited practices (Art. 5) → product safety (Annex I) → the eight Annex III areas → exception Art. 6(3) and the profiling rule → transparency (Art. 50) → role (provider or deployer). Then the intent test: which intended use would change the class?
- **Output:** class, path, three most urgent duties, open legal questions.
- **Source:** Regulation (EU) 2024/1689 Art. 5, 6, 50, Annex I and III; Digital Omnibus on AI for application dates.

<a id="tco-roi"></a>
### TCO and ROI
- **Purpose:** total cost and benefit over the useful life, as a range.
- **Step:** 4 and 10
- **How:** name the shakiest assumption first; one source for all figures; three scenarios; separate cash-effective savings from freed capacity; reverse calculation of the threshold the pilot must reach (chapter 6).
- **Source:** Total Cost of Ownership, popularised by Gartner in 1987.

<a id="entscheidungsvorlage-minto"></a>
### Decision memo (Minto)
- **Purpose:** one decision on one page, answer first.
- **Step:** 4
- **How:** recommendation in one sentence, three reasons, cost with range, who decides, first step under the approval limit, stop criterion with date, what the memo does not solve.
- **Source:** Minto, *The Pyramid Principle* (Pitman, 1987; earlier editions self-published).

## Prove

<a id="vendor-matrix"></a>
### Vendor matrix
- **Purpose:** compare platforms with weighted criteria and derive the AI Act role.
- **Step:** 5
- **How:** criteria from the stakeholders who set them (data protection, finance, IT, works council, HR); weights sum to 100; knock-out criteria first; security questions to every vendor (chapter 4); vendor claims checked at the primary source with date (a worked check: chapter 4.5).
- **Output:** weighted matrix, choice, role (deployer or provider).
- **Source:** weighted scoring matrix; Model Context Protocol (Anthropic, 25 November 2024) as an integration path.

<a id="make-or-buy"></a>
### Make or buy
- **Purpose:** decide between buy, build, partner or hybrid.
- **Step:** 5
- **How:** rate options on capability, complexity, criticality and time to value; derive the AI Act role per option (building can make you a provider).
- **Source:** three criteria (capability, complexity, criticality) from training material (neue fische); background: Williamson, *Markets and Hierarchies*, 1975 (transaction costs); Prahalad and Hamel, *The Core Competence of the Corporation*, HBR 1990; Regulation (EU) 2024/1689 Art. 25 for the provider question.

<a id="data-governance-rag"></a>
### Data governance and RAG prerequisites
- **Purpose:** clear ownership for every data source an assistant will read.
- **Step:** 5
- **How:** per source a data owner (decides the rules), a data steward (owns quality and upkeep, in the business) and IT as custodian (runs the technology); a freshness rule per source; RAG prerequisites (one valid version per document, permissions checked before indexing, personal data removed, external text treated as untrusted).
- **Source:** DCAM (EDM Association); Lewis et al., *Retrieval-Augmented Generation*, NeurIPS 2020.

<a id="champions-raci"></a>
### Champions canvas and RACI
- **Purpose:** pick change agents and set responsibilities with exactly one A per task.
- **Step:** 5
- **How:** canvas per champion (why, role, time budget, what they gain, risk); RACI for the pilot tasks; a champion only with protected time.
- **Source:** Prosci change agent network; RACI per PMBOK.

<a id="lewin-adkar"></a>
### Lewin and ADKAR with barrier point
- **Purpose:** find where change gets stuck, per affected group.
- **Step:** 7
- **How:** Lewin's three phases with completion criteria; ADKAR scores 1 to 5 per group; the barrier point is the first stage below 3.
- **Source:** Lewin, *Human Relations* 1(1), 1947 ("refreeze" is later textbook language); Hiatt, ADKAR, Prosci 2006.

<a id="kraftfeld-widerstand"></a>
### Force field and resistance
- **Purpose:** weigh driving and restraining forces and choose where to act.
- **Step:** 7
- **How:** current and target state in two sentences each; forces with strength 1 to 5 and evidence; when forces are balanced, release brakes rather than push harder; strategy per resistance type.
- **Source:** Lewin, *Field Theory in Social Science*, 1951; Kotter and Schlesinger, *Choosing Strategies for Change*, HBR 57(2), 1979.

## Scale and adopt

<a id="stakeholder-map"></a>
### Stakeholder map
- **Purpose:** make power and interest visible and set a strategy per person.
- **Step:** 9
- **How:** name the most important person not yet convinced; compute the map by script; strategy and next step per person.
- **Source:** Mendelow 1981 (ICIS proceedings; "1991" is a citation error); Eden and Ackermann, *Making Strategy*, 1998.

<a id="communication-plan"></a>
### Communication plan
- **Purpose:** one core message per group and channel, with a check that it landed.
- **Step:** 9
- **How:** one-sentence message per group; channel that is actually read; sender; timing; how you know it arrived.
- **Source:** Kotter, *Leading Change: Why Transformation Efforts Fail*, HBR 1995 (under-communicating the vision); Prosci research on preferred senders (business reasons from senior leaders, personal impact from the direct supervisor).

<a id="kommunikations-transformationsplan"></a>
### Communication and transformation plan
- **Purpose:** sequence messages and phases of the change.
- **Step:** 9
- **How:** decide who must hear first (usually the works council); phases with result, owner and escalation level.
- **Source:** Kotter 1995 (eight errors, used as a sequence); § 90 BetrVG (informing the works council in time on new technology).

## Govern

<a id="governance-raci-eia"></a>
### Governance RACI and ethics impact assessment
- **Purpose:** responsibility across the lifecycle and a check of ethical consequences.
- **Step:** 2 and 5
- **How:** fill five roles; RACI over five lifecycle phases; who bears the downsides, can we explain the logic, what is the stop criterion.
- **Source:** ISO/IEC 42001:2023; ISO/IEC 42005:2025 (AI system impact assessment).

<a id="audit-readiness"></a>
### Audit readiness
- **Purpose:** would the project pass an audit today, and what fixes the most?
- **Step:** 5 and 8
- **How:** first judgment on where it would fail first; evidence folder per audit question (proof, location, who maintains it, gap technical or organisational); traffic light per question; three measures with owner and deadline; separation of duties checked.
- **Output:** evidence folder, traffic lights, three measures, overall rating.
- **Source:** Regulation (EU) 2024/1689 Art. 4, 9 to 17, 26; GDPR Art. 28, 30, 35; IIA Three Lines Model (2020).

<a id="governance-framework-policy"></a>
### Governance framework, policy and dashboard
- **Purpose:** rules, a policy people can follow, and steering metrics.
- **Step:** 2 and 11
- **How:** framework along Govern, Map, Measure, Manage; policy with "may" and "may not"; every rule with an enforcement path; duty kept separate from voluntary standard.
- **Source:** NIST AI RMF 1.0 (26 January 2023); ISO/IEC 42001:2023.

## Measure and decide

<a id="kpi-rahmen"></a>
### KPI framework
- **Purpose:** leading, lagging and governance metrics with a baseline.
- **Step:** 10
- **How:** per metric baseline, target, measurement path, owner; include the human-agent ratio as a governance metric.
- **Source:** Kaplan and Norton, *The Balanced Scorecard*, HBR, January/February 1992.

<a id="investitionsvorlage"></a>
### Investment memo
- **Purpose:** an investment decision in the language of Finance.
- **Step:** 10
- **How:** five blocks (case, cost, KPIs, risks, governance); objections from a practice board; changes made visible.
- **Source:** five-block format from training material (neue fische); Minto for structure.

<a id="gremium-aar"></a>
### Board simulation and after action review
- **Purpose:** simulate the decision, check consistency, learn from the run.
- **Step:** 10
- **How:** a vote per board role, each with its condition; consistency check of the memo against earlier results (same figures, same roles, same dates); after action review in four questions: what was planned, what happened, why, what to keep or change. The review looks for causes, not for someone to blame.
- **Output:** vote table, consistency table, after action review.
- **Source:** After Action Review, US Army TC 25-20 (1993), current TC 7-0.1 (2025).

## Cross-cutting

<a id="persona-challenge"></a>
### Persona challenge
- **Purpose:** attack every interim result from the view of those affected, before the decision.
- **Skill:** [`persona-challenge`](../sample-skill/persona-challenge/SKILL.md)
- **How:** two or three personas built only from the case file (one who carries the project, one who can stop it); fixed five-point answer with a pre-mortem; they only give in when their stated condition is met. Persona answers are simulations and labelled as such.
- **Source:** Klein, pre-mortem, HBR 85(9), 2007; silicon sampling (Leaders of AI).

<a id="guardian-review"></a>
### Guardian review with rubric
- **Purpose:** check a result against fixed criteria before the decision.
- **How:** every rubric line with a location in the result; score 0 to 10; at most two rounds, then a human decides.
- **Source:** evaluator-optimizer pattern (Anthropic, 2024); guardian agents (Gartner, 2025).

<a id="team-vergleich"></a>
### Team comparison
- **Purpose:** compare several versions of the same case section by section.
- **How:** fix your own version before reading the others; then agreement, different judgments, errors, gaps.
- **Source:** Delphi principle; evaluator-optimizer pattern.

<a id="case-durchspielen"></a>
### Play through a case (training mode)
- **Purpose:** build skill instead of copying solutions; the AI is a sparring partner, not the author.
- **How:** brief, guiding question with the files to read, first judgment by the learner, hint ladder (question, location, partial example), then entry in the learner's own words.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
