# The AI Transformation Office Playbook

How I run AI transformation in mid-sized companies: from the first diagnostic to measured value in the P&L, compliant with the EU AI Act and German co-determination.

Author: Sunarie Servais · Version 1.0 · December 2026

> **Status:** Version 1.0. Method, structure and facts were checked in December 2026; legal dates against the Official Journal. Judgments and lessons are the author's own. Worked through on one full case study ([what that was](09-lessons.md#the-case-study-behind-these-lessons)); not yet on a client mandate.

## The playbook in two minutes

- **The problem:** most companies can try AI; few turn pilots into measured value. Mid-sized companies face this with no CAIO, a small IT team, a works council and tight approval limits.
- **The answer:** an AI Transformation Office: 11 steps in four phases with five gates, from ambition to value confirmed by Finance.
- **Value:** cash and freed capacity are shown separately; a conservative case and a strict revenue threshold make the decision honest; the first stage stays under the approval limit, the full investment is shown.
- **Governance:** co-determination by design (no individual evaluation), EU AI Act duties as design input, security measures mapped to OWASP.
- **AI-native:** autonomy is earned per task category with evidence and withdrawn after a serious incident.
- **Proof of method:** a fictional food-tech example played through end to end, benchmarked against leading consultancies and AI companies.

![The playbook on one page](assets/playbook-on-a-page.svg)

## How to read it

| Chapter | Question it answers |
|---|---|
| [Executive summary](executive-summary.md) | The whole playbook on one page |
| [0 Introduction](00-introduction.md) | Why another playbook, and what is different here |
| [1 Stance](01-stance.md) | What an AI Transformation Office is, and the principles behind it |
| [2 The process](02-process.md) | The 11 steps from ambition to renewal, with stage gates |
| [3 Method library](03-method-library.md) | 27 methods, each with purpose, steps and primary source |
| [4 Governance for the Mittelstand](04-governance.md) | Roles, co-determination, EU AI Act duties, security, audit readiness |
| [5 The Transformation OS](05-transformation-os.md) | The agentic system: one framework, many mandates |
| [6 Measuring value](06-measuring.md) | KPI pyramid, value stage gates, threshold calculation |
| [7 Worked example](07-example.md) | A fictional mid-sized company, played through end to end |
| [8 Ways of working](08-ways-of-working.md) | Human first, marked AI drafts, source loops, audit trail |
| [9 Lessons learned](09-lessons.md) | What went wrong, what I changed |
| [10 Steering agents](10-agent-steering.md) | Earned autonomy per category, steering metrics, roles, where the role is going |
| [11 Benchmark](11-benchmark.md) | What leading consulting and AI companies recommend, what the Mittelstand has to adapt, and where I disagree |
| [12 Appendix](12-appendix.md) | Sources, glossary, templates |
| [Gate checklists](templates/gate-checklists.md) | One page per gate, G0 to G4 |

## The process at a glance

```mermaid
flowchart LR
  A[A Orient<br/>Ambition, Foundation] -->|G0 Mandate| B[B Choose<br/>Identify, Prioritise]
  B -->|G1 Case| C[C Prove<br/>Pilot, Stage gate, Redesign]
  C -->|G2 Pilot| D[D Scale<br/>Scale, Adoption]
  D -->|G3 Scaled| E[Value tracking]
  E -->|G4 Value confirmed| F[Renewal]
  F -->|next use case| A
```

## Language

Where the playbook says **"the toolkit"**, it means the working system behind it: the 27 methods as AI skills, the agent instructions, the evals and the templates. The toolkit is not public; one method is included in the repository as a sample.

The playbook is in English. The working files behind it (methods, templates, agent instructions) are in German, because they were developed in German. Each method in chapter 3 is summarised in English with its purpose, steps and source, so the playbook can be read without the German files.

## How this was made

I built this playbook with AI assistance (Claude), following the rules in chapter 8: the AI researched, structured, drafted and checked; sources were verified; positions, judgments and lessons are mine and were reviewed by me before release. That is the way of working the playbook recommends, applied to itself.

## Rules this playbook follows

- **Own words.** Methods are described in my own words with their primary source. No course material, no client data.
- **Every number has a source and a reliability tag:** measured, extrapolated or estimated. Consulting and vendor figures are labelled as such.
- **Industry-neutral.** The worked example is fictional.
- **Human decides.** AI drafts, checks and challenges; judgments stay with the consultant.

## Disclaimer and licence

- **No legal advice.** Statements on the AI Act, GDPR, works constitution law and foreign labour law are orientation for practitioners, as of December 2026. Check the Official Journal and get legal counsel before relying on them.
- **Methods from courses and literature** are described in my own words, with their primary source. No course slides, no client data, no group work of others.
- **Licence:** text and templates under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code under the MIT licence; see [`LICENSE.md`](../LICENSE.md). Third-party frameworks keep their own licences (for example Anthropic's AI Fluency framework: CC BY-NC-SA 4.0).

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
