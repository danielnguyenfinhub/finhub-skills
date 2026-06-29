# Skill Chaining Reference — How to Chain to daniel-thinks-v2

## For Skill Authors

When your skill needs structured thinking at any step, chain to `daniel-thinks-v2` instead of writing your own analysis logic. This keeps thinking quality centralised and automatically benefits from upgrades.

## How to Add a Chain to Your Skill

Add this instruction block at the relevant step in your SKILL.md:

```markdown
### Step N — [Analysis/Decision/Triage]

→ CHAIN: daniel-thinks-v2 [MODE]
  Framing: "[Specific question for the thinking engine — not vague, not the whole problem]"
  Data: [What you've already fetched — Mercury opp, bank statements, client profile, etc.]
  Need back: [verdict | recommendation | risk-assessment | priority-ranking | position]

Continue with the returned position — format it for your skill's audience.
```

## Mode Selection Guide for Calling Skills

| Your skill needs to... | Chain to Mode | Key Framework |
|---|---|---|
| Find root cause / red flags | **DIAGNOSE** | 5 Whys, Scientific Method, K-T, TOC |
| Compare options and recommend one | **DECIDE** | Reversibility, Regret Min, Opportunity Cost |
| Assess from multiple angles | **RESEARCH** | Steel-man, MECE, Bayesian |
| Find the highest-leverage intervention | **ANALYZE** | First Principles, Leverage Points, TRIZ |
| Prioritise or triage a list | **TACTICAL** | Eisenhower, Pareto, OODA |
| Rank lenders or structure a deal | **BROKER** | Lender Selection Matrix, Deal Architecture |
| Understand a domain or concept | **LEARN** | Socratic, Progressive Disclosure |
| Apply a specific named model | **MODELS** | Any of the 39 frameworks by name |

## What You Get Back

Every chain returns daniel-thinks-v2's standard output:
- **Position** — the thinking engine's answer
- **Reasoning** — framework applied (executed, not described)
- **Counterargument** — strongest case against the position
- **Confidence** — probability range
- **Recommended action** — specific next step

Your skill takes this output and formats it for its own audience (client email, compliance report, submission notes, etc.).

## Example: finhub-lender-comparison Chaining to DECIDE

**Before (monolithic):**
```markdown
### Step 5 — Recommend Best Lender
Compare surplus, rate, turnaround, niche fit across all assessed lenders.
Weight by client priority. Recommend primary + fallback.
[50 lines of inline comparison logic...]
```

**After (chained):**
```markdown
### Step 5 — Recommend Best Lender

→ CHAIN: daniel-thinks-v2 DECIDE
  Framing: "Given these lender assessments [attach summary table], which lender 
  best fits this borrower? Weight by servicing surplus, rate, turnaround, niche fit."
  Data: [Lender assessment results from Steps 1-4]
  Need back: recommendation

Format the returned recommendation into the comparison table output.
```

**Result:** The comparison logic lives in one place (daniel-thinks-v2 DECIDE mode). If the decision framework improves — e.g., adding Cynefin pre-classification or new bias guards — finhub-lender-comparison gets the upgrade for free.

## Example: finhub-daily-brief Chaining to TACTICAL

```markdown
### Step 4 — What Matters Today

→ CHAIN: daniel-thinks-v2 TACTICAL
  Framing: "Eisenhower + Pareto: given today's calendar [attach], pipeline state 
  [attach active opps], and inbox flags [attach], what's the #1 thing Daniel 
  should do first?"
  Data: [Calendar events, Mercury pipeline, Gmail flags from Steps 1-3]
  Need back: priority-ranking

Insert the top action into the brief's "First Action" section.
```

## Anti-Patterns for Chaining

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Chaining for data retrieval | daniel-thinks-v2 doesn't fetch data — it thinks | Calling skill fetches data, chains for thinking |
| Chaining when the answer is obvious | Overhead for no value | If domain expertise gives a clear answer, skip the chain |
| Multiple chains in one step | Muddles the framing | One chain per step, complete before next |
| Vague framing ("analyze this") | Garbage in, garbage out | Specific question with attached data |
| Ignoring the returned counterargument | Loses the bias-engine value | Surface or address it in your output |
| Rewriting thinking logic that a chain would handle | Duplicates what daniel-thinks-v2 does better | Delete the inline logic, replace with chain instruction |

## Skills Prioritised for Chain Retrofit

These skills carry the most duplicated thinking logic and would benefit most from chaining:

| Priority | Skill | Current Duplication | Chain Target |
|---|---|---|---|
| 🔴 HIGH | finhub-lender-comparison | Full comparison + recommendation logic | DECIDE |
| 🔴 HIGH | finhub-submission-packager | Red flag analysis + lender fit logic | DIAGNOSE + BROKER |
| 🔴 HIGH | finhub-daily-brief | Priority triage logic | TACTICAL |
| 🟡 MED | finhub-follow-up-chaser | Client ranking logic | TACTICAL |
| 🟡 MED | finhub-meeting-prep | Client priority logic | BROKER |
| 🟡 MED | finhub-documents-auditor | Conduct pattern analysis | DIAGNOSE |
| 🟡 MED | finhub-contract-of-sale-review | Risk assessment logic | RESEARCH |
| 🟢 LOW | finhub-self-audit | Gap analysis logic | ANALYZE |
| 🟢 LOW | finhub-marketing-manager | Strategy selection logic | ANALYZE |
| 🟢 LOW | mutual-finhub-email-writer | Tone/strategy selection | TACTICAL |
