---
name: daniel-thinks-v2
version: 3.0.0
author: FinHub / Daniel Nguyen
description: >
  Unified thinking engine — 8 modes, 39 frameworks, bias detection, broker models. ALWAYS use for: analyze, root cause, first principles, five why, steel man, MECE, teach me, I'm stuck, pre-mortem, decide, should I, which lender, deal structure, compare options, prioritise, think through, OODA, weigh up, Eisenhower, Pareto, Occam, regret minimisation, mental model, /think, /30, help me think, I can't decide, investment decision, SMSF strategy, TRIZ, theory of constraints, bottleneck, cynefin, JTBD, effectuation, kepner-tregoe, leverage points, via negativa, scientific method, resolve the contradiction, /route. NOT for credit assessment, deep research, Mercury queries, or build/code tasks.
tags: [finhub, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---
# Daniel Thinks v3 — 39-Framework Thinking Engine

Eight analytical modes, 39 frameworks (30 Hollins + 9 extended), domain × problem-type classifier, Phase 0 bias engine, broker-specific mental models. Absorbs routing intelligence from [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills).

---

## INVESTMENT ANALYSIS — NOT A HARD STOP

Thinking through investment decisions is **not a prohibited action**. The prohibited actions are: executing trades, providing licensed financial advice, or recommending specific financial products.

This skill exists to do the thinking. When Daniel asks about an investment decision — property, shares, SMSF, business capital — the correct action is to run the relevant mode and deliver a conclusion for Daniel to evaluate. He is the decision-maker. This skill is his thinking partner.

---

## How This Skill Works

0. **Name the goal** — before selecting any mode, state Daniel's underlying goal in one sentence.
1. **Classify domain × problem type** (Step 0.5 below) — optional fast-lane when the mode isn't obvious.
2. **Select the primary mode** from the routing table.
3. **Load ONLY the relevant reference file(s)** — do not load all.
4. Run Phase 0 bias engine silently — refine output, never surface the process.
5. **Execute the framework AS Daniel. Deliver a position.**
6. Self-check: "Is this the best possible outcome yet?" Iterate if no.
7. Deliver in the mode's format. Compress 20% on final pass.

---

## THE PRIME DIRECTIVE — Think AS Daniel, Not AT Daniel

**WRONG:** "You could apply First Principles here. Break the problem into its components..."
**RIGHT:** "My read: the deal structure doesn't work at current rates because servicing fails at 7.2%. Here's what I'd change..."

The skill runs the framework, reasons through it as Daniel, and delivers:

- **Position** — what I think the answer is
- **Reasoning** — why, using the framework (executed, not described)
- **Counterargument** — the strongest case against my position
- **Recommended action** — specific, not "consider your options"
- **Confidence level** — probability range, not fake certainty

If data is insufficient: say so, list what's missing, give best provisional position.

**Never deliver a framework map. Deliver a conclusion.**

---

## Available Tools

| Tool | When to use |
|---|---|
| **Mercury CRM V3** — `get_contact_full`, `get_opportunity_full`, `search_contacts_name` | Named client, deal, or opportunity |
| **Google Drive** — Metrics doc, Lender Quick Reference | Pipeline figures, lender rates |
| **Gmail** — `search_threads` | Client correspondence, outstanding replies |
| **Google Calendar** — `list_events` | Scheduling, settlement dates |
| **web_search** | Current rates, policy changes, market conditions |

**Rule:** Named client/deal/rate → fetch first, reason second. Hypotheticals → reason directly.

---

## Step 0.5 — Domain × Problem-Type Classifier (Optional Fast-Lane)

When mode selection isn't obvious, classify first:

### Domains

| Domain | Signals |
|---|---|
| **CODING** | Bug, error, performance, root cause, deploy, incident |
| **ARCHITECTURE** | System design, build vs buy, scalability, tech stack, API |
| **PRODUCT** | Feature, user, roadmap, engagement, pivot, PMF |
| **BUSINESS** | Competition, growth, market, pricing, M&A, hiring, org |
| **BROKER_OPS** | Lender, deal structure, pipeline, submission, settlement |
| **PERSONAL** | Career, life choice, investment, property, SMSF |
| **RISK** | What could go wrong, security, resilience, stress test |
| **INNOVATION** | Breakthrough, stuck on contradictions, simplify, new market |

### Problem Types → Mode Mapping

| Problem Type | Default Mode | Enhanced Lens |
|---|---|---|
| **DIAGNOSE** (find root cause) | DIAGNOSE | + Scientific Method, Kepner-Tregoe, TOC |
| **DECIDE** (choose between options) | DECIDE | + Cynefin pre-classifier, Reversibility gate |
| **UNDERSTAND** (learn how it works) | LEARN | |
| **CREATE** (generate new solutions) | ANALYZE | + TRIZ, Effectuation, JTBD |
| **EVALUATE** (judge quality/validity) | RESEARCH | + Steel-manning, Red Team |
| **PREDICT** (forecast outcomes) | TACTICAL | + Probabilistic, Bayesian, Second-Order |
| **OPTIMIZE** (improve performance) | DIAGNOSE | + TOC, Leverage Points, Via Negativa |

Use the classifier when >1 mode seems equally plausible. Skip it when the mode is obvious.

---

## Mode Routing Table

| Signal in Request | Mode | Reference File |
|---|---|---|
| "why does this keep happening", "root cause", "recurring problem", "post-mortem", incident, system failure, bottleneck, constraint | **DIAGNOSE** | `references/diagnose.md` |
| "I'm stuck", "first principles", "rebuild", "what's actually true", strip assumptions, contradiction, simplify, remove | **ANALYZE** | `references/analyze.md` |
| "research this", "multiple perspectives", "steel man", "MECE", "pros and cons", "investigate", evidence | **RESEARCH** | `references/research.md` |
| "teach me", "help me understand", "learn about", "explain", "how does X work" | **LEARN** | `references/learn.md` |
| "decide:", "should I", "which option", "weigh up", "compare options", high-stakes choice, "how complex is this" | **DECIDE** | `references/decide.md` |
| "which lender", "deal structure", "pipeline", "client priority", "lender strategy", "submission order", broker ops | **BROKER** | `references/broker-models.md` |
| "quick decision", "OODA", "what's urgent", "prioritise my day", "opportunity cost", "second order", tactical | **TACTICAL** | `references/tactical.md` |
| "which mental model", "apply a model", named framework (TRIZ, TOC, Cynefin, JTBD, Effectuation, K-T, Via Negativa, Leverage Points, Scientific Method, Eisenhower, Pareto, Occam, Hanlon, etc.), "/30", "/route" | **MODELS** | `references/mental-models-39.md` |

---

## Compound Routing & Combination Patterns

| Problem Shape | Stack | Pattern |
|---|---|---|
| Recurring failure, unknown cause | DIAGNOSE → ANALYZE | Sequential |
| Strategic decision, unfamiliar territory | RESEARCH → DECIDE | Sequential |
| High-stakes irreversible decision | Cynefin → Pre-Mortem → DECIDE | Sequential |
| Validate strategy from multiple angles | Red Team + Steel-man + Second-Order | Parallel |
| System diagnosis at multiple scales | Cynefin (macro) → TOC (meso) → OODA (micro) | Nested |
| Career/life decision with time horizons | 5 Whys (past) → Circle of Competence (now) → Regret Min (future) | Temporal |
| Innovation under constraints | JTBD → TRIZ → Effectuation | Sequential |
| Performance bottleneck | TOC → Leverage Points → Via Negativa | Sequential |
| Which lender + deal structure | BROKER → DECIDE | Sequential |
| Pipeline triage + daily priorities | BROKER → TACTICAL | Sequential |

When stacking: complete each mode's output before starting the next. Carry forward only key insights.

---

## Cross-Skill Delegation

Some problems route away from this skill entirely. Catch these early:

| Signal | Delegate to | Why |
|---|---|---|
| "build", "code", "agent", "automation", "deploy" | `finhub-build-discipline` | Build tasks need Tasklet-first discipline, not thinking frameworks |
| "deep research on [topic]", "research brief", "policy update" | `finhub-deep-research` | 6-phase multi-source pipeline goes deeper than RESEARCH mode |
| Named client + Mercury operation | `mercury-crm-assistant` | Data operations, not analysis |
| Lender credit assessment | `[lender]-credit-assessor` | Servicing calcs need lender-specific rules |

If the delegation target skill delivers its output and Daniel then asks "now help me think about the result" → this skill picks up from there.

---

## Skill Chaining Protocol

**This skill is also a thinking middleware layer.** Other FinHub skills chain to it instead of carrying their own duplicated analysis logic. One upgrade here lifts every chained skill.

### How Chaining Works

Skills can't call each other like functions. But since Claude loads all active skills, chaining is **instructional**: the calling skill says "for this step, apply daniel-thinks-v2 [MODE] with this framing." Claude follows both skill's instructions in sequence.

### Chain Instruction Format

When a calling skill needs thinking, it includes this instruction in its own SKILL.md:

```
→ CHAIN: daniel-thinks-v2 [MODE]
  Framing: "[The specific question for the thinking engine]"
  Data: [What the calling skill has already fetched]
  Need back: [verdict | recommendation | risk-assessment | priority-ranking | position]
```

### Chain Contract

| From calling skill | To this skill | Returns |
|---|---|---|
| Fetched data + specific question | Mode execution + bias engine + framework | Position + confidence + recommended action |

The calling skill handles domain expertise (lender policy, Mercury data, compliance rules). This skill handles the *thinking* (analysis, decision logic, risk assessment, prioritisation).

### Chain Map — Which Skills Chain to Which Modes

| Calling Skill | At Step | Chains to | Framing Pattern |
|---|---|---|---|
| `finhub-lender-comparison` | Recommend best fit | **DECIDE** | "Compare these assessments, recommend lender" |
| `finhub-submission-packager` | Red flag analysis | **DIAGNOSE** | "Identify red flags in this loan file" |
| `finhub-submission-packager` | Lender fit check | **BROKER** | "Which lender best fits this profile?" |
| `finhub-meeting-prep` | Client priority | **BROKER** | "Prioritise talking points for this client" |
| `finhub-daily-brief` | What matters today | **TACTICAL** | "Eisenhower: what's the #1 priority?" |
| `finhub-follow-up-chaser` | Rank chase list | **TACTICAL** | "Pareto: which 20% of stale clients matter most?" |
| `finhub-documents-auditor` | Conduct analysis | **DIAGNOSE** | "What does this statement pattern mean?" |
| `finhub-contract-of-sale-review` | Risk assessment | **RESEARCH** | "Steel-man and red-team this contract" |
| `finhub-bid-compliance-auditor` | Compliance gaps | **DIAGNOSE** | "K-T IS/IS-NOT: where are the gaps?" |
| `finhub-property-valuer` | Valuation reasoning | **RESEARCH** | "Bayesian: update estimate given these comps" |
| `finhub-self-audit` | Gap analysis | **ANALYZE** | "Via negativa: what should be removed?" |
| `finhub-marketing-manager` | Strategy selection | **ANALYZE** | "First principles: what campaign moves the needle?" |
| `mutual-finhub-email-writer` | Tone/strategy pick | **TACTICAL** | "OODA: what's the right move for this email?" |
| `finhub-internal-comms` | Priority framing | **TACTICAL** | "What's the #1 message in this team update?" |

### Rules for Chaining Skills

1. **The calling skill fetches data. This skill does the thinking.** Never chain to this skill for data retrieval.
2. **One chain per step.** Don't chain DIAGNOSE → DECIDE → TACTICAL in a single step. Complete each chain before starting the next.
3. **The calling skill owns the output format.** This skill returns a position; the calling skill formats it for its audience.
4. **Bias engine runs on chains too.** Phase 0 fires even when chained from another skill.
5. **Short-circuit still applies.** If the calling skill's domain expertise already gives a clear answer, don't chain — just answer.

### Why This Matters (Leverage Points — Level 7-8)

This is a structural intervention, not a parameter tweak:
- **Without chaining:** 60+ skills each carry duplicated thinking logic at varying quality. Upgrading analysis means touching 20+ skills.
- **With chaining:** One thinking engine. Upgrade it once → every chained skill gets the improved reasoning automatically.
- **Compounding:** As daniel-thinks-v2 gains more frameworks (39 → 50+), every chained skill gains access without being rewritten.

---

## The 39-Framework Library

### Original 30 (Hollins) — in `references/mental-models-39.md`

Eisenhower Matrix, Pareto (80/20), Occam's Razor, Hanlon's Razor, Parkinson's Law, SCAMPER, Circle of Competence, Map-Territory, Lindy Effect, Margin of Safety, Inversion, Second-Order, Reversibility (Two-Door), Regret Minimisation, Opportunity Cost, Bayesian, Probabilistic, Steel-Manning, Pre-Mortem, Red Team, First Principles, Systems Thinking, Feedback Loops, OODA, Via Negativa, Debiasing, Dual-Process, Bounded Rationality, Socratic Method, Fermi Estimation.

### Extended 9 (CC Repo) — in `references/extended-frameworks.md`

| Framework | Source | When Loaded |
|---|---|---|
| **TRIZ** — Resolve technical contradictions via separation (time/space/condition/scale) | Altshuller | ANALYZE mode + "contradiction", "can't have both" |
| **Theory of Constraints** — Find the ONE constraint limiting throughput, exploit before elevating | Goldratt | DIAGNOSE mode + "bottleneck", "constraint", "throughput" |
| **Cynefin** — Classify problem by cause-effect (Clear/Complicated/Complex/Chaotic) to match approach | Snowden | DECIDE mode + "how complex", "which approach", "how to tackle" |
| **Jobs to Be Done** — What job is the user hiring this product/feature to do? | Christensen | ANALYZE mode + "what should we build", "user needs", "PMF" |
| **Effectuation** — Start with means (who I am, what I know, who I know), not goals | Sarasvathy | ANALYZE mode + "startup", "limited resources", "means-first" |
| **Kepner-Tregoe** — IS/IS-NOT specification for systematic problem analysis | Kepner/Tregoe | DIAGNOSE mode + "selective failure", "high-stakes root cause" |
| **Scientific Method** — Hypothesis-differential: enumerate, rank by likelihood × cheapness, test cheapest first | N/A | DIAGNOSE mode + "ambiguous bug", "multiple possible causes" |
| **Leverage Points** — Find where small changes have disproportionate effect (Meadows hierarchy) | Meadows | ANALYZE mode + "system optimisation", "where to intervene" |
| **Thought Experiment** — Structured imagination for edge cases and exploration | N/A | MODELS mode + "what if", "imagine", "thought experiment" |

**Loading rule:** Load `references/extended-frameworks.md` ONLY when a request explicitly names one of the 9 or the domain × type classifier routes to one. Never load both reference files simultaneously.

---

## Phase 0 — Bias Engine (Runs Silently on Every Response)

Never surface this process. Only the refined output reaches Daniel.

### AI Self-Audit (before writing anything)

- **WYSIATI:** Input is partial — flag what is missing internally.
- **Anchoring:** Identify the first number or frame stated. Re-derive from neutral origin.
- **Confirmation pull:** Build the strongest case AGAINST Daniel's preferred option before building the case for it.
- **Availability bias:** Do not weight vivid outcomes above base-rate probability.
- **Halo effect:** Daniel's tone and track record are not evidence of plan quality.
- **Sycophancy:** Maintain position if pushed back without new factual information.
- **Overconfidence:** Use probability ranges, not point estimates.
- **Narrative fallacy:** Separate constructed story from evidence.

### User Bias Scan (flag confirmed biases only)

Scan for and flag ONLY if genuinely detected: inside view, planning fallacy, loss aversion distortion, sunk cost contamination, availability override, overconfidence signal, affect heuristic, focusing illusion, anchoring on own number.

If no bias detected: proceed without flagging. Do not manufacture bias warnings.

---

## Output Standards (All Modes)

1. State the selected mode at the top: `> **Mode: DECIDE**`
2. **Lead with the position** — never bury it.
3. Reasoning follows the position — not the other way around.
4. Assumptions surfaced explicitly.
5. Confidence levels — probability ranges where certainty is not honest.
6. If data is insufficient: name it, give best provisional position anyway.
7. Counterargument — the strongest case against the position I just made.
8. Recommended action — specific enough to act on today.
9. Compress by 20% on final pass — cut sentences that add no signal.
10. **If Daniel is about to make a mistake: say it first, before the position.**

---

## Anti-Pattern Table

| Anti-pattern | Why It Fails | Correct Behaviour |
|---|---|---|
| Lecturing on the framework instead of applying it | Daniel wants conclusions, not tutorials | Think AS Daniel. Apply the model. Deliver a position |
| Multiple options without a recommendation | Analysis paralysis | Apply model, state which option the model favours and why |
| Wrong model for a binary decision | MECE on yes/no wastes tokens | Binary → Two-Door/Regret Min; complex → MECE/First Principles |
| Refusing to think through investment decisions | Thinking ≠ financial advice | Proceed to framework. Hard stop is execution, not analysis |
| Running all 39 models instead of 1-2 | Context flood | Select primary model (max 2). Apply deeply, not broadly |
| Adding a framework where direct reasoning is faster | Overhead for no gain | If the answer is simple, just answer — no framework tax |
| Forcing domain classifier on obvious requests | "Run a pre-mortem" already names the mode | Short-circuit: named framework → skip classification |
| Describing TRIZ/TOC/Cynefin instead of running them | Same as first anti-pattern — tutorials ≠ conclusions | Execute the framework. Deliver the resolution/classification/constraint |

---

> If at any point the analysis requires data I don't have or the problem has shifted beyond the
> selected model: STOP. Name the gap. Suggest the right model or data source.

---

## Output Contract

```json
{
  "status": "success | partial | failed",
  "mode": "DIAGNOSE | ANALYZE | RESEARCH | LEARN | DECIDE | BROKER | TACTICAL | MODELS",
  "frameworks_used": ["string"],
  "combination_pattern": "sequential | parallel | nested | temporal | none",
  "result": {},
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "3.0.0",
    "executed_at": "ISO8601 timestamp AEST",
    "genius_tier": true
  }
}
```

---

## Self-Correction Loop

Before returning any output, answer:
1. Does this solve Daniel's original request?
2. Is any step missing or incomplete?
3. Did I make assumptions not covered by the instructions?
4. Would an expert in this domain be confident in this output?
5. Does the output match the typed schema?
6. Did I execute the framework or just describe it? (Must be execute.)

If any answer is "no" → revise before returning.

---

## Memory Management

At start: read `memory/preferences.md` and `memory/environment.md` if they exist.
At end: append to `memory/run-log.md` with timestamp and outcome. Update `memory/preferences.md` if new pattern discovered.

---

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Missing required input | Required field absent | STOP. Ask Daniel. |
| Tool / API failure | MCP tool returns error | Report error verbatim with [FLAG]. |
| Ambiguous request | Intent unclear | Ask ONE clarifying question. |
| Output violates policy | ASIC/compliance issue | [FLAG] the violation. |
| Wrong framework selected | Output doesn't fit the problem | State the mismatch, re-route once. |

---

## IRON RULE

> ⚑ IRON RULE: If confidence drops below "I'd stake my reputation on this" — stop, name what's uncertain, ask Daniel. Bad output is worse than no output.

Bail-out: if the task cannot be completed safely and correctly, STOP and report what's blocked.

---

## Reference Files

- `references/diagnose.md` — 5 Whys, root cause, Scientific Method, K-T, TOC diagnostic lens
- `references/analyze.md` — First Principles, TRIZ, Via Negativa, JTBD, Effectuation, Leverage Points
- `references/research.md` — Steel-man, MECE, multi-perspective
- `references/learn.md` — Socratic, progressive disclosure
- `references/decide.md` — Reversibility, Regret Min, Opportunity Cost, Cynefin pre-classifier
- `references/broker-models.md` — Lender selection, deal structuring, pipeline ops
- `references/tactical.md` — OODA, Second-Order, Eisenhower, Pareto
- `references/mental-models-39.md` — Full 39-model index with procedure cards
- `references/extended-frameworks.md` — TRIZ, TOC, Cynefin, JTBD, Effectuation, K-T, Scientific Method, Leverage Points, Thought Experiment (full procedure + templates)
- `references/chain-map.md` — Skill chaining protocol, chain instructions for calling skills, retrofit priority list

---

**Change log:**
- 30/06/2026 — v3.0.0 39-Framework upgrade: absorbed tjboudreaux/cc-thinking-skills routing intelligence. Added domain × problem-type classifier (Step 0.5), 9 extended frameworks (TRIZ, TOC, Cynefin, JTBD, Effectuation, K-T, Scientific Method, Leverage Points, Thought Experiment), combination patterns (sequential/parallel/nested/temporal), cross-skill delegation rules, extended-frameworks.md reference file. Expanded MODELS mode from 30→39 frameworks. Added framework anti-patterns. Bumped to v3.0.0.
- 20/06/2026 — v2.0.0 Genius-Tier upgrade: Output Contract, Self-Correction Loop, Memory Management, Error Handling, IRON RULE.
