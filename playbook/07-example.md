# 7 Worked example: Hyphenwerk GmbH

> **Fictional.** Hyphenwerk is an invented company in the mycelium food-tech segment. People and figures are invented to show the method end to end; any resemblance to real companies is coincidental. All figures are illustrative.

## The company

| | |
|---|---|
| Business | produces mycelium protein by fermentation and sells it as a B2B ingredient to food manufacturers (meat alternatives, bakery, ready meals) |
| Sites | Hamburg (headquarters, R&D, fermentation plant, works council), Poznań (packing and sales office, no works council) |
| People | 190, of which 14 in quality and regulatory affairs and 22 in sales and key account management |
| Revenue | 38 million euros, gross margin 34 %, EBIT margin −2.1 % (previous year −5.8 %); the investors expect break-even within two years |
| Approval limits | managing director up to 60,000 euros; above that, the advisory board with the investors |
| History | a product information system (2023) was stopped after ten months: specification data stayed in spreadsheets, the regulatory team was not involved, nobody owned the data |

## Step 1 and 2: ambition and foundation

**Problem in three sentences.** Customers decide on a new ingredient only after their questions on specifications, allergens, certificates and Novel Food status are answered, and today that takes a median of 4.5 working days. Every year about 14 incidents occur in which a customer received an outdated or wrong specification (blocked batch, re-testing, credit note; about 9,000 euros each, estimated from the complaint log). The managing director wants a first AI result within six months that does not repeat the 2023 project and that the investors can see.

**Maturity (1 to 5):** strategy 3, technology 3, data 1, culture 3, processes 2, people 2. **Bottleneck: data.** Specification sheets exist in up to four versions, certificates expire without anyone noticing, and the knowledge on regulatory status sits with three experts. The fix is a role, not only a clean-up: a data steward in quality and regulatory affairs with planned time.

**Why the 2023 project failed (Kotter):** no coalition (regulatory team and works council not involved), obstacles not removed (data upkeep was an add-on to the day job), no short-term wins (ten months without a visible result). Threat for the new project: declaring victory too early in front of the investors.

**Foundation:** interim AI rule (no customer data or recipes in free tools, explained, no sanctions for past use); works council informed before any vendor is chosen; AI literacy plan for the 30 planned users, two hours each.

**Gate G0:** value target "fewer wrong specifications and faster complete answers", owner head of quality and regulatory affairs, sponsor managing director.

## Step 3 and 4: choose

Three candidates: specification and regulatory assistant, forecast of fermentation capacity, invoice matching. Chosen: **specification and regulatory assistant**, because it hits the value target directly, speeds up sales and builds the data foundation the other two need.

**Request volume:** about 3,600 customer requests a year (specifications, allergens, certificates such as organic, halal and kosher, shelf life, Novel Food status per product and market); about 55 minutes of research each.

**Data quality (measured on a sample of 150 specification sheets):** 31 % without a version date, 18 % of linked certificates expired or expiring within 90 days, 9 % with allergen statements that differ from the label file.

**Risk class:** minimal. Experts get suggestions with sources; nothing goes to customers automatically; no evaluation of individual employees. That last point is the line: with individual evaluation, the system would fall under Annex III area 4 and become high risk. Role: deployer. Allergen and Novel Food statements stay at level C for good (chapter 10).

**Business case over three years (first year at half effect):**

| Item | Amount |
|---|---|
| Licences, 30 seats × 28 euros × 36 months | 30,240 € |
| Set-up by a partner | 16,000 € |
| Data clean-up for one product line, 20 person-days | 9,600 € |
| Training, 30 seats × 2 hours | 2,880 € |
| Internal operation, 0.1 FTE IT, 3 years | 21,000 € |
| External regulatory review of the test set | 4,000 € |
| **Total cost of ownership** | **83,720 €** (year 1: 49,560 €) |

The case counts all 30 seats and their training from month 1, although the pilot starts with 6 people. That overstates the cost of the first stage on purpose.

| Scenario | Wrong-specification incidents per year | Incidents avoided per year | Avoided cost per year (9,000 € each) | Net over 3 years |
|---|---|---|---|---|
| Conservative | 14 → 11 | 3 | 27,000 € | −16,220 € |
| Expected | 14 → 7 | 7 | 63,000 € | +73,780 € |
| Good | 14 → 4 | 10 | 90,000 € | +141,280 € |

Freed capacity (25 minutes less research per request, 1,500 hours a year, about 78,000 euros) is shown separately and not counted as cash. Faster answers may win more orders; that effect is not counted either.

**Strict threshold for the conservative case:** gap 16,220 € / gross margin 34 % ≈ **47,700 € additional revenue over three years**, about 0.04 % of annual revenue per year.

**Gate G1:** the managing director approves the pilot up to gate G2 (year 1: 49,560 €, under his limit). The total of 83,720 € is disclosed to the advisory board before the pilot starts; the board decides on the remainder at G2, with measured results.

