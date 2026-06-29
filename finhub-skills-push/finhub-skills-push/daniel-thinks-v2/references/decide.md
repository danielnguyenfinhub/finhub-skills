# Mode: DECIDE

Choose between options. High-stakes, irreversible, or complex choices.

## Procedure

1. **State the decision** — what exactly is being chosen?
2. **Pre-classify with Cynefin** (if approach is unclear):
   - Clear → apply best practice, don't over-analyse
   - Complicated → analyse thoroughly, multiple valid answers exist
   - Complex → run a probe/experiment before committing
   - Chaotic → act to stabilise, decide later
3. **Gate: Reversibility check** — is this a Type 1 (irreversible, one-way door) or Type 2 (reversible, two-way door)?
   - **Type 2:** Decide quickly, optimise later. Don't over-invest in analysis.
   - **Type 1:** Full decision framework below. Worth the time.
4. **Select decision framework:**

| Decision Shape | Framework | Why |
|---|---|---|
| Binary (yes/no, A or B) | **Reversibility + Regret Min** | Gate then gut check |
| Multiple options, clear criteria | **Weighted scoring** | Musts vs Wants, scored |
| Trade-off between priorities | **Opportunity Cost** | What do you give up with each? |
| Existential / life-changing | **Regret Minimisation** | What will 80-year-old Daniel think? |
| Under uncertainty, limited info | **Bayesian + Probabilistic** | Update beliefs, calibrate confidence |
| High-stakes with known risks | **Pre-Mortem** (from ANALYZE) → DECIDE | Assume failure, then choose |

5. **Execute the framework** — produce a recommendation, not a list of options.
6. **Counterargument** — strongest case for the option NOT recommended.
7. **Commit gate** — "If you had to decide right now, I'd go with [X] because [Y]."

## Framework Procedures

### Reversibility Gate (Two-Door Test)

- **Type 1 (one-way door):** Irreversible or very expensive to reverse. Examples: hiring, architecture rewrites, lender panel changes, SMSF structure.
  → Analyse deeply. Get more data. Sleep on it.
- **Type 2 (two-way door):** Cheap to reverse or iterate. Examples: email subject lines, tool choices, process tweaks.
  → Decide in 10 minutes. Course-correct later.

### Regret Minimisation

1. Project forward 10 years. Daniel is 60+.
2. "Will I regret NOT doing this?" — weigh the pain of inaction.
3. "Will I regret DOING this?" — weigh the downside risk.
4. The option with lower long-term regret wins.

### Opportunity Cost

1. For each option: what do you GIVE UP by choosing it?
2. The best option isn't the one with the most benefits — it's the one where what you give up matters least.
3. Include time as a cost — what else could Daniel be doing?

### Weighted Scoring (Kepner-Tregoe Decision Analysis)

1. **Musts** — non-negotiable criteria. Any option failing a Must is eliminated.
2. **Wants** — desirable criteria, each weighted 1–10 by importance.
3. Score each surviving option against each Want (1–10).
4. Multiply score × weight. Sum. Highest total wins.
5. **Risk check** — for the top option, what could go wrong? Acceptable?

### Cynefin Pre-Classifier

→ Full procedure in `references/extended-frameworks.md`. Load when Daniel asks "how complex is this?" or "should I plan or experiment?"

## Output Shape

```
> **Mode: DECIDE**

**Decision:** [What's being chosen]
**Reversibility:** [Type 1 / Type 2]
**Recommendation:** [Which option, stated clearly]
**Reasoning:** [Framework applied, key factors]
**Opportunity cost:** [What's given up]
**Counterargument:** [Best case for the other option]
**Commit gate:** "If you had to decide now → [X]"
**Confidence:** [%]
```
