# Extended Frameworks — 9 Procedure Cards

Load this file ONLY when a request explicitly names one of these frameworks or the domain × type classifier routes to one.

**Prime Directive applies:** Execute the framework AS Daniel. Deliver a position — not a tutorial.

---

## 1. TRIZ — Resolve Technical Contradictions

**Source:** Altshuller (Theory of Inventive Problem Solving)
**Load when:** ANALYZE mode + "contradiction", "can't have both", "trade-off that shouldn't exist"

### Procedure

1. **Name the contradiction precisely:**
   "We need [PARAMETER] to be [STATE 1] for [BENEFIT 1] BUT also [STATE 2] for [BENEFIT 2]"
   If you can't write it in this form → not a TRIZ problem.

2. **Envision the Ideal Final Result (IFR):**
   What if the problem solved itself? What if the harmful element became useful?

3. **Try separation moves (primary procedure):**

   | Dimension | Question | Example |
   |---|---|---|
   | **Time** | Can states exist at different times? | Cache: fresh when queried, cached between queries (TTL) |
   | **Space** | Can states exist in different places? | Local reads + distributed writes (multi-region) |
   | **Condition** | Can states exist under different conditions? | Strict auth for sensitive ops, frictionless for low-risk |
   | **Scale** | Can states exist at different system levels? | Stable interface, evolving implementation (versioned API) |

   Test simplest separation first: time → space → condition → scale.

