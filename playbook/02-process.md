# 2 The process: 11 steps with stage gates

The process runs in four phases. Each phase ends at a gate where the client decides, based on evidence, whether to continue, adjust or stop.

| Phase | Steps | Gate at the end |
|---|---|---|
| A Orient | 1 Ambition, 2 Foundation | **G0 Mandate:** value target and owner agreed |
| B Choose | 3 Identify, 4 Prioritise | **G1 Case:** one use case with business case and risk class |
| C Prove | 5 Pilot, 6 Stage gate, 7 Redesign | **G2 Pilot:** measured against baseline; continue, adjust or stop |
| D Scale | 8 Scale, 9 Adoption, 10 Value tracking, 11 Renewal | **G3 Scaled** (after step 9) and **G4 Value confirmed by Finance** (after step 10) |

## Engagement, steps and timing

| Engagement stage (chapter 1) | Steps | Typical duration | Gate |
|---|---|---|---|
| 1 AI Value Diagnostic | 1 to 4 | 3 to 4 weeks | G0, G1 |
| 2 AI Transformation Office | 5 to 10 | pilot 12 to 16 weeks; office 3 to 6 months | G2, G3 |
| 3 Hand-over | 11, and value confirmation | final weeks; G4 usually 6 to 12 months after go-live | G4 |

Durations are planning values from the worked example and the case study, not benchmarks. One-page checklists for every gate are in [`templates/gate-checklists.md`](templates/gate-checklists.md).

```mermaid
flowchart LR
  A[A Orient<br/>1 Ambition<br/>2 Foundation] -->|G0 Mandate| B[B Choose<br/>3 Identify<br/>4 Prioritise]
  B -->|G1 Case| C[C Prove<br/>5 Pilot<br/>6 Stage gate<br/>7 Redesign]
  C -->|G2 Pilot| D[D Scale<br/>8 Scale<br/>9 Adoption]
  D -->|G3 Scaled| E[10 Value tracking]
  E -->|G4 Value confirmed| F[11 Renewal]
  F -->|next use case| A
```

## The steps

### 1 Ambition and value target
- **Goal:** a value target the CEO owns, linked to a line in the P&L (margin, revenue, cost, risk).
- **Inputs:** company profile, key figures, running initiatives, previous failed projects.
- **Methods:** problem in three sentences; [Kotter, why change fails](03-method-library.md#kotter-fehler).
- **Output:** ambition statement with value target, owner and time frame.
- **Check:** Can the CEO name the P&L line this is about?

### 2 Foundation
- **Goal:** safe ground before the first pilot: approved tool, policy, AI literacy, data protection and works council agreement.
- **Inputs:** systems and data landscape, current private AI use (shadow AI), works council structure.
- **Methods:** [Digital maturity assessment](03-method-library.md#reifegrad-assessment), [AI literacy plan (Art. 4)](03-method-library.md#ki-kompetenz-art4), [governance framework and policy](03-method-library.md#governance-framework-policy).
- **Output:** maturity profile, interim AI rule (explains instead of punishes), literacy plan, works council involved.
- **Check:** Does anyone use AI with customer data today without an approved tool?

**Gate G0 Mandate:** value target, owner, budget frame and decision path agreed.

### 3 Use-case identification
- **Goal:** candidates along end-to-end workflows, not along tools.
- **Inputs:** process landscape with volumes, minutes and error rates; pain points from interviews.
- **Methods:** workflow mapping; [prompt comparison](03-method-library.md#prompt-vergleich) for quick feasibility tests.
- **Output:** long list with volume, time today, error cost and data source per candidate.

### 4 Prioritisation: value × feasibility × risk
- **Goal:** one pilot that proves value quickly and builds the foundation for the next.
- **Methods:** [data quality measurement](03-method-library.md#datenqualitaet), [risk classification](03-method-library.md#risikoklassifizierung-ai-act), [TCO and ROI](03-method-library.md#tco-roi), [decision memo](03-method-library.md#entscheidungsvorlage-minto).
- **Output:** ranked portfolio and a roadmap; the first use case with business case (range, not a point estimate) and risk class.
- **Check:** Is the data good enough, measured not assumed?

**Gate G1 Case:** management approves the pilot up to the next gate, with the full investment shown openly.

### 5 Pilot
- **Goal:** prove value under real conditions with a small group.
- **Must have before start:** baseline measured, target metric, stop criterion with date, human-in-the-loop rule, works council agreement, data protection impact assessment where required.
- **Methods:** [vendor matrix](03-method-library.md#vendor-matrix), [make or buy](03-method-library.md#make-or-buy), [data governance and RAG prerequisites](03-method-library.md#data-governance-rag), [champions and RACI](03-method-library.md#champions-raci).
- **Output:** running pilot, first measurement point (typically after about eight weeks), visible interim result.

### 6 Stage gate for AI
Five stages, each with evidence: **idea → validated case → pilot → scaled → value confirmed in the P&L.** Money flows stage by stage. The full investment is always shown, so nobody can say a project was cut small to stay under an approval limit. Staging is not splitting: the body that would decide the total is told the total before the first stage starts, and decides on the rest with measured results.

### 7 Workflow redesign
- **Goal:** redesign the work around AI instead of adding AI to the old process.
- **Methods:** [Lewin and ADKAR](03-method-library.md#lewin-adkar), [force field](03-method-library.md#kraftfeld-widerstand).
- **Output:** new process with a clear human-agent split, new roles (for example a data steward with planned time), updated onboarding.

**Gate G2 Pilot:** measured against baseline. Continue, adjust the approach, or stop the pilot. Stopping a pilot is not stopping the transformation.

### 8 Scale and operate
- **Goal:** from a pilot group to all users, with stable operations.
- **Covers:** platform, cost control, logging, incident handling, model and vendor changes, security (chapter 4).
- **Check:** Who operates it, and is that role funded?

### 9 Drive adoption
- **Methods:** [stakeholder map](03-method-library.md#stakeholder-map), [communication plan](03-method-library.md#communication-plan), [communication and transformation plan](03-method-library.md#kommunikations-transformationsplan), champions network.
- **Measure:** usage, not licences.

**Gate G3 Scaled.**

### 10 Value tracking and portfolio review
- **Goal:** value confirmed with Finance, use case by use case.
- **Methods:** [KPI framework](03-method-library.md#kpi-rahmen), [investment memo](03-method-library.md#investitionsvorlage), [board simulation and after action review](03-method-library.md#gremium-aar).
- **Rhythm:** monthly KPI update, quarterly portfolio review.

**Gate G4 Value confirmed.**

### 11 Continuous renewal
- **Goal:** the capability stays when the programme ends.
- **Covers:** policy review every year and with every new use case or tool change; skills and agents updated; the next use case from the portfolio.

## Cross-cutting at every step

- **Human first:** the consultant writes the first judgment before any AI input.
- **Challenge:** [persona challenge](03-method-library.md#persona-challenge) with two or three affected roles.
- **Review:** [guardian review](03-method-library.md#guardian-review) against the method's rubric.
- **Decide:** at the gate, in the decision maker's own words.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
