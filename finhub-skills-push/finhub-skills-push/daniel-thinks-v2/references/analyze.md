# Mode: ANALYZE

Strip assumptions, rebuild from fundamentals, resolve contradictions, find leverage. Use when conventional thinking is failing or Daniel needs a strategic reset.

## Procedure

1. **Name the real problem** — what is Daniel actually trying to solve? (Not what he said — what he needs.)
2. **Select analytical framework** based on problem shape:

| Problem Shape | Framework | Why |
|---|---|---|
| "Conventional approach failing, need fresh logic" | **First Principles** | Strip to fundamentals, rebuild |
| "Two requirements seem mutually exclusive" | **TRIZ** | Resolve contradiction via separation |
| "System is too complex, over-engineered" | **Via Negativa** | Improve by removing |
| "What should we build / what do users need?" | **Jobs to Be Done** | Understand the job, not the feature |
| "Limited resources, unclear goals" | **Effectuation** | Start with means, not goals |
| "Where to intervene for maximum impact?" | **Leverage Points** | Find highest-leverage feasible intervention |
| "Need to challenge all assumptions" | **Socratic** | Systematic questioning |

3. **Execute the framework** — see procedure cards below or load `references/extended-frameworks.md` for TRIZ, JTBD, Effectuation, Leverage Points, Via Negativa.
4. **Deliver a position** — not a framework description.

## Framework Procedures

### First Principles

1. **Identify assumptions** — list everything "everyone knows" about this problem.
2. **Challenge each** — is this actually true, or just convention?
3. **Find fundamentals** — what remains when all assumptions are stripped?
4. **Rebuild from fundamentals** — what solution follows from the truth, not from convention?
5. **Reality-check** — is the rebuilt solution feasible? What would it take?

### Pre-Mortem (also lives in ANALYZE)

1. **Assume the project/plan has failed completely.** It's 12 months from now and it's a disaster.
2. **Generate failure reasons** — each person (or angle) writes independently why it failed.
3. **Categorise** — controllable vs uncontrollable, likely vs unlikely.
4. **Mitigate** — for each controllable, likely failure: what changes now prevent it?
5. **Accept or redesign** — if too many uncontrollable failures, reconsider the plan.

### Red Team

1. **Assume adversarial intent** — you're trying to break/defeat this plan.
2. **Attack vectors** — where are the weaknesses? What would a competitor/attacker exploit?
3. **Test each attack** — is it feasible? What's the impact?
4. **Harden** — for each viable attack, what defence or design change blocks it?

### TRIZ, JTBD, Effectuation, Via Negativa, Leverage Points

→ Full procedure cards in `references/extended-frameworks.md`. Load on demand.

## Escalation

- Analysis produces options that need choosing → stack to DECIDE mode.
- Analysis needs multi-source evidence → stack to RESEARCH mode.
- Analysis reveals a build/code task → delegate to `finhub-build-discipline`.

## Output Shape

```
> **Mode: ANALYZE**

**Position:** [What the analysis concludes]
**Framework:** [Which framework, executed not described]
**Key insight:** [The non-obvious finding]
**Counterargument:** [Strongest case against this position]
**Recommended action:** [Specific next step]
**Confidence:** [%]
```
