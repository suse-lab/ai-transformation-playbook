# 4 Governance for the Mittelstand

Governance in a mid-sized company has to work without a Chief AI Officer, with a small IT team and with a works council that has real rights. The answer is a few clear roles, rules with an enforcement path, and governance steps built into the process.

## 4.1 Roles

| Role | Does | Typical holder in a mid-sized company |
|---|---|---|
| Sponsor | owns the value target and the risk; decides at gates | managing director |
| AI Transformation Lead | runs the office: cadence, gates, portfolio, enablement | internal lead or fractional consultant |
| AI product owner (per use case) | owns adoption and value of one use case | head of the business unit using it |
| Data owner | decides the rules for a data source | head of the function that creates the data |
| Data steward | owns quality and upkeep of the data, with planned time | experienced person in the business, not IT |
| Data custodian | runs the technology | IT |
| AI compliance | keeps the policy, the register and the duties current | often combined with data protection or quality management; must be named |
| Data protection officer | advises on GDPR, data protection impact assessment | often external |
| Works council | co-determination on monitoring and selection rules | elected body |
| Champions | peer support, feedback, first users | respected users with protected time |

Separation of duties: whoever introduces a system does not sign off its audit.

### Roles by company size

The roles above are functions, not positions. How they are bundled depends on size (recommendation, to be adapted):

| Size | Bundling that works | Watch out |
|---|---|---|
| up to about 50 people | managing director is sponsor and AI product owner; AI Transformation Lead is fractional and external; AI compliance sits with the external data protection officer | no works council: name a contact for employees anyway |
| about 250 people | sponsor is the managing director; the lead is internal part-time or fractional; AI product owner per business unit; compliance combined with quality management or data protection | data steward needs planned time, otherwise data upkeep becomes an add-on again |
| about 1,000 people | dedicated AI Transformation Lead or Head of AI; a small AI board (business, IT, compliance, works council as guest); data stewards per domain | separation of duties: the office that introduces systems does not audit them |

### RACI over the life cycle

R = does the work, A = accountable (one per row), C = consulted, I = informed.

| Phase | Sponsor | AI Transformation Lead | AI product owner | Data steward | IT | AI compliance | Works council |
|---|---|---|---|---|---|---|---|
| Idea and case (G0, G1) | A | R | C | C | C | C | I |
| Risk class and role | I | R | C | I | C | A | I |
| Works agreement | A | C | C | I | C | C | R (co-decides) |
| Pilot (G2) | A | R | R | R | C | C | I |
| Go-live and operation (G3) | I | C | A | R | R | C | I |
| Autonomy changes | I | C | A | C | C | C | I (before, § 90) |
| Incident | I | C | A | C | R | R | I |
| Value confirmation (G4) | A | R | C | I | I | I | I |
| Retirement | A | C | R | C | R | C | I |

## 4.2 Co-determination (Germany)

In Germany, an AI tool that can record or evaluate how employees use it usually triggers co-determination under **§ 87 (1) no. 6 BetrVG** (technical devices suited to monitor behaviour or performance). Further relevant sections: § 80 (information, and since 2021 the works council may call in an expert on AI), § 90 (informing and consulting on new technology), § 95 (selection guidelines, for example in HR).

What works:
1. **Involve the works council before the vendor is chosen**, not after.
2. **Exclude performance and behaviour monitoring in writing.** Evaluate usage only at team level.
3. **Prefer a framework agreement on IT and AI** over one agreement per tool.
4. **Make the pilot useful for the workforce**, not only for management.

Subsidiaries abroad follow their own labour law. Typical cases in the Mittelstand, as a starting point for local advice, not as advice:

| Country | What to check |
|---|---|
| Austria | works council rights under the Arbeitsverfassungsgesetz; control measures that touch human dignity need a works agreement |
| Netherlands | the works council (ondernemingsraad) has a consent right on systems that can monitor staff (Art. 27 WOR) |
| Czech Republic | the Labour Code limits monitoring of employees and requires informing them directly about scope and method |
| Poland | no German-style co-determination; monitoring rules in the Labour Code and information duties towards employees and, where present, trade unions |

Sites without a works council still need a named contact for employees.

### Outline of a framework works agreement on AI

One agreement for all AI systems, with a short annex per system, saves a negotiation per tool. A typical outline (to be drafted with legal counsel):

1. Scope: which companies, sites and systems; definition of an AI system
2. Purpose: permitted uses, and uses that are excluded
3. No performance or behaviour monitoring of individuals; evaluation at team level only
4. Data: which data is processed, retention, access
5. Introducing a new system: procedure, register entry, annex per system, timelines for the works council
6. Training and AI literacy: offer, time, no disadvantage for learning
7. Human oversight: who approves what; informing the works council before an autonomy level changes
8. Employees' rights: information, a contact person, how errors of the system are handled
9. Works council rights: expert under § 80 (3), a joint review committee, regular reports
10. Term, review date and termination

