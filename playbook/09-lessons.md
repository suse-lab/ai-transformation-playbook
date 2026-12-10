# 9 Lessons learned

These lessons come from building the system and from the first full case study, completed in December 2026, including the after action review of an investment proposal.

## The case study behind these lessons

So that "case study" is not left to the reader's imagination:

- **What it was:** a six-week case study inside a structured programme (neue fische, *Digital & AI Transformation Manager*), on a mid-sized company set by the course. I worked my own version of it from start to finish, with the Transformation OS described in chapter 5.
- **How far it went:** the methods of all four phases were applied, as planning work. The decision that was actually simulated is the investment decision at G1, in front of a practice board. Pilot, scaling and value confirmation (G2 to G4) were designed, not run.
- **What was produced:** maturity profile and bottleneck, use-case long list and prioritisation, data quality measured on a sample, AI Act risk classification with the deployer path, works council and policy track, pilot design with baseline and stop criterion, KPI framework, a TCO and ROI model as a script rather than a spreadsheet, a one-page decision memo, an investment memo taken through a simulated board, and an after action review of that round.
- **How it was checked:** every method ran the standard flow of chapter 5.3, including persona challenge and guardian review, with several review rounds by different models and a human decision on every finding.
- **What it is not:** a client mandate. No budget was spent, no users were onboarded, and no value was confirmed in a profit and loss account. Gates G2 to G4 need a running pilot and months of data.
- **Whose figures they are:** the case figures belong to the programme and stay there. The worked example in chapter 7 is a separate, fictional case built for this playbook.

What the case study proves is the method and the system around it, not a result in a business. The lessons below are what it cost me to learn.

| # | What happened | What I changed |
|---|---|---|
| 1 | A prompt test gave a misleading answer because one sentence in my own prompt could be read two ways. | Iterating usually means fixing my prompt, not the AI's answer. I re-run with the ambiguity removed and log both rounds. |
| 2 | The agent platform's chat was set to "auto", so two runs could have used different models. | Prompt comparisons always run in fresh chats with a fixed model, never inside an agent. |
| 3 | I asked for "more time" when the real ask was a decision. | Every request to a decision body names the decision, the amount, the body and the date. |
| 4 | A total investment above the approval limit would have pushed the pilot past the board date. | Stage-gate: approve the first stage under the limit, show the full investment openly. |
| 5 | A business case counted freed hours as savings. | Cash and capacity are shown separately; the strict threshold uses cash only. |
| 6 | Judgments were hard to tell apart from AI drafts under time pressure. | Every AI-filled field carries a marker until I have reviewed it. |
| 7 | Planned unit times were far too optimistic. | Plan one to two hours per unit; prioritise; bridge with marked drafts. |
| 8 | A data owner and a data steward were confused for the same role. | Owner decides the rules, steward owns quality and upkeep in the business, IT is custodian. |
| 9 | A visually polished infographic contained wrong article numbers and a misleading rule. | Good-looking output is not checked output; every legal reference is verified at the source. |
| 10 | A reviewer agent flagged that it could not tell whether judgments were mine. | Authorship is made visible in the files and in the commit history, not only claimed. |
| 11 | One AI review round was not enough: the most serious findings only came in the second and third round. | I plan several review rounds with different models, and a human decides on every finding: adopted, adjusted or rejected. |
| 12 | My own corrections created new contradictions, because an old figure survived in another file. | After every correction I check every place where the same number appears; an automated check flags outdated figures. |
| 13 | The third reviewer came from the same model family as the model that drafted. | I choose the reviewer's independence deliberately: drafting and checking are separate. |
| 14 | Facts about people (team members) copied from earlier drafts were wrong three times. | Facts about people are confirmed by the people, never copied forward. |
| 15 | The one-page proposal for the board kept growing with every review round. | New points go into the team version; the page for the decision body stays at one page. |

**What ties them together:** most errors were not the AI's errors but errors in how I instructed, checked and corrected. The system gets better when the checks are built in, not when I try harder.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
