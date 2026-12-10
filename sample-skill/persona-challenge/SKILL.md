---
name: persona-challenge
description: Persona challenge (red teaming with synthetic personas). Let the people affected attack every interim result before the decision gate.
---

# Persona challenge

> **One method as a sample.** The working system behind this playbook holds 27 methods in this format (in German), together with agent instructions, evals and templates. It is not part of this public repository.

**Use:** before every decision gate, let two or three affected roles attack the interim result.
**Source:** pre-mortem after Klein, Harvard Business Review 85(9), September 2007; synthetic personas ("silicon sampling").

## Inputs

- the interim result (decision memo, business case, plan)
- persona files built only from facts about the client: background, what the person says, what they mean, what would change their mind

## Steps

1. Choose two or three personas who are actually affected, and say why.
2. Ask the pre-mortem question: "It is one year later and this has failed. Why?"
3. Each persona answers in a fixed five-point format: first impression, pre-mortem (the most likely reason it failed), strongest objection with a reference to the result, what would change my mind, approval today (yes, under conditions, no).
4. For each objection decide: does it hold, how would we notice, what do I change.
5. Make the change visible in the result.

## Output

| Persona | Objection | My adjustment |
|---|---|---|

Every output ends with the sections "Persona objections", "Assumptions" and "Open questions".

## Review rubric (guardian review)

- [ ] Every objection has its own adjustment
- [ ] The personas are the people actually affected
- [ ] Synthetic conversations are labelled as such
- [ ] Every number carries its origin and reliability (measured, extrapolated, estimated)
- [ ] Judgments come from the consultant, not from the AI

## Trap

Collecting objections and changing nothing.

## Standard flow (applies to every method behind this playbook)

0. Process before automation: is the workflow clear enough to support?
1. Load only the client files this method needs.
2. The consultant writes an independent first judgment before the AI delivers anything.
3. AI finding with origin per statement: fact with reference, interpretation, hypothesis, gap.
4. Gate 1, human in the loop: is the direction right?
5. Red teaming with two or three personas (this skill).
6. Guardian review against the rubric (pass from 8.5 of 10, at most two rounds).
7. Gate 2, human in command: decision with own reasoning; objections and adjustments visible.
8. Audit trail: entry, check script, commit by the consultant.
9. The report is rebuilt from data.
10. After action review: what I keep, what I change.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