The intent matters for the AI Act as well: an assistant that is used to evaluate individual employees moves into Annex III area 4 (employment) and becomes high risk. The intended purpose and the "no individual evaluation" rule belong in the policy and in the works agreement.

## 4.3 EU AI Act: what a deployer must do, and when

Most mid-sized companies are **deployers** (Art. 3 no. 4): they use a finished system for its intended purpose. Building or substantially modifying a system, or putting your own name on it, can make you a **provider** with much heavier duties.

| Duty | Applies from | Notes |
|---|---|---|
| Prohibited practices (Art. 5) | 2 February 2025 | for example emotion recognition at the workplace and in education |
| AI literacy (Art. 4) | 2 February 2025 | weakened by the Digital Omnibus (Regulation (EU) 2026/1744, in force since 27 July 2026): deployers must take measures to support AI literacy instead of ensuring a sufficient level; the duty remains |
| Two new prohibitions (Art. 5 (1) ba and bb, added by the Omnibus) | 2 December 2026 | AI-generated non-consensual intimate imagery and child sexual abuse material |
| Transparency (Art. 50) | 2 August 2026 | Two duties, kept apart. **Art. 50 (1):** people must be able to tell that they are dealing with an AI system, unless that is obvious from the situation; this covers an internal assistant as soon as employees use it. **Art. 50 (2) and (4):** generated or manipulated content must be marked, and AI-generated text published to inform the public must be disclosed; for the marking duty in Art. 50 (2), systems already on the market before 2 August 2026 had until 2 December 2026 (Omnibus). An answer that an expert reviews and signs before it leaves the company is that expert's answer, so the marking duty does not attach to it; the duty to say that the assistant is an AI system stands either way. |
| High-risk duties for Annex III systems | 2 December 2027 (after the Omnibus) | deployer duties under Art. 26: use as instructed, human oversight, monitoring, logs, informing workers' representatives |
| High-risk duties for Annex I systems | 2 August 2028 (after the Omnibus) | AI as a safety component of regulated products. For AI in machinery, one law-firm source (July 2026) reads the Omnibus as moving this to delegated acts; check against the regulation text before relying on the date. |

Dates checked on 10 December 2026 against the Digital Omnibus on AI (Regulation (EU) 2026/1744, published in the Official Journal on 24 July 2026, in force since 27 July 2026), except the Annex I date for machinery (see table). The Omnibus also extends some relief for SMEs to small mid-cap companies, which matters for many Mittelstand firms; check whether your client qualifies. Enforcement of Art. 4 by national authorities is still open.

**Deployer or provider? (Art. 25)**

1. Did you develop the system, or have it developed, and put it on the market or into service under your own name? → **provider**.
2. Is it a high-risk system and you put your name or trademark on it? → **provider** (Art. 25 (1) a).
3. Did you make a substantial modification to a high-risk system? → **provider** (Art. 25 (1) b).
4. Did you change the intended purpose of a system so that it becomes high-risk (for example using a general assistant to rank job applicants)? → **provider** (Art. 25 (1) c).
5. None of these → **deployer**: Art. 26 for high-risk systems, Art. 4 and Art. 50 in any case.

Configuring an assistant with your own documents (retrieval) does not by itself make you a provider. Fine-tuning a model, or how far prompts change the purpose, are open questions: write down the reasoning and ask legal counsel.

**Keep duty and standard apart.** For a minimal-risk system, logging every suggestion, 100 % human approval or a fairness metric are voluntary standards, not legal duties. Label them as such, so nobody mistakes a good practice for an obligation, or the other way round.

## 4.4 Data protection (GDPR)

- Processing agreement with the vendor (Art. 28), record of processing (Art. 30), data protection impact assessment where required (Art. 35).
- Personal data in historic emails or tickets is removed or masked before indexing.
- Retention periods for logs are set with the data protection officer, not guessed.
- Rule for real mandates: interviewees and staff appear under pseudonyms (P1, P2) in working documents.

## 4.5 Security

The AI Transformation Lead bridges; she does not operate security. Her job is to make sure security requirements enter the use case, the architecture decision and the vendor matrix, and that a named owner decides. If there is no CISO, she names the gap instead of filling it.

Core risks for an assistant that reads company documents:
- **Prompt injection:** external text (customer emails, web pages, supplier documents) is untrusted input. EchoLeak (CVE-2025-32711, June 2025) showed that one crafted email could make Microsoft 365 Copilot leak data without a click; Microsoft fixed it server-side.
- **Oversharing:** an assistant finds everything it may read. In a Gartner survey (2024), 40 % of IT leaders had delayed their Copilot rollout by three months or more because of oversharing concerns.
- **Supply chain:** connectors and plug-ins are code from third parties; only approved integrations.
- **Social engineering:** deepfake calls are real (Arup, 2024: about 25 million US dollars transferred after a video call with faked executives). Call-back rules belong in AI awareness training.

