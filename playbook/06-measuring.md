# 6 Measuring value

Value is claimed at the start and proven at the end. In between it has to survive Finance. This chapter covers what to measure, how to calculate honestly, and when value counts as confirmed.

## 6.1 The KPI pyramid

Measure bottom-up. A level only counts when the level below it holds.

| Level | Question | Example metrics |
|---|---|---|
| 5 Risk | Is it safe and compliant? | incident rate, share of answers with documented human approval, evaluations per person (target 0), open audit findings |
| 4 Business impact | Does it show in the P&L? | error cost avoided, additional revenue, margin effect |
| 3 Work impact | Does the work change? | handling time per case, share answered with a source, rework rate |
| 2 Usage | Do people use it? | active users per week, share of cases handled with the assistant, acceptance rate of suggestions |
| 1 Access | Can people use it? | trained and activated users, data sources connected |

Risk sits on top on purpose: quality and risk rank equal to cost. Licences are level 1, not level 2. In IBM's 2026 CEO study, chief executives reported that only about a quarter of their workforce uses AI regularly in their job ([IBM, 2026](https://www.ibm.com/think/news/workers-using-ai-2026-ceo-study)).

## 6.2 Rules for every metric

- **Baseline before the pilot**, measured for at least two weeks, not estimated.
- **Target, measurement path, owner, frequency.**
- **Reliability tag:** measured, extrapolated or estimated.
- **Team level only** for anything that could be read as individual performance.
- **One leading metric the business owner checks weekly**, one lagging metric Finance confirms.

## 6.3 Calculating honestly

**Three scenarios, not one number.** Conservative, expected, good. Each with the two assumptions that move the result most (for example the share of cases the AI can handle, and the minutes saved per case).

**Separate cash from capacity.** Freed hours are capacity, not savings, as long as nobody decides what they are used for. Only avoided cost (errors, external spend) and additional revenue are cash.

**Reverse calculation: the threshold.** When the revenue effect of a use case cannot be measured before the pilot, do not claim one. Calculate the threshold instead: how much additional revenue would close the gap?

```math
\text{required additional revenue} = \frac{\text{gap over the period}}{\text{gross margin}}
```

Show two thresholds:

| Threshold | Gap counts | Use |
|---|---|---|
| Mild | total cost minus avoided cost minus value of freed capacity | shows the target if capacity is put to productive use |
| Strict | total cost minus avoided cost only | shows the target in cash; the honest number for Finance |

Then compare the strict threshold with annual revenue. A threshold that looks large is often a fraction of a percent; showing it openly builds more trust than a confident revenue claim. Add a metric that measures progress toward the threshold during the pilot (for example: share of enquiries with purchase intent that become orders).

## 6.4 Value stage gates

| Stage | Evidence required | Who confirms |
|---|---|---|
| Idea | problem, volume, owner | AI Transformation Lead |
| Validated case | data measured, risk class, business case with range | management |
| Pilot | baseline and first measurement against target | business owner |
| Scaled | usage and work impact at full rollout | business owner |
| Value confirmed | business impact visible in the P&L | Finance |

Money is released stage by stage; the full investment is shown from the start. A stop at any gate is a result, not a failure, as long as it is decided on evidence.

## 6.5 Governance metrics

| Metric | Why |
|---|---|
| Human-agent ratio | how much work runs with or through agents; makes oversight load visible |
| Oversight coverage | share of outputs with documented human approval |
| Audit log coverage | share of outputs with a complete log, where logging is required or chosen |
| Incident rate | errors found by users or customers per 1,000 outputs, in one unit |
| Evaluations per person | must stay 0; any other value means reclassification |

Say for each whether it is a legal duty or a voluntary standard (chapter 4).

## 6.6 Rhythm

- **Weekly:** leading metric with the business owner.
- **Monthly:** KPI update and roadmap adjustment with the sponsor.
- **Quarterly:** portfolio review with Finance: continue, scale, stop, next use case.

---

© 2026 Sunarie Servais · *AI Transformation Office Playbook*, version 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
