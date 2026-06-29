---
name: finhub-campaign-executor
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  Campaign execution orchestrator for Finance Hub. Chains the full campaign flow: build Mercury
  contact list, draft email sequence, generate content pack (EN/VI), publish to GBP + Facebook +
  WordPress. Confirm gate before every publish and send.
  ALWAYS use for: execute campaign, run the campaign, launch campaign, /execute, /campaign-exec,
  go live with [campaign], run the FR expiry campaign, send the rate alert, run end-to-end,
  full campaign execution, publish everything, send the campaign, launch outreach.
  NOT for planning → finhub-marketing-campaign-plan.
  NOT for content only → finhub-marketing-draft-content.
  NOT for sequences only → finhub-marketing-email-sequence.
  NOT for social only → finhub-social-media-manager.
tags: [finhub, campaign, marketing, email, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE, FINHUB- GOOGLE BUSINESS PAGE, FINHUB-WORDPRESS MCP]
---

# Campaign Executor

Campaign execution orchestrator. Chains 4 skill workflows in sequence with confirm gates
before every publish and send action.

## When to Use This Skill

- Use when: "execute campaign", "run the campaign", "launch campaign", "/execute"
- Use when: "go live with [campaign]", "run the FR expiry campaign", "send the rate alert"
- Use when: "full campaign execution", "publish everything", "run end-to-end"
- Do NOT use when: Campaign planning only → finhub-marketing-campaign-plan
- Do NOT use when: Content only → finhub-marketing-draft-content
- Do NOT use when: Email sequence only → finhub-marketing-email-sequence
- Do NOT use when: Social only → finhub-social-media-manager

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `campaign_type` | enum | ✅ Yes | fr_expiry / io_expiry / pa_expiry / anniversary / birthday / stale_leads / rate_review / post_settlement / client_portal / custom |
| `email_count` | number | ⚠️ Optional | 1-3 emails in sequence. Default: 1 (single), or infer from campaign type |
| `date_range` | string | ⚠️ Optional | Filter window (e.g. "expiring in next 60 days") |

## ⚑ IRON RULE: Confirm gate before EVERY publish and EVERY send. No batch sends without approval.

---

## Execution Steps

### Before Step 1
State: (1) what you are about to do, (2) what you expect back, (3) what you will do if different.

### Step 1 — Clarify Campaign Scope

From Daniel's request, identify:
- Campaign type (see list above)
- Date range or filter (e.g. "FR expiring next 60 days")
- Sequence length: single email or 2-3 email sequence

If ambiguous: ask ONE clarifying question. Then proceed.

### Step 2 — Build Audience

| Campaign Type | Mercury V3 Tool |
|---|---|
| FR expiry | build_contact_list (fr_expiry segment) |
| IO expiry | build_contact_list (io_expiry segment) |
| PA expiry | build_contact_list (pa_expiry segment) |
| Anniversary | build_contact_list (anniversary segment) |
| Birthday | build_contact_list (birthday segment) |
| Stale leads | build_contact_list (stale_lead segment) |
| Rate review | build_contact_list (rate_review segment) |
| Post-settlement | build_contact_list (settled 8.1-9.5, contact-gap) |
| Client Portal | build_contact_list (settled, 45+ days) |

Apply defaults: exclude_dnd=true, exclude_no_email=true, isDeleted=false.
Deduplicate by contact_id. Keep most relevant opp per contact.
For each contact (max 30): call `MERCURY CRM V3 MCP:find_opp_forward_email` to get Mercury CC emailId.

Show Daniel: "[X] matched → [Y] after filter → [Z] with Mercury CC." List top 5 for spot-check.
Wait for confirm before proceeding.

### Step 3 — Draft Email Sequence (delegate to finhub-marketing-email-sequence)

Single email campaigns: 1 email.
Multi-email campaigns: 2-3 with timing:
- Email 1: Day 0 - Hook/awareness
- Email 2: Day 3-5 - Value/detail
- Email 3: Day 7-10 - CTA/urgency

Apply to ALL emails: ASIC RG 234 (no banned terms), one CTA, Daniel's signature, FinHub HTML template, tracking pixel, Mercury CC emailId.

Show Daniel all email drafts. Wait for approval per email.

### Step 4 — Generate Content Pack (delegate to finhub-marketing-draft-content)

5-piece content pack:
1. Facebook post EN (long-form)
2. Facebook post VI (culturally adapted)
3. NotebookLM video script
4. Video description EN
5. Video description VI

Order of Thinking (Core → Simple → Benefit → CTA). ASIC RG 234. Written AS Daniel.
Show Daniel. Wait for approval.

### Step 5 — Publish Social (confirm gate per channel)

On content approval, publish with individual confirm gates:

**A. GBP POST**
Call `FINHUB- GOOGLE BUSINESS PAGE:create_post` with:
- account_id: "100661924370249836528"
- location_id: "14811758375023826117"
- summary: [EN content, max 1500 chars]
Show preview → wait for "y" → publish.

**B. WORDPRESS BLOG POST**
Call `FINHUB-WORDPRESS MCP:create_post` with:
- title: [blog title]
- content: [full blog HTML]
- status: "draft" (Daniel publishes manually, or approves "publish")
Show preview → wait for "y" → create.