Minimum measures for a pilot: data classified and cleaned; permissions checked before indexing; the assistant may only read; no active links or images in answers; SSO with multi-factor sign-in; vendor security questions (certifications, data residency, no training on customer data, injection protection, patch process, logs, exit and deletion); a short red-team test before rollout; the AI platform added to the incident and backup plan; a security gate before each phase.

### Reading a vendor's security page: a worked check

Vendor pages answer the security questions in headlines; the vendor matrix needs the evidence behind them. One check, done on 11 December 2026 on the public pages of amber (amber Tech GmbH, Aachen), a German AI platform for company knowledge. It is an example of the method, not a rating of the vendor.

| Claim on the page | What the sources show | Question for the matrix |
|---|---|---|
| Hosted in Germany and the EU | The security page names T Cloud data centres in Germany and the EU; the cloud provider's own case study confirms the platform, not the location | Which region, and is it fixed in the contract? |
| "ISO 27001 certified" | Holds up. The certificate is linked in the trust center: ISO/IEC 27001:2022, issued by RSM Certification GmbH, valid until 24 September 2028. Its scope names AI-based search technologies with hosting and support | Does the scope cover the functions we will use (agents, actions), not only search? |
| SOC 2 | The vendor says it itself: aligned, not certified | Do our own customers ask for an attestation? |
| EU AI Act "compliant" | A self-assessment: the vendor's overview classes the product as limited risk; no third-party assessment; it names neither the vendor's role nor the customer's duties | Which duties does the vendor carry as provider, and which stay with us as deployer (4.3)? |
| Access rights of the source systems are respected | Stated by the vendor; not verifiable from outside | A test with two users of different rights before indexing |
| "120+ integrations" and "over 70 data sources" on one page; "1,000+" business customers on the site, "more than 400" in the investor's press release of 17 August 2026 | Figures differ by page and by date | The cut-off date and the definition behind every figure |

A headline is a claim, the certificate with its scope is the evidence, and a figure without a date is neither. Here the strongest claim held up one click deeper, and the check still left five questions that no page answers.

**Measures mapped to the OWASP Top 10 for LLM applications (2025):**

| OWASP risk | Measure in the pilot |
|---|---|
| LLM01 Prompt injection | external text treated as untrusted; red-team test before rollout |
| LLM02 Sensitive information disclosure | data classified and cleaned; personal data removed from sources |
| LLM03 Supply chain | only approved connectors and plug-ins; vendor security questions |
| LLM05 Improper output handling | no active links or images in answers |
| LLM06 Excessive agency | read-only access; autonomy levels per category (chapter 10) |
| LLM08 Vector and embedding weaknesses | permissions checked before indexing; index respects access rights |
| LLM09 Misinformation | answers with sources; evals; human approval at levels B and C |
| LLM10 Unbounded consumption | cost limits and monitoring per user and month |

LLM04 (data and model poisoning) and LLM07 (system prompt leakage) sit mainly with the vendor when a finished platform is used; they are covered by the vendor security questions, not by a control of the deployer.

Google's Secure AI Framework (SAIF) gives the organisational frame around these controls (chapter 11).

**NIS2:** in Germany in force since 6 December 2025. Production, processing and distribution of food is a listed sector (Directive (EU) 2022/2555, Annex II; BSIG Annex 2). Food businesses in wholesale distribution and industrial production and processing above the size thresholds (roughly from 50 employees or more than 10 million euros turnover) can be "important entities" with registration, risk-management and reporting duties. Companies outside the scope may still be affected through customers who are covered. Check case by case.

## 4.6 Audit readiness and ISO/IEC 42001

- **Register:** every AI system with purpose, owner, risk class, role, data sources and date of last review.
- **Evidence:** training records, approvals, logs where required, vendor contracts, impact assessments.
- **Lines of defence:** the business owns the risk, compliance checks, audit assures (IIA Three Lines Model).
- **ISO/IEC 42001:** no obligation for a mid-sized company, but a useful structure for the management system; ISO/IEC 42005 for impact assessments.

## 4.7 Policy that people follow

A policy without enforcement is a wish. For every rule, write down who enforces it and how:

| Rule | Enforcement path |
|---|---|
| Only the approved tool for company data | access via company sign-in only; interim rule until the tool is available, explained, not punished |
| Access only after training | IT activates access when the training record exists |
| A human approves every answer to customers | the tool cannot send; approval is part of the workflow |
| No individual performance evaluation | switched off in the tool, written into the works agreement, checked quarterly |
| Policy review | yearly and with every new use case or tool change; owner named |

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
