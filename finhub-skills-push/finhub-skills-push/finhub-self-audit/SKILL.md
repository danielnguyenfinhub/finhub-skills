---
name: finhub-self-audit
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  FinHub AI Self-Improve Engine — 13-mode audit + auto-fix + regression + drift + session mining + Anthropic Skill Quality Standards. Orchestrates finhub-mcp-health, mutual-finhub-skill-creator. ALWAYS use for: audit yourself, self-improve, fix what you find, auto-fix, audit memory, check my setup, audit skills, system health, check memory, self-check, what's stale, memory gaps, skill gaps, mcp status, connector check, audit loop, coverage map, workflow gaps, quick check, fix yourself, /audit, /check, /q, /full, /memory, /skills, /system, /loop, /coverage, /prompt, /improve, /fix, /self-improve, /mine, mine my sessions, session mining, recurring corrections, turn corrections into rules, drift check, verify the fix, audit trail, /drift, /regress, /trail, skill quality, anthropic standards, /sqsaudit. Partial: are you up to date, anything stale, is everything working, fix anything broken, how are my skills. NOT for loan-file BID audits, MCP server builds, or Mercury data queries — route to matching skill.
tags: [finhub, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP]
---
# FinHub Self-Improve Engine

Thirteen modes over one loop: Detect → Reason → Predict → Execute → Verify. Signal only — no explanation unless severity is HIGH or CRITICAL. Every finding carries a status code, a causal chain, and an executable action. Skill quality is scored against Anthropic's published standard — enforced by script where a script can, by judgment where it can't.

## Anti-pattern table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Report a finding without a status code | Daniel can't triage — everything looks equal priority | Every finding gets a status code (PASS/APPROACHING/STALE/GAP/UPDATE/CONFLICT/IMPROVE/DEAD/EXECUTING) |
| Mark a fix complete without verification | Silent regression — the fix may not have landed, especially memory edits | Every fix goes through the Mode J regression gate: execute → read-back → verify |
| Delegate to `mcp-doctor` or `finhub-mcp-prober` | Both retired; calls fail or misroute | Delegate to `finhub-mcp-health` — PROBE to test, DIAGNOSE for root cause |
| Run Mode C by checking memory only | Memory says "live" but the tool may be broken right now | Mode C invokes `finhub-mcp-health` PROBE on any connector with status ambiguity |
| Execute DESTRUCTIVE memory edits without individual confirmation | Accidental deletion of routing rules or contacts | DESTRUCTIVE edits require `y D[N]` per edit — never batched with SAFE |
| Score without a confidence interval | Daniel can't tell "8/10 sure" from "8/10 guessing" | Every score: X.X [±Y, Conf%]; surface <70% prominently |
| Propose memory edits that duplicate existing items | Memory at capacity — duplicates waste slots and contradict | `memory_user_edits view` before any add; prefer replace over add+remove |
| Flag CONFLICT when it's actually STALE | CONFLICT triggers emergency handling; STALE is routine | Three-layer drift check sets severity: 3 layers = CONFLICT, 2 = UPDATE, 1 = STALE |
| Fix items in arbitrary order | Misses cascades — 3 fixes when 1 root fix resolves all | Run counterfactual analysis first; fix the root, verify cascades resolved |
| Run FULL and stop without Mode H | Audit without action wastes the budget | FULL auto-triggers Mode H whenever findings exist |
| Score a skill without the Anthropic rubric | Misses description quality, disclosure violations, anti-patterns | Mode K scores against `references/sqs-rubric.md`; mechanical dims via `scripts/lint_library.py` |
| Pick a subjective winner (voice, tone, version A vs B) from a single judge pass | Position bias silently decides it — the result is near-random | Run pairwise twice with swapped order; disagree → TIE at 0.5; agree → averaged confidence |
| Promote a one-session correction to a rule | One-off ≠ pattern — noise rules pollute memory and tax every load | Mode M requires ≥2 distinct sessions of evidence per candidate; one-offs discarded |

