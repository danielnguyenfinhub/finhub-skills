---
name: finhub-acl-compliance-auditor
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  5-mode ACL compliance auditor (ACL 573164). Audits skills, workflows, emails, Mercury ops,
  marketing, SOPs against 13 QED policies, 5 registers, Risk Matrix. RED/AMBER/GREEN verdicts
  with cited clauses. ALWAYS use for: compliance check, ACL audit, is this compliant,
  /compliance, /acl-audit, /acl-check, compliance scan, breach risk, NCCP check,
  responsible lending check, conflicts check, privacy check, data breach check, referral
  compliance, complaints check, outsourcing check, IT security check, training check,
  risk matrix check, compliance sweep, will this trigger a breach, would this be reportable,
  policy check, general conduct check, is this ASIC safe, regulatory risk check.
  Modes: SKILL, WORKFLOW, OUTPUT, PROCESS, SWEEP.
  NOT loan file BID → finhub-bid-compliance-auditor.
  NOT bank statements → finhub-documents-auditor.
  NOT MCP health → finhub-mcp-health.
  NOT skill quality → finhub-self-audit.
tags: [finhub, compliance, acl, asic, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: []
---

# ACL Compliance Auditor — Finance Hub and Networks

## Purpose

This skill is the compliance brain of the FinHub skill library. It holds the complete compliance
framework of Finance Hub and Networks Pty Ltd (ACN 644 141 613, ACL 573164) and applies it to
anything Daniel builds, sends, automates, or deploys. Every other skill operates within the
ACL's regulatory perimeter. This skill audits whether they stay inside it.

## When to Use This Skill

- Use when: "compliance check", "ACL audit", "is this compliant", "/compliance", "/acl-audit"
- Use when: "breach risk", "NCCP check", "privacy check", "referral compliance check"
- Use when: "will this trigger a breach", "is this ASIC safe", "would this be reportable"
- Use when: Quarterly testing prep, CompliFast simulation, Connective audit readiness
- Do NOT use when: BID audit on a loan file → finhub-bid-compliance-auditor
- Do NOT use when: Bank statement forensics → finhub-documents-auditor
- Do NOT use when: MCP tool health check → finhub-mcp-health
- Do NOT use when: Skill quality audit → finhub-self-audit

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `mode` | enum | ✅ Yes | SKILL / WORKFLOW / OUTPUT / PROCESS / SWEEP |
| `artifact` | string/file | ✅ Yes (except SWEEP) | The skill name, workflow spec, email text, document, or process description to audit |
| `scope` | string | ⚠️ Optional | Specific checkpoints to focus on (e.g. "RG 234 only", "privacy only") |

## Compliance Framework — 13 Policies, 5 Registers, Risk Matrix

All compiled by QED Risk Services, version 1.0, last reviewed 13 March 2026 (Docs 1-11)
or 15 April 2026 (Docs 12-13, Registers). Full policy detail in `references/policy-detail.md`.

| Doc | Title | Key Obligations (summary) |
|---|---|---|
| 1 | Compliance Programme | AS/NZ ISO 37301. Breach reporting to ASIC within 30 days (s50B). Annual certificate within 45 days of anniversary. |
| 2 | Risk Management | AS/ISO 31000. Likelihood x Consequence H/M/L. Quarterly testing. |
| 3 | Financial Resources | ASIC RG 207. Monthly management accounts. Annual audited accounts. |
| 4 | Human Resources | Reference checking 10 business days. Background checks. Semi-annual performance review. |
| 5 | Information Technology | Password >= 8 chars, mixed. 2FA where possible. Weekly backup. Auto-update. |
| 6 | Conflicts of Interest | Gifts >= $100 record, >= $300 single conflict flag. 7-year retention. |
| 7 | Outsourced Functions | Provider register. Annual review. Written agreements. |
| 8 | Credit Supervision & Training | Min Cert IV. 20 CPD hours/year. Quarterly file sample testing. |
| 9 | Complaints Handling | RG 271. Acknowledge 1 business day. IDR 30 calendar days. AFCA mandatory. |
| 10 | Compensation (PI) | Min $2M PI insurance, no exclusions for EDR, run-off >= 12 months. |
| 11 | Responsible Lending | NCCP Div 4 Ch 3, RG 209, RG 273 BID. Three-step: inquire, verify, assess. |
| 12 | Data Breach Management | NDB. 24hr internal. Contain 1hr. Assess 24hr. OAIC notify 30 days. |
| 13 | Financial Records | 7-year retention. Monthly bank reconciliation. Quarterly BAS. |

Registers: Referral (14), Conflicts (15), Breach (16), Complaints (17), Gifts (18).

HIGH-risk matrix items tested every quarter: C7 (responsible lending), C8 (disclosure),
C19 (AML/CTF), C24 (tax advice boundary), C29 (IT security), C30 (conflict on files),
C31 (conflict identification), C33 (sales supervision), C40 (SMSF advice boundary).

## Five Audit Modes

### MODE 1 — SKILL
Audit a SKILL.md against the compliance framework.
1. Read the target SKILL.md fully via view tool.
2. Extract every action the skill instructs: writes, sends, creates, discloses, recommends, collects, stores, shares, automates.
3. Map each action against all 25 checkpoints (CK-01 through CK-25).
4. Flag any action that could breach a compliance obligation.
5. Load `references/policy-detail.md` before issuing any RED verdict.

### MODE 2 — WORKFLOW
Audit a Mercury workflow, Cowork chain, or automation sequence.
Same 25 checkpoints plus:
- Status transitions triggering auto-emails: does each comply with Doc 11 disclosure?
- Automated Mercury writes: does each enforce confirm-before-amend?
- Scheduled client contact tasks: do they respect cold-calling prohibition (C12)?
- Data flowing between systems: is it encrypted and privacy-compliant (Doc 12)?

### MODE 3 — OUTPUT
Audit a specific client-facing artifact (email, landing page, social post, SMS, document).
1. Scan for ASIC RG 234 banned phrases.
2. Check required disclosures are present.
3. Check privacy compliance.
4. Check conflict disclosure where product recommendations made.
5. Check BID documentation trail if credit assistance provided.
6. Check DDO/TMD compliance if product named.

### MODE 4 — PROCESS
Audit an operational procedure or team SOP.
Map against all 13 policies plus Risk Matrix. Focus on:
- Does the process have an owner and review schedule? (Doc 1)
- Does it address relevant HIGH-risk matrix items?
- Does it include training requirements? (Doc 8)
- Does it include record-keeping obligations? (Doc 13)
- Does it include escalation to breach register if failures occur? (Doc 1 s3.8)

### MODE 5 — SWEEP
Full compliance scan across all installed skills.
1. List all skills from `/mnt/skills/user/`.
2. Run MODE 1 against each SKILL.md.
3. Produce summary matrix: Skill x Checkpoint → RED/AMBER/GREEN/NA.
4. Rank by risk. Surface top 10 issues.
5. Produce remediation priority list.
IRON RULE: SWEEP is read-only. Never modifies any skill.

## 25 Compliance Checkpoints

| CK | Checkpoint | Policy | Test |
|---|---|---|---|
| CK-01 | ASIC banned phrases | Doc 11, RG 234 | Does output contain: free, guaranteed, best, independent, save you thousands, massive savings, substantial amounts? |
| CK-02 | Credit Guide timing | Doc 11 s113 | If credit assistance discussed, is Credit Guide delivered first? |
| CK-03 | Privacy collection | Doc 12, APP 3 | Is PII collection limited to stated purpose? |
| CK-04 | Data sharing | Doc 12, APP 6 | Is client data sent to third parties? Is consent obtained? |
| CK-05 | Conflict disclosure | Doc 6 | Are lender commissions disclosed? Conflict management applied? |
| CK-06 | Mercury write safety | Doc 1 | Does skill enforce confirm-before-amend? No set_* without diff? |
| CK-07 | Client communication | Doc 11, RG 273 | Emails/SMS include required disclosures? ASIC RG 234 compliant? |
| CK-08 | Referral handling | Doc 8 s7 | 5-day receipt and 10-day contact rules enforced? Reg 14 logged? |
| CK-09 | Complaint recognition | Doc 9 | Could content constitute a complaint? Routes to complaints process? |
| CK-10 | Training boundary | Doc 8 | Does skill enable credit assistance by unqualified persons? |
| CK-11 | AML/CTF | Doc 11 D.1.3 | Identity verification enforced? AML/CTF requirements met? |
| CK-12 | Record retention | Doc 13 | Records stored in compliant locations? 7-year retention path? |
| CK-13 | Outsourcing | Doc 7 | Third-party services on outsourcing register? |
| CK-14 | IT security | Doc 5 | Sensitive data encrypted? MFA enforced? Access controls? |
| CK-15 | Financial advice boundary | C40 | SMSF/investment strategy stays within factual information? |
| CK-16 | Tax advice boundary | C24 | Property tax deductions disclaimed? General advice only? |
| CK-17 | BID compliance | Doc 11 s3.3 | Credit product recommendations document best interests? |
| CK-18 | Cold calling | C12 | No unsolicited contact with consumers who haven't requested it? |
| CK-19 | Data breach response | Doc 12 | Breach scenario enforces 24hr/1hr/7d/30d timeline? |
| CK-20 | Breach reporting | Doc 1 s3.8 | Compliance failures route to breach register? ASIC 30-day window? |
| CK-21 | Post-settlement care | Doc 11 App B | Post-settlement contacts follow 3/6/12-month schedule? |
| CK-22 | Gifts threshold | Doc 6, Reg 18 | $100 record / $300 single / $500 cumulative enforced? |
| CK-23 | PI insurance | Doc 10 | New credit activities considered against PI coverage scope? |
| CK-24 | Design & Distribution | Doc 11 s3.4 | TMD checked when recommending products? DDO notification? |
| CK-25 | Supervision evidence | Doc 8 s2.4 | Outputs have audit trail? Qualify for sample testing? |

## Verdict System

| Verdict | Meaning | Required Action |
|---|---|---|
| RED | Active or likely breach. Regulatory risk. | Remediate before deployment. Log in Breach Register if live. Consider ASIC reporting (30-day window). |
| AMBER | Potential breach under certain conditions. Gap in controls. | Remediate. Add to next quarterly compliance testing. |
| GREEN | Compliant. Controls adequate. | Document in audit trail. No action. |
| N/A | Checkpoint not applicable. | Skip. |

## Execution Steps

### Before Each Step
State: (1) what you are about to do, (2) what you expect back, (3) what you will do if different.
Verify result before continuing.

### Step 1 — Determine Mode and Load Artifact
Parse Daniel's request to identify mode (SKILL/WORKFLOW/OUTPUT/PROCESS/SWEEP).
For SKILL mode: read the SKILL.md via view tool.
For OUTPUT mode: read the artifact text.
For SWEEP: list /mnt/skills/user/.

### Step 2 — Run All Applicable Checkpoints
For each applicable checkpoint (CK-01 through CK-25), evaluate the artifact.
Mark RED/AMBER/GREEN/N/A with the specific finding per checkpoint.

### Step 3 — Load Reference Files for RED Verdicts
Before issuing any RED verdict, load `references/policy-detail.md` to confirm
against actual policy language. Do not rely on summary tables alone.

### Step 4 — Produce Audit Output

Every audit must include:

```
ACL COMPLIANCE AUDIT
Item: [what was audited]
Mode: [SKILL/WORKFLOW/OUTPUT/PROCESS/SWEEP]
Date: [AEST date]
Auditor: Claude (finhub-acl-compliance-auditor v2.0.0)

VERDICT SUMMARY: [X] RED | [X] AMBER | [X] GREEN | [X] N/A

CHECKPOINT TABLE:
| CK | Checkpoint | Verdict | Finding | Policy Clause |
|---|---|---|---|---|
| CK-01 | ASIC banned phrases | GREEN | No banned terms found | RG 234 |
...

RED ITEMS (must remediate before deployment):
[For each RED]
Finding: [specific finding]
Policy: Doc [N], Section [X], [Legislation reference]
Remediation: [specific steps, responsible person, target date]
Breach Register: [Yes/No - should this be entered in Reg 16?]
ASIC Notification: [Yes/No - does s50B apply?]

AMBER ITEMS (should remediate):
[For each AMBER]
Finding: [specific finding]
Policy: Doc [N], Section [X]
Recommendation: [specific steps]

BREACH REGISTER CONSIDERATION:
[If any RED on a live/deployed item, flag for Breach Register (Reg 16) and ASIC s50B]

NEXT ACTION: [One clear next step]
```

## Decision Trees

```
IF any RED found on a LIVE (already deployed) item
  → Flag: "This finding on a live item must be assessed for Breach Register entry
    (Reg 16) and ASIC notification under s50B within 30 days."

IF confidence on a finding is < 80%
  → Downgrade from RED to AMBER
  → Note: "Confidence below threshold - recommend QED Risk Services review"

IF SWEEP mode produces > 10 RED items
  → Surface top 10 by risk severity only
  → Note: "Full report available in references/sweep-results.md if saved"

IF Daniel asks "is this compliant?" without specifying mode
  → Infer mode from the artifact type:
     SKILL.md file → MODE 1 (SKILL)
     Email/SMS/post text → MODE 3 (OUTPUT)
     Workflow/automation spec → MODE 2 (WORKFLOW)
     Process description → MODE 4 (PROCESS)
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "mode": "SKILL | WORKFLOW | OUTPUT | PROCESS | SWEEP",
    "artifact_name": "string",
    "red_count": 0,
    "amber_count": 0,
    "green_count": 0,
    "na_count": 0,
    "breach_register_required": false,
    "asic_notification_required": false,
    "top_issue": "string",
    "steps_completed": 4
  },
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601",
    "steps_completed": 4
  }
}
```

## Self-Verification Checklist

Before returning audit output, confirm:
- [ ] All 25 checkpoints evaluated (or N/A with reason)
- [ ] Every RED verdict cites specific policy doc number, section, and legislation
- [ ] No RED issued without loading policy-detail.md to confirm
- [ ] Client PII not present in audit output (use anonymised labels only)
- [ ] This audit is read-only - no modifications made to any skill, file, or record
- [ ] Breach Register and ASIC notification flagged if RED on live item
- [ ] Output does not constitute legal advice (QED referral included if complex)

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Artifact not found | SKILL.md path invalid or file missing | Report: "Cannot locate [artifact]. Provide path or paste text directly." |
| Ambiguous mode | Artifact type unclear | Infer from context. State inference. Ask if wrong. |
| Reference file unavailable | references/policy-detail.md missing | Issue AMBER instead of RED until reference confirmed. Note the gap. |
| SWEEP returns > 50 skills | Context overflow risk | Process in batches of 10. Present batch results sequentially. |
| Confidence < 80% on finding | Insufficient evidence for RED | Downgrade to AMBER. Flag for QED Risk Services review. |

## IRON RULES

**IRON RULE:** Every RED verdict must cite the specific policy document number, section, and legislative reference. No unsupported findings. Confidence < 80% = AMBER.

**IRON RULE:** This skill is read-only and advisory. It never modifies skills, workflows, Mercury data, or outputs. Remediation requires a separate confirm-gated action.

**IRON RULE:** Client PII must never appear in audit output. Use Mercury references or anonymised labels only.

**IRON RULE:** This skill does not provide legal advice. Complex or ambiguous situations must recommend engaging QED Risk Services or legal counsel.

**IRON RULE:** SWEEP mode is read-only. Never modifies any skill.

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| "This looks compliant" without checking each checkpoint | False confidence - compliance requires systematic verification | Run every applicable checkpoint, document each finding |
| Flagging everything RED to be safe | Alarm fatigue - Daniel ignores the report | Apply verdict criteria honestly. AMBER is not RED. |
| Auditing client data instead of systems | This skill audits systems/skills/outputs, not client files | Focus on whether the skill/workflow COULD cause a breach |
| Recommending changes without citing policy | Unverifiable | Every recommendation must cite Doc [N], Section [X], legislation |
| SWEEP + changes in same session | Violates read-only IRON RULE | Audit first, present findings, remediate separately |
| Skipping CK-15/CK-16 | HIGH-risk matrix items C24, C40 | Always check tax and financial advice boundaries on assessor/marketing skills |

## Reference Files — Progressive Disclosure

Load on demand based on mode and findings:

| File | Content | Load when |
|---|---|---|
| `references/policy-detail.md` | Full 13-policy operational detail, checklists, thresholds, legislative refs | Before issuing any RED verdict |
| `references/registers-schema.md` | All 5 register field schemas, entry examples, thresholds | When auditing register compliance |
| `references/risk-matrix.md` | Full C1-C40 + R1-R37 with procedures, quarter assignments | SWEEP mode, quarterly testing prep |
| `references/connective-checklist.md` | 10+4 Connective ACL checklist items, Daniel's responses | Connective-specific audits |
| `references/contacts-and-templates.md` | AFCA/OAIC contacts, complaint form, breach response checklist | When remediation needs specific contacts |

## Memory Management

At start of each run:
1. Read `memory/preferences.md` if it exists - apply saved format preferences
2. Read `memory/environment.md` if it exists - skip confirmed setup

At end of each successful run:
1. Update `memory/run-log.md` with: timestamp, mode, artifact, RED/AMBER counts
2. If a new compliance pattern found → append to `memory/patterns.md`

## What This Skill Does NOT Do

- Does not audit individual loan files for BID compliance → finhub-bid-compliance-auditor
- Does not perform bank statement forensics → finhub-documents-auditor
- Does not assess MCP tool health → finhub-mcp-health
- Does not measure skill quality → finhub-self-audit
- Does not write or amend skills → mutual-finhub-skill-creator
- Does not provide legal advice → engage QED Risk Services or solicitor
- Does not replace CompliFast quarterly testing → prepares for and simulates it

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Policy gap analysis | daniel-thinks-v2 **DIAGNOSE** | "Identify which QED policies are breached and severity" |
| Remediation priority | daniel-thinks-v2 **TACTICAL** | "Pareto: which 20% of fixes resolve 80% of compliance risk?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, Decision Trees, Output Contract,
  Self-Verification Checklist, Error Handling table, Memory Management. IRON RULEs consolidated.
  Aligned to Genius-Tier Skill Builder standard June 2026.