## Step 5 to 7: prove

**Pilot:** 6 people in Hamburg (regulatory affairs and inside sales), product line "mycelium protein powder", 16 weeks. First measurement in week 8.

**Vendor matrix:** EU-hosted assistant platform chosen over two others; knock-out criteria were EU processing, no training on customer data or recipes, read-only access, injection protection and a clean exit.

**People:**

| Group | Barrier point (ADKAR) | Countermeasure |
|---|---|---|
| Regulatory experts | Desire: fear of being liable for AI errors | allergen and Novel Food answers stay at level C with a named human sign-off; no evaluation of individuals |
| Key account managers | Knowledge | training on reading sources and on what the assistant may not answer |
| Poznań | Awareness | named contact in Poznań; the Hamburg team joins their weekly meeting |

**Persona challenge (excerpt, simulated):**
> *CFO:* "Freed hours are not saved money. What does year three cost if nobody is excited anymore?"
> *Answer:* strict threshold shown, running cost 17,080 € per year from year 2, stop criterion at week 16.
> *Approval today:* under conditions.

**KPIs:**

| Metric | Baseline | Target | Owner |
|---|---|---|---|
| Complete answer on first reply, pilot group | 76 % | 88 % | head of quality and regulatory affairs |
| Research time per request | 55 min | 30 min | head of quality and regulatory affairs |
| Answers with a source | measure in week 1 | 100 % | data steward |
| Wrong-specification incidents (rolling 12 months) | 14 | 7 | head of quality and regulatory affairs |
| Evaluations per person | 0 | 0 | works council, quarterly |

**Gate G2 (week 16):** complete answers on first reply 86 % in the pilot group, no incident with a wrong allergen or Novel Food statement. Decision: continue with adjustments (second product line, certificates linked to expiry dates first). Value confirmation stays with Finance at G4, after twelve months of incident data.

## The artifacts

What the work products look like when they are done well. All content is fictional.

### Decision memo (gate G1, one page)

| Block | Content |
|---|---|
| Recommendation | Approve the pilot of the specification and regulatory assistant up to gate G2: at most 49,560 € in year 1. The full investment of 83,720 € over three years is disclosed to the advisory board now and comes back to it for decision at G2, with measured results. |
| Three reasons | 1. Growth: customers decide only after complete answers, today after 4.5 working days. 2. Measurable lever: about 14 wrong-specification incidents a year at about 9,000 € each (estimated). 3. Low risk: minimal risk class, read-only access, allergen and Novel Food answers always signed off by an expert, no evaluation of individuals, stop criterion set. |
| Cost | 83,720 € over three years; running cost 17,080 € per year from year 2 |
| Who decides | Managing director for the first stage (limit 60,000 €); advisory board for the total |
| First step | 6 people, one product line, 16 weeks |
| Stop criterion | At week 16: complete answers on first reply below 80 % in the pilot group, or any wrong allergen or Novel Food statement that reached a customer. Threshold set by the head of quality and regulatory affairs. |
| What it does not solve | Other product lines; integration with the ERP and the laboratory system; Poznań before the rollout |

### Policy excerpt

| Rule | Enforcement |
|---|---|
| Only the approved assistant for specifications, recipes and customer data | sign-in with company account only; interim rule until go-live |
| Access only after the two-hour training | IT activates access when the training record exists |
| Allergen and Novel Food answers always at level C | category locked at C by the managing director |
| No evaluation of individual employees | switched off in the tool; works agreement; quarterly check by the works council |
| Review of this policy | yearly and with every new use case or tool change; owner: head of quality and regulatory affairs |

### KPI snapshot (week 8)

| Metric | Baseline | Week 8 | Target | Status |
|---|---|---|---|---|
| Complete answer on first reply, pilot group | 76 % | 83 % | 88 % | on track |
| Research time per request | 55 min | 38 min | 30 min | on track |
| Answers with a source | 70 % (week 1) | 93 % | 100 % | watch |
| Zero-edit rate, standard specification questions | n/a | 52 % | 70 % before level B | watch |
| Evaluations per person | 0 | 0 | 0 | ok |

### Autonomy matrix (week 16)

| Category | Share of requests | Level today | Target in 12 months | Permanently C? |
|---|---|---|---|---|
| Standard specification (nutrients, shelf life, origin) | 50 % | C | B | no |
| Certificate request (organic, halal, kosher) | 25 % | C | A (send the valid certificate from the system) | no |
| Allergens and Novel Food status | 15 % | C | C | yes |
| Deviation or complaint | 10 % | C | C | yes |

## What the example shows

- The bottleneck was data, so the first hire was a role, not a tool.
- The conservative case was negative, and saying so openly made approval easier.
- Co-determination was solved by design (no individual evaluation), not by negotiation at the end.
- Regulatory knowledge is the asset: the assistant makes it findable, the experts keep the signature.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