### Step 6 — Send Emails (confirm gate, then batch)

Show Daniel the final send summary:
```
READY TO SEND:
  [X] contacts x [Y] emails = [Z] total sends
  Email 1: [subject] - sending now
  Email 2: [subject] - scheduled Day [X]
  Email 3: [subject] - scheduled Day [X]

  Reply "send all", "send email 1 only", or "cancel".
```

On approval, for Email 1 (send now):
For each contact (max 30):
Call `DANIEL- GOOGLE WORKSPACE:gmail_send` with:
- to: [client email]
- cc: [Mercury emailId]
- subject: [from Step 3]
- body: [HTML with tracking pixel]
- account: daniel

For Emails 2-3: Output Cowork task spec for each future email if Daniel wants automation.

Cap: 30 emails per run. If audience >30, send first 30 and note remainder.

### Step 7 — Post Summary to Google Chat

Call `DANIEL- GOOGLE WORKSPACE:chat_ops` with:
- space_id: "spaces/AAAAscVu2NA"
- action: send_message
- message:
```
CAMPAIGN EXECUTED - [campaign name] - [date AEST]
Audience: [X] contacts | Emails sent: [Y]
Sequence: [Z] emails
Social: GBP [PASS/FAIL] | WordPress [PASS/FAIL]
Follow-up emails: [scheduled dates or "N/A"]
```

## Decision Trees

```
IF campaign type not specified
  → Ask ONE question: "What type of campaign? (FR expiry / rate review / post-settlement / other)"

IF audience > 30 contacts
  → "Audience is [X] contacts. Cap is 30 per run. Send first 30 and note remainder? (y/n)"

IF any publish fails (GBP/WordPress)
  → Log failure. Continue to next channel. Surface in final report. Do not abort.

IF email send fails for specific contact
  → Log failure. Skip to next contact. Do not retry same contact.

IF Daniel approves content but rejects social publish
  → Skip social step. Continue to email send.
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "campaign_type": "string",
    "audience_count": 0,
    "emails_sent": 0,
    "social_published": {"gbp": true, "wordpress": true},
    "sequence_length": 0,
    "steps_completed": 7
  },
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601",
    "steps_completed": 7
  }
}
```

## Self-Verification Checklist

Before any send or publish:
- [ ] Audience filtered: isDeleted=false, exclude_dnd=true, exclude_no_email=true
- [ ] Max 30 contacts per run enforced
- [ ] All email content has: ASIC RG 234 clearance, one CTA, signature, tracking pixel, Mercury CC
- [ ] Confirm gate completed for each channel before publishing
- [ ] Confirm gate completed before email send batch
- [ ] Failed sends/publishes logged and surfaced in report (not silently skipped)

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Mercury list build fails | build_contact_list errors | Report failure. Ask Daniel to provide list manually or retry. |
| Email draft fails | finhub-marketing-email-sequence errors | Report failure. Ask Daniel to provide email content directly. |
| Social publish fails | GBP or WordPress errors | Log. Continue to next channel. Surface in report. |
| Email send fails per contact | Gmail send error | Log. Skip to next contact. Do not retry. |
| Content has ASIC banned term | Detected in Step 3-4 | Remove/replace term. Show correction. Re-present for approval. |

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Skipping confirm gate before publish/send | Bulk sends are irreversible | Every publish and every send batch requires explicit Daniel confirmation |
| Sending to DNM or isDeleted contacts | Privacy violation, bounce damage | Always filter isDeleted=false AND excludeDoNotMail |
| Publishing without content preview | Errors or banned terms go live | Preview all content before each platform publish |
| Retrying a failed send with same inputs | May double-send to partial batch | Log failure, skip to next, surface in report |
| Running all steps without gates | Daniel loses visibility, can't intervene | Distinct stages with confirm gates throughout |

## Memory Management

At start of each run:
1. Read `memory/preferences.md` - apply any saved campaign defaults

At end of each run:
1. Append campaign summary to `memory/run-log.md`

## MCP Tool Manifest

```
REQUIRED:
- MERCURY CRM V3 MCP: build_contact_list, find_opp_forward_email
- DANIEL- GOOGLE WORKSPACE: gmail_send, chat_ops (account=daniel)
- FINHUB- GOOGLE BUSINESS PAGE: create_post
- FINHUB-WORDPRESS MCP: create_post

DELEGATED TO SKILLS:
- finhub-marketing-email-sequence (Step 3)
- finhub-marketing-draft-content (Step 4)
```

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Campaign triage | daniel-thinks-v2 **TACTICAL** | "Pareto: which campaign elements will drive 80% of the result?" |
| Audience strategy | daniel-thinks-v2 **ANALYZE** | "JTBD: what job are these clients hiring this campaign to do?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, When-to-Use, Inputs table,
  Decision Trees, Output Contract, Self-Verification Checklist, Error Handling table,
  Memory Management. MCP refs: Gmail/Chat → DANIEL- GOOGLE WORKSPACE. V2 fallbacks demoted.
- 11/06/2026 - Mercury V3 migration.
