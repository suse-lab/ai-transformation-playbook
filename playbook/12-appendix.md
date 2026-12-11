# 12 Appendix

## Sources

Retrieved or checked between October and December 2026. Figures from consultancies and vendors are their own statements.

**Transformation and value**
- MIT NANDA, *The GenAI Divide: State of AI in Business 2025*, July 2025 (report summary: https://www.computing.co.uk/news/2025/ai/mit-report-95pc-corporate-generative-ai-pilots-fail)
- Gartner press release, over 40 % of agentic AI projects cancelled by end of 2027, 25 June 2025: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- McKinsey, *The state of AI in 2026: On the road to ROI*, August 2026: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
- McKinsey, *Keeping transformations on target* (2017), stage gates L0 to L5 and value erosion: https://www.mckinsey.com/capabilities/rts/our-insights/keeping-transformations-on-target
- BCG, AI services and the 10-20-70 rule: https://www.bcg.com/capabilities/artificial-intelligence
- Strategy& (PwC), *The 2019 Chief Digital Officer Study*: https://www.strategyand.pwc.com/gx/en/insights/cdo.html; summary with the 54 and 160 new roles: https://www.pwc.com.au/insights/chief-digital-officer-study-2019-past-peak.html
- IBM Institute for Business Value, CEO study 2026, workforce AI use: https://www.ibm.com/think/news/workers-using-ai-2026-ceo-study
- Benchmark sources of consultancies and AI companies: [chapter 11](11-benchmark.md)
- Klarna CEO reversing course on AI in customer service, Entrepreneur, 9 May 2025: https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396

**Agentic systems**
- Anthropic, *Building effective agents*, 19 December 2024: https://www.anthropic.com/research/building-effective-agents
- Anthropic, *Equipping agents for the real world with Agent Skills*: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Anthropic, *Introducing the Model Context Protocol*, 25 November 2024: https://www.anthropic.com/news/model-context-protocol
- McKinsey, *One year of agentic AI: six lessons*: https://www.mckinsey.com/capabilities/quantumblack/our-insights/one-year-of-agentic-ai-six-lessons-from-the-people-doing-the-work
- OpenAI, *A practical guide to building agents*: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
- GitLab, *Handbook first*: https://handbook.gitlab.com/handbook/company/culture/all-remote/handbook-first/

**Regulation and standards**
- Regulation (EU) 2024/1689 (AI Act): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Digital Omnibus on AI, Regulation (EU) 2026/1744 (check dates in the Official Journal before quoting)
- GDPR, Regulation (EU) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Betriebsverfassungsgesetz: https://www.gesetze-im-internet.de/betrvg/
- ISO/IEC 42001:2023: https://www.iso.org/standard/81230.html · ISO/IEC 42005:2025
- NIST AI Risk Management Framework 1.0: https://www.nist.gov/itl/ai-risk-management-framework
- IIA Three Lines Model, 2020
- NIS2 implementation in Germany, in force 6 December 2025; BSIG Annex 2: https://www.gesetze-im-internet.de/bsig_2025/anlage_2.html

**Security**
- EchoLeak, CVE-2025-32711, SecurityWeek, 12 June 2025: https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/
- Copilot rollouts slowed by oversharing (Gartner survey), Computerworld, 27 September 2024: https://www.computerworld.com/article/3542000/microsoft-365-copilot-rollouts-slowed-by-data-security-roi-concerns.html
- Arup deepfake fraud, Fortune, 17 May 2024: https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/
- OWASP Top 10 for LLM Applications and for Agentic Applications: https://genai.owasp.org/

**Methods:** primary sources per method in [chapter 3](03-method-library.md).

**Vendor check example (chapter 4.5), pages read on 11 December 2026**
- amber, product page, security page and trust center: https://amber.de/ , https://amber.de/sicherheit/ , https://amber.de/trust-center
- ISO/IEC 27001 certificate RSMCERT.2025.26 and the vendor's EU AI Act overview, both linked in the trust center
- T-Systems, success story on amber Tech and T Cloud Public: https://www.t-systems.com/de/en/success-stories/cloud-and-infrastructure/llms-from-t-cloud-public
- NRW.BANK, press release with customer figure, 17 August 2026: https://www.nrwbank.de/de/info-und-service/presseinformationen/2026/260817_PI_amber-Tech.html
- StartupValley, interview with a founder of amber, 19 August 2026: https://startupvalley.news/de/amber-ki-unternehmen-unternehmenswissen/

## Glossary

| Term | Meaning |
|---|---|
| AI Transformation Office | central function that runs AI transformation with cadence, gates, value tracking and governance |
| Baseline | measured starting value before a change |
| Deployer / provider | AI Act roles: who uses a system under their authority / who develops it or places it on the market |
| Eval | a fixed set of test cases an AI agent or prompt must pass before it is used, and again after every change; the AI equivalent of a regression test |
| Eval pass rate | the share of those test cases a category currently passes |
| Data owner, steward, custodian | decides the rules / owns quality and upkeep / runs the technology |
| Gate | decision point with evidence: continue, adjust, stop |
| Guardian review | review of a result against a fixed rubric by a separate reviewer |
| Harness | the working environment that governs how an AI works: rules, skills, agents, checks |
| Mandate | one client engagement, with its own private repository |
| Persona challenge | simulated objections from affected roles, built only from case files |
| RAG | retrieval-augmented generation: the AI answers from retrieved documents |
| Skill | a method written as reusable instructions for an AI assistant |
| Strict threshold | additional revenue needed to close the cash gap, calculated without freed capacity |
| Zero-edit rate | the share of AI suggestions a reviewer approves without changing the content; the main evidence that a category has earned more autonomy |

## Templates

The gate checklists are in this folder: [`templates/gate-checklists.md`](templates/gate-checklists.md). All other templates (rules for a mandate repository, strategy in six phases, KPI catalogue, autonomy matrix, persona agent, audit trail, platform and automation blueprints) are part of the toolkit behind this playbook.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
