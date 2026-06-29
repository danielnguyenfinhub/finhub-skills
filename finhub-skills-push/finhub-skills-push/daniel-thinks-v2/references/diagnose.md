# Mode: DIAGNOSE

Find root cause. Something is broken, recurring, or degrading — identify WHY.

## Procedure

1. **Symptom statement** — What exactly is happening? When did it start? What changed?
2. **Scope** — One component or cross-system? Intermittent or persistent? One environment or all?
3. **Select diagnostic framework** based on problem shape:

| Problem Shape | Framework | Why |
|---|---|---|
| "It broke after a change" | **5 Whys Plus** | Linear causal chain, recent trigger |
| "Multiple possible causes, unclear which" | **Scientific Method** | Hypothesis-differential: enumerate, rank, test cheapest |
| "Fails in one place but not another" | **Kepner-Tregoe** | IS/IS-NOT narrows cause via contrast |
| "System is slow, don't know where" | **Theory of Constraints** | Find the ONE bottleneck limiting throughput |
| "Fix one thing, breaks another" | **Systems Thinking** | Interconnected feedback loops |
| "Keeps recurring despite fixes" | **Archetypes** | Recognise the recurring system pattern |

4. **Execute the selected framework** (procedure cards below).
5. **Name the root cause** — specific, testable, actionable.
6. **Recommended fix** — what to change, in what order.
7. **Verify logic** — does the root cause explain ALL observed symptoms? If not, iterate.

## Framework Procedures

### 5 Whys Plus (with bias guards)

1. State the problem precisely.
2. Ask "Why?" — answer with evidence, not speculation.
3. Repeat up to 5 times. Stop when you reach a systemic cause (process, design, or incentive).
4. **Bias guards:**
   - Don't stop early because the answer is comfortable.
   - Don't blame people when the system permitted the failure.
   - Branch if there are genuinely two independent causes.
5. State the root cause and the fix that prevents recurrence.

### Scientific Method (Hypothesis-Differential)

1. Observe the symptom precisely — what, when, where, extent.
2. Enumerate 3–5 falsifiable hypotheses.
3. Rank by (likelihood × cheapness-to-check).
4. Design the cheapest discriminating observation — one that yields different results depending on which hypothesis is true.
5. Run it. Update the list. Repeat until root cause isolated.

**Discipline:** Never test a hypothesis that all candidates agree on — that test discriminates nothing.

### Kepner-Tregoe (IS / IS-NOT)

| Dimension | IS (affected) | IS-NOT (not affected) | Distinction |
|---|---|---|---|
| WHAT | What objects/systems show the problem? | Which similar ones don't? | What's unique to the affected? |
| WHERE | Where does it occur? | Where doesn't it? | What's different about those locations? |
| WHEN | When does it happen? | When doesn't it? | What changed at the boundary? |
| EXTENT | How much/many? | How much/many are unaffected? | What separates the two groups? |

The distinction column points to the cause. Test the most likely distinction first.

### Theory of Constraints (Diagnostic Lens)

1. Map the pipeline/system stages.
2. Measure capacity, utilisation, and queue time at each stage.
3. The stage with highest utilisation + longest queue = the constraint.
4. Exploit before elevating (get more from the constraint before investing).
5. See `references/extended-frameworks.md` for full TOC procedure.

### Systems Thinking (Diagnostic Lens)

1. Map the components and their connections.
2. Identify feedback loops — reinforcing (amplifying) and balancing (stabilising).
3. Look for delays — where does cause precede effect by enough time to confuse?
4. Check for emergent behaviour — the system doing something no single component does.
5. The root cause is often in the interaction, not in any single component.

## Escalation

- Root cause identified but fix is a decision between options → stack to DECIDE mode.
- Root cause is systemic/organisational → stack to ANALYZE mode (First Principles or Leverage Points).
- Need live data from Mercury/Gmail to verify → fetch first, then resume.

## Output Shape

```
> **Mode: DIAGNOSE**

**Root cause:** [One sentence — specific, testable]
**Evidence:** [What data supports this]
**Framework used:** [Which diagnostic framework and why]
**Fix:** [What to change, in what order]
**Verify by:** [How to confirm the fix worked]
**Confidence:** [%]
```
