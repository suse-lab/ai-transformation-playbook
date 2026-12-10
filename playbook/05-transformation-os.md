# 5 The Transformation OS

The Transformation OS is the agentic system I built to run mandates with. So far it has carried one full case study (chapter 9). It is deliberately simple: a set of folders, an AI coding assistant working inside them, a few agents with clear jobs, and a human who decides.

## 5.1 Centaur, not autopilot

In 1998, a year after losing to Deep Blue, Garry Kasparov started "advanced chess": a human and a computer playing as one team. The computer calculates, the human decides. That is the model here. Good results depend less on clever prompts than on three layers:

| Layer | Controls | In the OS |
|---|---|---|
| Prompt | the single request | short task statements; ACTION+ for prompt comparisons |
| Context | what the AI can see | case files, earlier results and decisions in the mandate repository |
| Harness | how the AI must work | rules in `AGENTS.md`, one skill per method, agent files, evals, check script |

Every result becomes context for the next step: what was decided in week 1 is read by the assistant in week 6.

## 5.2 Six layers of the system

| Layer | What | Where | Rule |
|---|---|---|---|
| 0 Source of truth | facts, assumptions, decisions, results | the mandate repository | what counts is in the repo; everything else is a draft |
| 1 Methods | one skill per method | framework repository | industry-neutral, no client data |
| 2 Roles | agents with a job description and test cases | framework repository; run in an EU-hosted agent platform | an agent is ready only after passing its evals |
| 3 Workflows | one standard flow, parameterised per method | agent platform workflows and an automation tool | play it by hand first, automate second |
| 4 Living document | data (YAML) and templates build the report | build script in the mandate repository | the PDF is never edited by hand |
| 5 Governance of the system itself | source tags, marked AI drafts, check script, logs | repository and run history | my system follows the rules I recommend |

## 5.3 The standard flow for every method

1. **Guiding question and sources:** the question the decision body needs answered, and which files hold the facts.
2. **First judgment (human):** in my own words, before any AI input.
3. **First finding (analyst agent):** every statement tagged [case], [assumption], [research] or (?). Legwork (collecting facts, quotes, pre-filling tables) may be done by AI.
4. **Gate 1 (human):** is the direction right?
5. **Synthesis (human):** weighing, grouping and finding non-obvious connections stays human; AI synthesis tends to the obvious.
6. **Challenge (personas):** two or three personas from the case answer in parallel, in a fixed format.
7. **Guardian review:** scored against the method's rubric; at most two rounds.
8. **Gate 2 (human):** decision and reasons in my own words, including what we deliberately do not do.
9. **Record:** the coding assistant writes the result into the weekly file, runs the check script and commits; I push.
10. **Update status:** dashboard; the automation reacts to the push.
11. **Hand-over:** at the end of a phase, a hand-over document: every recommendation with its evidence, decisions without evidence flagged, open points collected.

## 5.4 Agents

| Agent | Job | Delivers |
|---|---|---|
| Analyst | first finding for a method from the case files | finding with a source tag per statement |
| Risk classifier | AI Act class, path and duties | class, reasons, open legal questions |
| Guardian (reviewer) | review against the rubric | criterion, met, location, defect; score out of 10; decision |
| Comparer | compare versions (own, team, earlier) | agreements, differences, what to adopt |
| Personas (per mandate) | objections from the view of real roles in the case | five points: impression, pre-mortem, strongest objection, what would change my mind, approval today |

Each agent has a job description with five parts: role, organisation, tasks, skills and limits, important notes. Each agent passes three test cases before use: a normal case, a case with missing data, and a trap (for example an invented number in the input, or an instruction hidden in the text). The evals live in the toolkit.

## 5.5 One framework, many mandates

| Stays (framework repository) | Changes (one private repository per mandate) |
|---|---|
| playbook, skills, agent files, evals | case files, figures, people |
| `AGENTS.md` template, check scripts, report templates | personas built from the case |
| dashboard and strategy templates | results, decisions, assumptions |

**Starting a mandate**
1. The framework repository is a **template repository** on GitHub. A new mandate starts with "Use this template", as a **private** repository.
2. Copy the `AGENTS.md` template to the root and fill in the mandate; note the **framework version** the mandate runs on (see `VERSION`).
3. Add the case files to a context folder. Nothing from one mandate goes into another.
4. Build the personas from the case with the persona template.
5. Run the evals before real data is processed.

**Improving the framework without leaking client data**
1. At the end of each phase: a short retro in the mandate. What was missing in a skill, an agent or a template?
2. Each finding becomes an **issue** in the framework repository, written industry-neutral (issue template "Improvement from a mandate").
3. The change comes in as a **pull request** with an entry in `CHANGELOG.md` and a new version number.
4. The **leak check** (`tools/mandate_leak_check.py`) runs on every pull request and fails if names, companies or figures from a local deny list appear.
5. Running mandates take a new framework version only on purpose, never automatically. The mandate's `AGENTS.md` records which version it uses, so it stays traceable which method version advice was based on.

## 5.6 Tools

| Tool | Job | Not for |
|---|---|---|
| VS Code with an AI coding assistant | write into the repository, run analyses, check, commit | judgments |
| Git and GitHub | source of truth, versions, pull requests, build on push | client data in public repositories |
| EU-hosted agent platform | agents and workflows with approval nodes | source of truth |
| Automation tool in an EU data zone | reacts to pushes, calls agents via API, files results | committing to the repository; built-in AI features that process data outside the EU |
| Chat assistant in a project | understand, decide, design | storing deliverables |

Pitfalls from practice:
- Set the model in the agent platform explicitly. On "auto", two runs may use different models.
- Never compare prompts inside an agent: its system prompt mixes with yours.
- Prefer a plain HTTP call to the agent API over a limited ready-made connector.
- Keep it simple. Hooks, many parallel agents and heavy integrations only once the simple flow runs reliably by hand; every connection costs maintenance and tokens.
- Tools change fast. Maintain skills and agents like a product: run the evals before each new mandate.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
