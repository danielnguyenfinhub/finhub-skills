# 39 Mental Models — Procedure Cards

Load this file when MODELS mode is selected or when Daniel names a specific framework. Each card is a compact executable procedure — run it, don't describe it.

---

## DECISION MODELS

### 1. Reversibility (Two-Door Test)
Type 1 (one-way door, irreversible): analyse deeply, get more data, sleep on it.
Type 2 (two-way door, reversible): decide in 10 minutes, iterate later.
Ask: "How expensive is it to undo this?" That determines how much analysis is warranted.

### 2. Regret Minimisation
Project forward 10 years. "Will 70-year-old Daniel regret NOT doing this more than doing it?" The option with lower long-term regret wins. Bezos used this to leave DE Shaw for Amazon.

### 3. Opportunity Cost
For each option: what do you GIVE UP? Include time, energy, attention. The best option is where what you sacrifice matters least. "Every yes is a no to something else."

### 4. Bayesian Reasoning
Prior belief (%) → new evidence → updated belief (%). Ask: "How much more likely is this evidence if my hypothesis is true vs false?" Update proportionally. Never 0% or 100%.

### 5. Probabilistic Thinking
Express uncertainty as calibrated ranges, not point estimates. "70-80% likely" beats "probably." Track calibration over time. Confidence ≠ correctness.

### 6. Bounded Rationality / Satisficing
Define "good enough" criteria. Evaluate options until one meets all criteria. Choose it. Stop searching. Good enough + fast > perfect + late. Use for Type 2 decisions.

### 7. Eisenhower Matrix
Urgent + Important → DO NOW. Important + Not Urgent → SCHEDULE (highest-leverage). Urgent + Not Important → DELEGATE. Neither → DROP. Most real work is quadrant 2.

### 8. Pareto (80/20)
Which 20% of effort produces 80% of results? Focus there. Apply recursively. Actively deprioritise the long tail.

---

## DIAGNOSTIC MODELS

### 9. 5 Whys Plus
Ask "Why?" 5 times with evidence (not speculation). Bias guards: don't stop early, don't blame people when system is at fault, branch if two independent causes exist.

### 10. Scientific Method (Hypothesis-Differential)
Observe → enumerate 3-5 falsifiable hypotheses → rank by (likelihood × cheapness-to-check) → test cheapest discriminating observation → update → repeat. Never test what all hypotheses agree on.

### 11. Kepner-Tregoe (IS / IS-NOT)
Compare WHAT/WHERE/WHEN/EXTENT of the problem (IS) vs similar things without the problem (IS-NOT). The distinction between IS and IS-NOT points to the cause.

### 12. Theory of Constraints (Goldratt)
System has ONE constraint limiting throughput. IDENTIFY it → EXPLOIT it (maximise without spending) → SUBORDINATE everything else → ELEVATE only if exploitation is insufficient → REPEAT (constraint moves). Full procedure in `extended-frameworks.md`.

---

## SYSTEMS MODELS

### 13. Systems Thinking
Map components + connections + feedback loops. Look for delays, emergence, non-linearity. The root cause is often in the interaction, not in any single component.

### 14. Feedback Loops
Reinforcing (amplifying): small change → bigger change → bigger still. Can be virtuous or vicious.
Balancing (stabilising): deviation → correction → return to equilibrium.
Identify which loops dominate the system's behaviour.

### 15. Leverage Points (Meadows)
12 levels from weakest (parameters/numbers) to strongest (paradigms/mindset). Most interventions target level 1 (weakest). Ask: "Is there a higher-leverage intervention that's feasible?" Full hierarchy in `extended-frameworks.md`.

### 16. Archetypes
Recurring system patterns: Fixes That Fail, Shifting the Burden, Limits to Growth, Tragedy of the Commons, Success to the Successful. If the problem keeps recurring despite fixes, identify the archetype.

### 17. Cynefin (Snowden)
Classify by cause-effect: Clear (best practice) → Complicated (analyse) → Complex (probe) → Chaotic (act to stabilise). Common mistake: treating Complex as Complicated (planning when you should experiment). Full procedure in `extended-frameworks.md`.

---

## RISK MODELS

### 18. Pre-Mortem
Assume the project has FAILED. It's 12 months from now and it's a disaster. Write down why. Categorise: controllable vs uncontrollable, likely vs unlikely. Mitigate the controllable+likely failures now.

### 19. Red Team
Assume adversarial intent. Attack your own plan. Where are the weaknesses? What would a competitor exploit? For each viable attack, harden the plan.

### 20. Margin of Safety
Build buffers for uncertainty. If you need X, design for 1.5X. The buffer is not waste — it's insurance against unknown unknowns. Apply to timelines, budgets, capacity.

### 21. Inversion
Instead of "how do I succeed?", ask "how do I fail?" List all paths to failure. Avoid them. What remains is more likely to succeed. Charlie Munger: "All I want to know is where I'm going to die, so I'll never go there."

