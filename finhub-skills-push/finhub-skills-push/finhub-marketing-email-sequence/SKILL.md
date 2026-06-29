---
name: finhub-marketing-email-sequence
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  All-in-one email sequence composer for Finance Hub. Designs, writes, and humanises
  multi-email sequences for ANY client situation - leads, rate alerts, doc chase,
  post-settlement, anniversary, birthday, win-back, referral, drips.
  Absorbs mutual-finhub-email-writer + human-writer standards. ALWAYS use for:
  email sequence, sequence for [client], multi-email flow, 3-step follow-up,
  nurture, drip, email series, re-engagement, win-back, cold outreach, doc chase,
  appointment drip, birthday flow, rate alert, settlement countdown,
  post-settlement, welcome sequence, sequence:, drip:.
  NOT for single emails → mutual-finhub-email-writer.
  NOT for social media → finhub-social-media-manager.
  NOT for campaign execution → finhub-campaign-executor.
tags: [finhub, email, sequence, marketing, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, create_file, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---

# FinHub Email Sequence Composer v4.0

All-in-one orchestration layer for every multi-touch email sequence at Finance Hub.
Designs for any situation, writes to FinHub standards, humanises before output.

**Absorbs (do not re-read separately):**
- `mutual-finhub-email-writer` - AIDA, Cialdini, Voss, ASIC RG 234, HTML template, signature, pre-send check
- `human-writer` - 9-pattern AI-marker strip, runs silently on every email

## When to Use This Skill

- Use when: "email sequence", "sequence for [client]", "multi-email flow", "3-step follow-up"
- Use when: "nurture", "drip", "re-engagement", "win-back", "doc chase", "appointment drip"
- Use when: "rate alert", "settlement countdown", "post-settlement", "welcome sequence"
- Do NOT use when: Single email → mutual-finhub-email-writer
- Do NOT use when: Social media post → finhub-social-media-manager
- Do NOT use when: Campaign execution (send to list) → finhub-campaign-executor

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `situation` | string | ✅ Yes | What triggered the sequence (reason) |
| `recipient` | string | ⚠️ Optional | Name, EN or VI, relationship stage |
| `goal` | string | ⚠️ Optional | What action should the sequence drive? Default: book a discovery call |
| `email_count` | number | ⚠️ Optional | Number of emails. Auto-suggested from situation if not specified. |
| `mercury_uuid` | string | ⚠️ Optional | Client or opp ID for data enrichment |

---

## Step 1 — Intake

Capture before designing. If Daniel gives enough context, proceed and state assumptions inline.
If situation genuinely unclear: ask ONE question, not five.

---

## Step 2 — Situation Library

| Situation | Emails | Timing | Goal |
|---|---|---|---|
| New Enquiry / Referral | 3 | Day 0 / 3 / 7 | Book discovery call |
| Appointment Confirmation | 2 | Day 0 / Day before | Confirm + prep |
| Post-Appointment Follow-Up | 2-3 | Day 1 / 4 / 10 | Move to doc collection |
| Doc Chase | 2-3 | Day 0 / 3 / 7 | Get outstanding docs in |
| Pre-Approval Issued | 2 | Day 0 / Day 14 | Keep warm, property hunt |
| Settlement Countdown | 3 | Day -14 / -7 / -1 | Manage expectations |
| Post-Settlement Welcome | 3 | Day 0 / 14 / 30 | Nurture, activate FP |
| Fixed Rate Expiry | 3 | 90d / 60d / 30d before | Rate review appointment |
| IO Expiry Alert | 3 | 90d / 60d / 30d before | Review appointment |
| Mortgage Review (12/24/36M) | 2-3 | Month trigger / +14d | Equity or rate review |
| Rate Review (above market) | 2-3 | Day 0 / 7 / 21 | Refinance conversation |
| Win-Back / Stale Lead | 2-3 | Day 0 / 14 / 30 | Re-engage or close |
| Referral Thank-You + Nurture | 2 | Day 0 / 30 | Acknowledge + stay warm |
| Birthday Outreach | 1 | DOB month | Relationship maintenance |

For Mercury-status-specific sequences: read `references/sequences-by-status.md`.

---

## Step 3 — Sequence Design

Define skeleton before writing any email:

```
Sequence name:    [descriptive name]
Situation:        [what triggered this]
Recipient:        [name / EN or VI / relationship stage]
Emails:           [N]
Timing:           [Day X for each email]
Business goal:    [one sentence]
CTA per email:    [one per email]
Exit condition:   [what stops the sequence mid-flight]
Mercury link:     [opp_id or status if Mercury-triggered]
VI variant:       [yes / no]
```

Exit conditions (every sequence must have at least one):
1. Reply received → broker manual takeover
2. Appointment booked → stop sequence
3. Status change in Mercury → sequence superseded
4. Sequence complete → cold-archive or move to next
5. Unsubscribe / DND flag → instant stop
6. Hardship or declined signal → broker alert, no auto-sends

---

## Step 4 — Writing Rules (absorbed from mutual-finhub-email-writer)

Non-negotiables per email:
1. First-person as Daniel Nguyen. Output the email - never "here's a draft."
2. AIDA structure (Attention → Interest → Desire → Action)
3. ONE CTA per email. Never more.
4. 150-250 words body. Short paragraphs (1-3 lines). No bullets in client body.
5. ASIC RG 234: No banned phrases (free, guaranteed, best, independent, save you thousands)
6. HTML mandatory: full FinHub template
7. Signature: exact block (see below)
8. AEST timezone on all dates and times. Never UTC.

**Attention:** Contextual opening - reference a real trigger. Never generic.
**Interest:** One insight the reader didn't have 30 seconds ago. Numbers beat adjectives.
**Desire:** Frame benefit conditionally (ASIC-safe). "You may be eligible to..." not "You will save X."
**Action:** One specific, low-friction next step.

---

## Step 5 — Human-Writer Gate (silent)

Before output, run 9-pattern AI-marker strip:
em dashes, rule-of-three lists, "it's not just X it's Y" constructions, sycophantic openers,
question restating, "in conclusion" openers, even sentence rhythm, missing contractions,
9 AI-marker words (delve, leverage, robust, nuanced, comprehensive, holistic, paradigm,
game-changer, straightforward). Apply corrections silently.

---

## Step 6 — Output Format

Each email gets:
- Subject line (A/B variants if sequence > 2 emails)
- Pre-header text
- Full HTML body with FinHub template
- Tracking pixel before `</body>`: `<img src="https://track.finhub.net.au/track.php?id=[contact_id]&c=[sequence-slug]-[email-N]&r=[client_email]" width="1" height="1" />`
- Mercury CC: `mercury_xxx@connective.com.au` (from `find_opp_forward_email`)

**Signature (exact, every email):**
```
Kind regards,
Daniel Nguyen
Finance Hub and Networks
Mob: 0430 11 11 88
Email: daniel@finhub.net.au
W: https://finhub.net.au/campaign-main/danielnguyen/
```

---

## Decision Trees

```
IF situation matches Situation Library row exactly
  → Start from that template. State which template used.

IF situation doesn't match any row
  → Design from first principles using Step 3 rules.

IF Mercury UUID provided
  → Pull client data via MERCURY CRM V3 MCP:get_client_full_profile
  → Personalise subject lines and body with real client context

IF Mercury status indicates auto-fire emails already sent
  → Flag overlap risk. "Mercury auto-fires on [status]. Double-touch risk. Proceed?"

IF VI variant requested
  → Write EN first. Then Vietnamese via Anh/Chi respectful register.
  → EN lender terminology in parentheses on first VI mention.
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "situation": "string",
    "email_count": 0,
    "timing": ["Day 0", "Day 3"],
    "cta_per_email": ["string"],
    "exit_conditions": ["string"],
    "mercury_enriched": false,
    "vi_variant": false,
    "tracking_pixels": true,
    "mercury_cc": true,
    "human_writer_pass": true,
    "steps_completed": 6
  },
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601",
    "steps_completed": 6
  }
}
```

## Self-Verification Checklist

Before delivering the sequence:
- [ ] Situation skeleton defined before any email written
- [ ] Exit conditions declared
- [ ] ASIC RG 234 scan clean on all emails
- [ ] ONE CTA per email (not multiple)
- [ ] Tracking pixel on every email before </body>
- [ ] Mercury CC on every email
- [ ] Exact signature block on every email
- [ ] Human-writer 9-pattern strip completed silently
- [ ] Auto-fire status cross-checked (no double-touch risk)
- [ ] Timing is relative (Day 0, Day 3) not absolute dates

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Situation unclear | Cannot identify from Daniel's input | Ask ONE question: "What triggered this sequence and what should the client do?" |
| Mercury data unavailable | get_client_full_profile fails | Proceed without Mercury enrichment. Note generic personalisation used. |
| Mercury auto-fire overlap | Status triggers auto-send | Flag overlap. Ask Daniel to confirm before proceeding. |

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Sending without tracking pixel | Opens can't be tracked | Every email must include tracking pixel before </body> |
| Overlapping Mercury auto-fire statuses | Double-touchpoint | Cross-reference auto-fire list before scheduling |
| Identical subject lines across sequence | Looks spammy, triggers filters | Vary: different hooks, lengths, urgency levels |
| Hardcoding send dates | Breaks when start date shifts | Use relative intervals (Day 0, Day 3, Day 7) |
| Missing Mercury CC | Breaks audit trail | Every email CCs Mercury emailId. No exceptions. |

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Sequence strategy | daniel-thinks-v2 **TACTICAL** | "OODA: given the client situation, what's the right sequence cadence and escalation pattern?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, When-to-Use, Inputs table,
  Decision Trees, Output Contract, Self-Verification Checklist, Error Handling table.
  Core Situation Library, AIDA rules, and human-writer gate preserved verbatim.
- 11/06/2026 - Mercury V3 migration.