4. **If separation fails — scan inventive principles:**
   Segmentation (#1), Preliminary Action (#10), The Other Way Round (#13), Intermediary (#24), Copying (#26), Dynamization (#15), Another Dimension (#17).

5. **Resource analysis:** What already exists that can be reused before adding new components?

6. **Synthesize:** Concrete design decision that resolves (not trades off) the contradiction.

### When NOT to use
- One option is simply better → just pick it
- A cheap test resolves which side matters → test, don't separate
- Standard pattern exists (CQRS, feature flags) → apply pattern directly

---

## 2. Theory of Constraints (TOC)

**Source:** Goldratt ("The Goal")
**Load when:** DIAGNOSE mode + "bottleneck", "constraint", "throughput", "where's the slowdown"

### Procedure — The Five Focusing Steps

1. **IDENTIFY the constraint** — the ONE thing limiting system throughput.
   Signs: highest utilisation, longest queue, lowest throughput, where work piles up.

   | Stage | Capacity | Utilisation | Queue Time |
   |---|---|---|---|
   | [each stage] | | | ← mark constraint |

2. **EXPLOIT** — maximise output from the constraint without spending money.
   - Is it ever idle? Why?
   - Doing unnecessary work?
   - Output wasted downstream?
   - Can reduce setup/changeover time?

3. **SUBORDINATE** — everything else serves the constraint.
   Counter-intuitive: keeping non-constraints busy beyond constraint capacity builds WIP that HURTS throughput.

4. **ELEVATE** — only if exploitation isn't enough, invest in constraint capacity.
   Elevation is expensive; exploitation is cheap. Always exploit first.

5. **REPEAT** — after elevation, the constraint moves. Find the new one.

### Goldratt's key insight
"An hour lost at a bottleneck is an hour lost forever. An hour saved at a non-bottleneck is a mirage."

---

## 3. Cynefin — Domain Classification

**Source:** Snowden
**Load when:** DECIDE mode + "how complex is this", "which approach", "plan vs experiment"

### The Classifier

| Cause-effect | Domain | Approach |
|---|---|---|
| Obvious to anyone | **Clear** | Sense → Categorise → Respond (apply best practice) |
| Knowable with expertise | **Complicated** | Sense → Analyse → Respond (expert analysis) |
| Only visible in retrospect | **Complex** | Probe → Sense → Respond (safe-to-fail experiments) |
| Not perceivable; turbulent | **Chaotic** | Act → Sense → Respond (stabilise first) |
| Unsure which domain | **Disorder** | Decompose into parts, classify each |

### Common mismatches (the whole point)
- **Complex treated as Complicated:** planning when outcomes keep surprising → probe instead
- **Complicated treated as Clear:** "just copy Company X" without analysis → context matters
- **Chaotic treated as Complex:** experimenting during active outage → stabilise first
- **Clear treated as Complicated:** over-engineering a trivial problem → apply best practice

### Re-check trigger
Domains shift. Chaos stabilises into complex/complicated. Re-classify when the approach stops working.

---

## 4. Jobs to Be Done (JTBD)

**Source:** Christensen
**Load when:** ANALYZE mode + "what should we build", "user needs", "feature", "product-market fit"

### Procedure

1. **What job is the user hiring this product/feature to do?**
   Frame: "When [situation], I want to [motivation], so I can [expected outcome]."

2. **Three dimensions of the job:**
   - **Functional** — what task gets done?
   - **Emotional** — how do they want to feel?
   - **Social** — how do they want to be perceived?

3. **What are they firing?** (switching from what current solution?)

4. **Push/pull forces:**
   - Push: dissatisfaction with current solution
   - Pull: attraction to new solution
   - Anxiety: fear of switching
   - Habit: comfort with status quo

5. **Frame the solution around the job, not the product.**

### Key insight
Customers don't buy products — they hire them to do jobs. Understanding the job unlocks what to build.

---

## 5. Effectuation

**Source:** Sarasvathy
**Load when:** ANALYZE mode + "startup", "limited resources", "means-first", "I don't have a dev team"

### Five Principles

1. **Bird-in-hand:** What means do I have NOW?
   - Who I am (skills, expertise)
   - What I know (knowledge, experience)
   - Who I know (network, partnerships)

2. **Affordable loss:** What can I afford to lose? (Not: what's the expected return?)

3. **Crazy quilt:** Who will commit without expecting return? (Co-creators, not customers)

4. **Lemonade:** How do I leverage surprises? (Surprises = raw material, not setbacks)

5. **Pilot-in-the-plane:** Focus on controllable aspects, not predictions.

### When to use vs causal reasoning
- Causal: Known goal → find optimal means → predict outcomes
- Effectuation: Known means → explore possible goals → control what you can

Use effectuation when goals are unclear or resources constrain the search space.

---

## 6. Kepner-Tregoe (K-T)

**Source:** Kepner/Tregoe
**Load when:** DIAGNOSE mode + "selective failure", "high-stakes root cause", "IS/IS-NOT"

### Four-Phase Procedure

1. **Situation Appraisal:** Decompose into concerns, set priorities, assign timing.

2. **Problem Analysis (IS / IS-NOT):**

   | Dimension | IS (affected) | IS-NOT (not affected) | Distinction |
   |---|---|---|---|
   | WHAT | | | |
   | WHERE | | | |
   | WHEN | | | |
   | EXTENT | | | |

   The distinction between IS and IS-NOT points to the cause.

3. **Decision Analysis:** Musts (non-negotiable) vs Wants (weighted preferences). Score options, assess risk for top choice.

4. **Potential Problem Analysis:** What could go wrong with chosen solution? Preventive and contingent actions.

---

## 7. Scientific Method — Hypothesis-Differential Debugging

**Load when:** DIAGNOSE mode + "ambiguous bug", "multiple possible causes", "could be several things"

### Procedure

1. **Observe** the symptom precisely — what exactly happens, when, where.

2. **Enumerate 3-5 falsifiable hypotheses** — each must predict a specific observable difference.

3. **Rank by likelihood × cheapness-to-check** — cheapest discriminating observation first.

4. **Run the cheapest test.** One hypothesis survives or the list updates.

5. **Repeat** until root cause isolated.

### Key discipline
Never test a hypothesis that all remaining candidates agree on — that test discriminates nothing. Find the test where hypotheses predict DIFFERENT outcomes.

---

## 8. Leverage Points (Meadows)

**Source:** Donella Meadows ("Thinking in Systems")
**Load when:** ANALYZE mode + "system optimisation", "where to intervene", "biggest impact"

### Meadows' Hierarchy (increasing leverage, top = most powerful)

| Level | Intervention | Example |
|---|---|---|
| 12 | **Paradigm** — the mindset out of which the system arises | "Brokers compete on rate" → "Brokers compete on relationship" |
| 11 | **Goals** — the purpose of the system | Revenue target → client-lifetime-value target |
| 10 | **Rules** — incentives, punishments, constraints | Commission structure, compliance requirements |
| 9 | **Information flows** — who knows what, when | Real-time pipeline dashboard vs monthly report |
| 8 | **Self-organisation** — ability of system to change itself | Team autonomy to create new processes |
| 7 | **Structure** — the physical/info structure of the system | CRM architecture, workflow design |
| 6 | **Delays** — time between action and response | Settlement processing time |
| 5 | **Negative feedback loops** — balancing mechanisms | Quality checks, compliance audits |
| 4 | **Positive feedback loops** — reinforcing mechanisms | Referral → good service → more referrals |
| 3 | **Buffers** — stabilising stocks | Cash reserves, pipeline depth |
| 2 | **Stock-flow structure** — the plumbing | Data flows between Mercury, Drive, Gmail |
| 1 | **Constants/parameters** — numbers | Interest rates, headcount |

**Key insight:** Most interventions target parameters (level 1) — the weakest leverage. Structure and goals are far more powerful but harder to change.

### Procedure
1. Map the system structure
2. Identify current intervention level
3. Ask: is there a higher-leverage intervention that's feasible?
4. Recommend the highest-leverage feasible intervention

---

## 9. Via Negativa — Improve by Removing

**Source:** Taleb ("Antifragile")
**Load when:** ANALYZE mode + "simplify", "what to remove", "over-engineered", "too complex"

### Procedure

1. **List what's present** — features, steps, dependencies, costs, processes.
2. **For each: "Would removing this improve the system?"**
   - Does it add more value than the complexity it introduces?
   - Would the system break without it, or would it be more robust?
3. **Remove what subtracts value.** What remains is stronger, simpler, more robust.
4. **Test the leaner system.** If it works better, the removal was correct.

### Key insight
We're biased toward adding (commission bias). The best improvement is often subtraction. "The three most harmful addictions are heroin, carbohydrates, and a monthly salary." — Nassim Taleb (on removing dependencies).

### FinHub applications
- Which automations add complexity without proportional value?
- Which steps in the onboarding flow could be removed?
- Which MCPs could be retired without losing capability?
- Which reports does nobody actually read?
