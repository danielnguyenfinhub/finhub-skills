# Example Outputs

## Example 1 — TOC diagnostic

> **Mode: DIAGNOSE**
> Frameworks: Theory of Constraints
> Pattern: none

### Position
The constraint is the reconciliation frequency, not the email sending or the tracker itself. The Cowork loop runs every 24 hours but drift accumulates in 4-hour windows — by the time reconciliation catches it, emails are already overdue.

### Reasoning
TOC Step 1 (Identify): Mapped the pipeline — webhook ingestion (capacity: real-time), tracker update (capacity: real-time), reconciliation (capacity: 1/day), email dispatch (capacity: unlimited). Reconciliation is at 100% utilisation of its single daily slot with the longest effective "queue time."

TOC Step 2 (Exploit): Run reconciliation every 4 hours instead of 24. No new infrastructure — just a schedule change.

### Counterargument
The real constraint might be webhook reliability (missed events), not reconciliation frequency. If events aren't arriving, faster reconciliation just confirms the same stale state.

### Recommended Action
Change Cowork reconciliation schedule from daily to 4-hourly. Monitor for 1 week. If emails are still late, instrument webhook delivery to confirm event arrival.

### Confidence
75-85% that reconciliation frequency is the binding constraint.

---

## Example 3 — Cynefin + DECIDE

> **Mode: DECIDE**
> Frameworks: Cynefin → Reversibility → Regret Minimisation
> Pattern: Sequential

### Position
This is a Complicated problem (not Complex) — the cause-effect is knowable with analysis, and the migration path is documented. It's also a Type 1 decision (hard to reverse once committed). Run the analysis, don't experiment blindly, but don't over-plan either.

### Reasoning
Cynefin classification: Can experts predict the outcome? Yes — Anthropic's migration docs exist, Railway architecture is known, the delta is measurable. This is Complicated, not Complex. Approach: Sense → Analyse → Respond.

Reversibility: High switching cost once migrated (new auth model, different deployment, agent architecture changes). Type 1 — optimise the decision, don't satisfice.

Regret Min: In 2 years, will Daniel regret staying on Railway (missing managed agent capabilities) or migrating (if the platform is immature)? The platform risk is the key variable.

### Recommended Action
Run a 2-week parallel test: deploy one non-critical agent on Managed Agents while keeping Railway live. Measure reliability, latency, cost. Decide based on data, not speculation.

### Confidence
70-80% that Complicated is the correct classification. 60-70% that parallel test is the right approach (could be overkill if the platform is clearly ready).