---

## INNOVATION MODELS

### 22. First Principles
Strip assumptions → find fundamental truths → rebuild from basics. "What is actually true here?" Not "what does everyone believe?" Used when conventional approaches have failed.

### 23. TRIZ (Altshuller)
State the contradiction ("Need X to be A for benefit 1 BUT B for benefit 2"). Try separation: Time → Space → Condition → Scale. If separation fails, scan inventive principles. Full procedure in `extended-frameworks.md`.

### 24. Effectuation (Sarasvathy)
Bird-in-hand (what means do I have?), Affordable loss (what can I lose?), Crazy quilt (who'll commit?), Lemonade (leverage surprises), Pilot-in-the-plane (control > prediction). Use when goals are unclear and resources constrain. Full procedure in `extended-frameworks.md`.

### 25. Via Negativa (Taleb)
List what's present. For each: "Would removing this improve the system?" Remove what subtracts value. What remains is stronger. We're biased toward adding; the best improvement is often subtraction. Full procedure in `extended-frameworks.md`.

### 26. Jobs to Be Done (Christensen)
"When [situation], I want to [motivation], so I can [outcome]." Three dimensions: functional, emotional, social. What are they firing (switching from)? Push/pull forces? Frame solution around the job, not the product. Full procedure in `extended-frameworks.md`.

---

## EVALUATION MODELS

### 27. Steel-Manning
Build the STRONGEST case AGAINST your preferred position. Not a straw man — the real argument a smart opponent would make. Then build your case having absorbed the steel man. The position that survives both cases wins.

### 28. Occam's Razor
Among competing explanations, prefer the simplest one that accounts for all evidence. Complexity needs justification. Don't add variables without evidence.

### 29. Lindy Effect
The longer something has survived, the longer it's likely to last. A 50-year-old technology is more likely to last another 50 years than a 5-year-old one. Apply to tech stack choices.

### 30. Circle of Competence
Know the boundaries of your expertise. Inside: act with confidence. Edge: proceed with caution. Outside: consult an expert or learn first. The most dangerous zone is thinking you're inside when you're outside.

---

## COGNITIVE MODELS

### 31. Debiasing
Check for: anchoring, confirmation bias, availability bias, sunk cost fallacy, loss aversion, overconfidence, narrative fallacy, affect heuristic, halo effect. If detected, re-derive from neutral starting point.

### 32. Dual-Process (Kahneman)
System 1: fast, intuitive, automatic. System 2: slow, deliberate, analytical. Know which is driving. Use System 1 for: routine, pattern-matched, low-stakes. Use System 2 for: novel, high-stakes, counter-intuitive.

### 33. Map-Territory
The map (your model) is not the territory (reality). When expectations don't match reality, the map is wrong — update it. Don't force reality to match your model.

---

## STRATEGIC MODELS

### 34. Second-Order Thinking
First order: "If I do X, what happens?" Second order: "And then what?" Third order: "And then?" Most people stop at first order. Strategy lives in second-order effects.

### 35. OODA Loop (Boyd)
Observe → Orient → Decide → Act → Loop. Speed of the loop wins. Acceptable now beats optimal later. Used for incidents, competition, fast-changing situations.

### 36. Thought Experiment
"What if [extreme condition]?" Run the scenario mentally. What breaks? What holds? Used for edge cases, architecture stress-testing, philosophical questions.

### 37. Socratic Method
Start with what's believed. Ask questions that expose edge cases or contradictions. Build understanding through 3-5 guided questions. Don't answer — let the reasoning emerge.

---

## META MODELS

### 38. Fermi Estimation
Break an unknown quantity into estimable components. Multiply. Get within an order of magnitude. Good for: feasibility checks, sizing, "is this even worth investigating?"

### 39. Model Selection (this card)
Domain + Problem Type → Framework. Use the routing table in the main SKILL.md. If unsure: DIAGNOSE for root cause, DECIDE for choices, ANALYZE for stuck/creative, RESEARCH for evidence, BROKER for deals, TACTICAL for fast, LEARN for understanding.

---

## Quick Lookup

```
"Why is this broken?"          → 5 Whys, Scientific Method, K-T
"Which option?"                → Reversibility, Regret Min, Opportunity Cost
"What could go wrong?"         → Pre-Mortem, Red Team, Inversion
"Where's the bottleneck?"      → Theory of Constraints
"How to innovate?"             → First Principles, TRIZ, Effectuation
"Can't have both"              → TRIZ (separation)
"Is this complex?"             → Cynefin
"What should we build?"        → JTBD
"What to remove?"              → Via Negativa
"Where to intervene?"          → Leverage Points
"What will I regret?"          → Regret Minimisation
"Is this argument valid?"      → Steel-Manning, Bayesian
"How much, roughly?"           → Fermi Estimation
"Fast call needed"             → OODA, Eisenhower, Pareto
"Which 20% matters?"           → Pareto
```
