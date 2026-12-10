# 10 Steering agents: earned autonomy

Most governance frameworks stop at "a human approves every output". That is right for a pilot and wrong as a permanent state: it caps the value and burns out the reviewers. This chapter is the AI-native add-on: how autonomy is granted, measured and taken back, category by category.

## 10.1 Three modes of working with AI

Anthropic's AI Fluency framework (Dakan, Feller and Anthropic, 2025) distinguishes three modes:

| Mode | What happens | Example in a mid-sized company |
|---|---|---|
| Automation | the AI executes a defined task on instruction | classify incoming emails |
| Augmentation | human and AI work together as thinking partners | draft an answer, the expert refines it |
| Agency | a human configures the AI to perform future tasks on their behalf | an agent answers standard questions within set limits |

Usage data shows both modes side by side: in Anthropic's Economic Index (January 2026), augmentation was again slightly more common than automation on Claude.ai, while business API use leaned strongly towards automation (77 % in the September 2025 report). The question is never "AI or human" but which mode for which task.

The same framework defines the four competencies people need, the **4Ds**: Delegation (what to give to AI at all), Description (communicating the task), Discernment (judging the output) and Diligence (taking responsibility for the result). They are a good backbone for the AI literacy plan required by Art. 4 AI Act (chapter 4).

## 10.2 Four levels of oversight, at the same time

| Level | Who | Decides |
|---|---|---|
| Human in command | management, steering group, works council | whether, where and how AI is used; switching it off; the works agreement |
| Human above the loop | AI product owner | goals, rules, autonomy level per category; monthly autonomy review |
| Human on the loop | agent supervisor (for example a team lead) | watches the queue, samples, alerts; steps in on exceptions |
| Human in the loop | experts in the team | approve outputs in categories where that is required |

## 10.3 Autonomy per category, not per system

Split the work into categories (for example "standard product question", "safety-relevant question", "complaint", "price or delivery commitment") and set the level per category:

| Level | Human role | Typical categories |
|---|---|---|
| C Expert review required | checks content and approves; approval documented | safety, liability, complaints, new customers, prices |
| B One-click approval | sees the draft with sources, approves or edits | standard questions with complete sources |
| A Autonomous with sampling | reviews a fixed sample afterwards; kill switch | sending a document, availability from the system |

Rules:
- **Every new category starts at C.** Some stay at C for good; that red line is set by the human in command.
- **Up one level** only in the monthly autonomy review, and only if three values have held for at least eight weeks: the **eval pass rate** in the category's test set (the share of fixed test cases the system still passes), the **zero-edit rate** (the share of suggestions the reviewer approves without changing the content), and no missed escalation in the sample. Thresholds are set per use case and reviewed.
- **Down immediately** after a serious incident, a red mark in a legal duty, or any change of model, prompt or sources without a passed eval run.
- **Co-determination:** moving a category up changes how people work. Inform the works council beforehand (§ 90 BetrVG) and evaluate approval data at team level only (§ 87 (1) no. 6 BetrVG).
- **Transparency:** once outputs reach customers without a human and customers interact with the system directly, Art. 50 AI Act applies.

The level scheme is adapted from Feng, McDonald and Zhang, *Levels of Autonomy for AI Agents* (2025), who define five levels by the role the user keeps, from operator to observer; three are enough for a mid-sized company. Deloitte describes a similar ladder from "recommends with sign-off" to "executes within pre-authorised guardrails" (*State of AI in the Enterprise*, 2026), and reports that only about one in five companies has a mature governance model for agents.

## 10.4 Steering metrics

| Metric | Definition | Why |
|---|---|---|
| Zero-edit rate per category | share of suggestions approved without content change | the core signal for earned autonomy |
| Correction rate by error class | factually wrong, incomplete, source missing, tone | every correction becomes a test case or a source fix |
| Escalation rate | cases handed to a human, per category | too high: the system does not help; too low: suspect missed escalations |
| Missed escalations | cases that should have been escalated (sample) | the most important safety metric |
| Eval pass rate | passed test cases per change | precondition for every step up |
| Cost per resolved case | cost of human plus AI divided by cases resolved | the number Finance asks for |
| Human-agent ratio | how many agents per supervising person, per task type | Microsoft (Work Trend Index 2025) calls it the new metric for human-agent teams; it makes oversight load visible |

## 10.5 When an agent, and when not

Bain (Technology Report 2025) sees agents as best suited for complex, non-deterministic work across several systems, with unstructured data and contextual reasoning. Anthropic's advice points the same way from the other side: use the simplest solution that works and add agency only where flexibility is needed. In a mid-sized company that usually means: a fixed workflow with an AI step first, an agent only where the fixed workflow keeps failing on exceptions.

## 10.6 Roles without new headcount

| Part-time role | Task | Time share (assumption) | Typical holder today |
|---|---|---|---|
| AI product owner | keeps the autonomy matrix, runs the review | 10 to 20 % | head of the business unit |
| Agent supervisor | queue, samples, escalations | 10 to 20 % | team lead |
| Knowledge curator | keeps sources valid and current | 10 to 30 % | product management, application engineering |
| Reviewer | approvals at levels B and C; every correction is a learning signal | per category | clerks and specialists |
| AI governance | register, duties, incidents | about 10 % | data protection or quality management |

## 10.7 Where the role is going

My expectation, not a forecast:

- Today: AI Transformation Manager or Lead, often fractional in the Mittelstand.
- In two to three years: Head of AI, AI enablement and governance, or an AI value office as a permanent function.
- In about five years: Chief AI Officer, a permanent Chief Transformation Officer, or a COO with an AI mandate.

**My own path into it:** from product marketing to AI transformation. The bridge is adoption: a product nobody uses has no value, and neither has an AI use case. What I learned in twenty years of launching ingredients (customer questions, proof, trust, internal sign-off across R&D, application, sales and the customer) is what decides whether AI is used.

Microsoft describes a similar arc for the whole organisation (*2025: The year the Frontier Firm is born*): from a human with an assistant, to human-agent teams, to work that is human-led and agent-operated, with every employee becoming an "agent boss". The playbook's stance: the arc is plausible, the pace is not given, and every step up in autonomy is earned with evidence.

## The autonomy matrix

One row per task category, six columns: share of requests, level today, target level in twelve months, the evidence that would justify the next level, who signs off while the category sits at C, and whether the category stays at C for good. It is reviewed monthly by the AI product owner and shown to the works council before any category moves up. Chapter 7 shows a filled example.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