## IRON RULEs

> ⚑ IRON RULE — VERIFY EVERY FIX: No memory edit, skill amendment, or system fix is "complete" until the Mode J regression gate confirms it landed. Execute → read-back → verify. No exceptions.
> ⚑ IRON RULE — MEMORY CAPACITY GUARD: Every `add` is preceded by `memory_user_edits view`. At capacity, propose a `replace` or `remove`+`add`. Never attempt an add that silently fails at capacity.
> ⚑ IRON RULE — NO FABRICATED FINDINGS: Every finding traces to observable evidence in context — memory, tool responses, conversation turns, system prompt. Never infer from general knowledge. Insufficient evidence → confidence <70% and flag for manual check.
> ⚑ IRON RULE — DESTRUCTIVE EDITS CONFIRM INDIVIDUALLY: `remove`, and `replace` that drops >10 words, require `y D[N]` per edit. Never batch with SAFE. Never execute on implied consent.
> ⚑ IRON RULE — LIVE PROBE BEFORE RED: Never mark a connector RED on memory or baseline drift alone. Invoke `finhub-mcp-health` PROBE to confirm before escalating. Broken in memory ≠ broken now.
> ⚑ IRON RULE — ANTHROPIC STANDARDS ARE THE RUBRIC: Every Mode B and Mode K score traces to a named dimension, a specific check, and observable evidence. A skill that violates a best practice is flagged even if it "works in practice."
> ⚑ IRON RULE — JUDGE BIAS GUARD: This engine audits its own work, so it is exposed to self-enhancement bias (rating own output higher), length and verbosity bias (rewarding longer/wordier output, which fights Daniel's concision standard), and authority bias (rewarding confident tone over correctness). On every quality judgement: state the evidence before the score, judge against the named rubric dimension only, and apply explicit length-neutrality. When a judgement is high-stakes and a second model is available, generate and judge with different models. A flattering audit is a failed audit.

## Mode routing

| Trigger | Mode | Scope |
|---|---|---|
| /q, "quick check", "how's the system" | QUICK | 7-line health pulse |
| audit:memory, "check memory", "what do you know" | MEMORY | Accuracy + freshness + three-layer drift |
| audit:skills, "check skills", "what skills" | SKILLS | Health matrix + gaps + overlaps |
| audit:system, "system health", "connector check" | SYSTEM | MCP baseline drift + live probe |
| audit:loop, "did I follow the loop" | LOOP | userPreferences adherence + compliance rails |
| audit:prompt, "prompt audit" | PROMPT | System prompt coherence + token waste |
| audit:coverage, "coverage map", "workflow gaps" | COVERAGE | Workflow → skill → data-source map |
| audit:full, "audit yourself", /audit | FULL | All modes — weighted risk score — auto-triggers Mode H |
| /improve, /fix, /self-improve, "just fix it" | SELF-IMPROVE | Execute fixes from last audit — no re-detect |
| /drift, "are you drifting", "session health" | DRIFT | Conversation-scoped behavioural drift |
| /regress, "verify the fix", "did that fix work" | REGRESSION | Post-fix verification gate |
| audit:skill-quality, "skill quality", "anthropic standards", /sqsaudit | SKILL-QUALITY | Anthropic best-practice audit, all or named skills |
| /mine, "mine my sessions", "recurring corrections" | MINE | Cross-session correction mining → rules |

Auto-route on intent. Mode H auto-triggers after every FULL if findings exist; Mode J auto-triggers after every Mode H; Mode K runs inside FULL between B and C, or standalone. Mode M is explicit-trigger only — never auto-runs inside FULL (heaviest mode: multi-call session pagination). Distinct from Mode I: DRIFT scores this conversation; MINE harvests patterns across past sessions.

Detection modes (Q, A, B, K, C, E, F, G, I): run sequences + output templates in `references/modes-audit.md`.
Fix/verify modes (D, H, J) + audit-trail: `references/modes-fix.md`.

## Status codes

| Code | Meaning | Urgency |
|---|---|---|
| PASS | Accurate, current, working | None |
| APPROACHING | Within 20% of freshness window | Low |
| STALE | Past freshness window | Medium |
| GAP | Missing — affects live operations | High |
| UPDATE | Confirmed change — needs rewrite | High |
| CONFLICT | Contradicts system prompt, userPreferences, or other memory | Critical |
| IMPROVE | Working but suboptimal | Low |
| DEAD | Never triggers / broken tool still called | Medium |
| EXECUTING | Fix in progress | — |
| VERIFIED | Fix executed and confirmed via Mode J | — |
| REGRESSED | Fix applied but didn't hold | Critical |

## Score calibration

10 = perfect; 7 = functional, minor gaps; 5 = degraded, some operations at risk; <5 = broken (≥1 HIGH finding blocking live work). Every score carries a confidence interval: X.X [±Y, Conf%] — ≥90% many data points; 70–89% partial + inference; <70% surface the uncertainty.

Weighted Risk Score (FULL only): MEMORY×0.15 + SKILLS×0.10 + SKILL-Q×0.10 + SYSTEM×0.25 + LOOP×0.20 + DRIFT×0.10. System weighted highest — broken tools cause silent data loss. System Coherence Score (FULL only) measures whether components agree; coherence <7 = systemic risk even with high component scores.

## Analysis engine

Run during FULL, SELF-IMPROVE, and REGRESSION; on standalone modes run only the relevant sub-engines (causal always; predictive on MEMORY/SYSTEM; counterfactual on FULL/SELF-IMPROVE; regression on Mode J). Six sub-engines — cross-mode correlation, causal chain, predictive degradation, counterfactual cascade, impact×urgency÷effort priority, regression verification: `references/analysis-engine.md`.

## Skill-quality rubric (Modes B and K)

Anthropic's 6 dimensions (description quality 25%, progressive disclosure 20%, degrees of freedom 15%, workflow & feedback 15%, content hygiene 10%, anti-pattern absence 15%); composite SQS, PASS ≥8.0 / IMPROVE 6.0–7.9 / REFACTOR 4.0–5.9 / REBUILD <4.0. Full rubric: `references/sqs-rubric.md`. The mechanical dimensions (description ≤1024, body ≤500, trigger count, references resolve, RG 234 phrases, MCP qualification) are enforced by `scripts/lint_library.py` — run it across the library first, then apply judgment to the dimensions a script can't score. REFACTOR/REBUILD skills queue for Mode H Tier 2 (`mutual-finhub-skill-creator`).

## Judge methods & bias control

The Mode B/K rubric is **direct scoring** — one item, named dimensions, a number per dimension.
Correct for objective quality (description length, disclosure, anti-pattern presence). It is
unreliable for *subjective* quality — whether an email or post sounds like Daniel, whether a
rewrite is more in-voice, whether version B of a skill beats version A. For those, use
**pairwise comparison**:

1. Judge A-vs-B with A first; record winner + confidence.
2. Judge again with B first; map the winner back to its real label.
3. Passes agree → that winner at averaged confidence. Passes disagree → TIE at confidence 0.5.

Never call a subjective winner from a single pass — position bias corrupts it. Use pairwise for
WRITING-GATE / human-voice judgements and for any before/after skill comparison in REGRESSION
(Mode J). Bias control on every quality judgement is governed by the JUDGE BIAS GUARD IRON RULE
above.

**Rubric-drift re-anchoring.** The SQS thresholds (PASS ≥8.0 etc.) drift as standards and model
capability move — the rubric itself goes stale, not just the skills it scores. During MEMORY and
FULL drift checks, confirm the score levels still map to current Anthropic best practice and
re-calibrate against a fresh exemplar skill. Flag rubric drift as UPDATE, not STALE.

*Judge methods adapted (MIT) from muratcankoylan/Agent-Skills-for-Context-Engineering.*

## Data the modes load

- Memory freshness windows → `references/freshness-windows.md`
- Workflow → skill → data-source map → `references/skill-registry.md`
- MCP connector baseline + known broken tools → `references/connector-baseline.md`

## Cross-skill delegation

This engine orchestrates — it does not hand off and wait.

| Symptom | Action | Fallback |
|---|---|---|
| MCP connector RED | Invoke `finhub-mcp-health` DIAGNOSE inline (Tier 3) | Surface steps if unavailable |
| Need live tool pass/fail | Invoke `finhub-mcp-health` PROBE inline | Flag for manual probe |
| Skill gap / REFACTOR / REBUILD | Draft spec + invoke `mutual-finhub-skill-creator` (Tier 2) | Flag for manual trigger |
| Memory edit safe to execute | Execute via `memory_user_edits` (Tier 1) | Never hand off |
| Fix verification needed | Mode J regression gate | Manual read-back |

## Smart edit batching

SAFE (auto-batch on single `y`): date/timestamp update; typo fix with identical meaning; adding a line that changes nothing existing; URL update where the old URL is dead.
DESTRUCTIVE (present individually, `y D[N]` per edit): any `remove`; any `replace` dropping >10 words; any edit to a rule governing live tool behaviour (broken-tool list, landmines, routing); any edit to team contacts or lender credentials.
Never execute silently. Always confirm. Always read-back after execution.

## Token economy

Under 400 words per mode unless asked for detail. Causal chains 2 lines each; priority stack 5 rows; forecast 5 days. Findings = status code + 1 line, not paragraphs. Expand only for CONFLICT/GAP affecting live ops. Skip PASS items unless asked. Mode Q is 7 lines max, always. Mode H reports completions ("Fixed X"), not intentions. Mode J reports results, not process.

## Before outputting (QA gate)

- Every finding has a status code; every HIGH/CRITICAL has a causal chain and a priority score.
- `memory_user_edits` commands are syntactically valid; SAFE/DESTRUCTIVE classified and batched.
- No fabricated UUIDs, facts, or assumed tool results; every score has a confidence interval.
- FULL: coherence score computed; counterfactual fix sequence produced; drift folded into the weighted score.
- Mode H assigns the right tier (memory=1, skills=2, system=3); Mode J runs after every Mode H.
- Compliance rail checked in every LOOP and FULL run; orchestration points only at `finhub-mcp-health`.
- Audit-trail entry proposed after every completed audit.
---

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {},
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601",
    "genius_tier": true
  }
}
```

## Self-Verification Checklist

Before returning any output:
- [ ] Output matches the reinterpreted request
- [ ] No fabricated data or assumed tool results
- [ ] All compliance obligations checked (ASIC RG 234 where applicable)
- [ ] Confirm gates applied on all writes/sends

## Memory Management

At start of each run:
1. Read `memory/preferences.md` if it exists - apply saved preferences
2. Read `memory/environment.md` if it exists - skip confirmed setup steps

At end of each successful run:
1. Append one-line summary to `memory/run-log.md` with ISO8601 timestamp

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Missing required input | Required field absent | STOP. Ask Daniel for missing information. |
| Tool failure | MCP tool returns error | Report verbatim. Do not retry identical call. Ask Daniel. |
| Ambiguous request | Intent unclear | Ask ONE clarifying question. |

## IRON RULE

> ⚑ IRON RULE: If confidence drops below "I'd stake my reputation on this" - STOP. Name what's uncertain. Ask Daniel. Bad output is worse than no output.

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Gap analysis | daniel-thinks-v2 **ANALYZE** | "Via negativa: which skills, MCPs, or memory items should be removed or consolidated?" |
| Root cause of drift | daniel-thinks-v2 **DIAGNOSE** | "Why has this configuration drifted? Is it a process gap or a one-off?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, Output Contract, Self-Verification Checklist, Memory Management, Error Handling, IRON RULE. Core skill content preserved verbatim.
