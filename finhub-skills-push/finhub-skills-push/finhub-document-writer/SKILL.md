---
name: finhub-document-writer
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  Long-form document writer for Finance Hub - proposals, BID statements, SOPs, SMSF packs,
  BDM briefs, compliance memos, AFCA responses, ACL registers, partner agreements. ALWAYS use
  when Daniel says: write a proposal, draft a BID statement, BDM brief, SOP, compliance memo,
  SMSF pack, Financial Passport brief, AFCA response, onboarding pack, incident retro, co-author
  a doc, write up [process], /doc, /proposal, /sop, /bid-statement, /brief, write this up
  properly, structured document. 3 stages: Context -> Refinement -> Reader Testing + human pass.
  Mercury context auto-pulled, ASIC RG 234+273 scanned.
  NOT emails → mutual-finhub-email-writer.
  NOT sequences → finhub-marketing-email-sequence.
  NOT submission notes → finhub-loan-submission-writer.
  NOT legal agreements → finhub-legal-agreement-writer.
  NOT pages → finhub-marketing-page-builder.
  NOT team updates under 1 page → finhub-internal-comms.
tags: [finhub, document, writing, compliance, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, create_file, str_replace, view, present_files]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---

# FinHub Document Writer

Three-stage workflow for long-form Finance Hub documents. Use when the deliverable is a
structured document a human will read end-to-end.

## When to Use This Skill

- Use when: "write a proposal", "BDM brief", "compliance memo", "SMSF pack", "AFCA response"
- Use when: "/doc", "/proposal", "/sop", "/bid-statement", "/brief", "structured document"
- Use when: "write up [process]", "co-author a doc", "onboarding pack", "incident retro"
- Do NOT use when: Single client email → mutual-finhub-email-writer
- Do NOT use when: Email sequence/drip → finhub-marketing-email-sequence
- Do NOT use when: Loan submission 6-task pack → finhub-loan-submission-writer
- Do NOT use when: Binding legal agreement → finhub-legal-agreement-writer
- Do NOT use when: HTML landing page → finhub-marketing-page-builder
- Do NOT use when: Team update under 1 page → finhub-internal-comms

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `track` | enum | ✅ Yes | client / team / lender / partner_regulator |
| `audience` | string | ✅ Yes | Who reads this (one person or role) |
| `intended_outcome` | string | ✅ Yes | What they should do or decide after reading |
| `length_target` | string | ⚠️ Optional | 1 page / 3 pages / 10+ pages |
| `mercury_uuid` | string | ⚠️ Optional | Client or opportunity UUID for auto-population |

## Four Tracks

1. **Client** — proposals, Financial Passport briefs, SMSF LRBA packs, fixed rate break-even letters
2. **Team** — SOPs, onboarding packs, process docs, incident retros, Cowork task specs
3. **Lender / BDM** — BDM pre-meeting briefs, lender policy asks, BID statements
4. **Partner / Regulator** — Connective compliance submissions, ACL registers, referral agreements, AFCA responses

---

## Stage 1 — Context Gathering

Ask Daniel these 5 questions to anchor the doc:
1. Track — client / team / lender / partner/regulator?
2. Audience — who reads this?
3. Intended outcome — what should they do or decide after reading?
4. Length target — 1 page / 3 pages / 10+ pages?
5. Mercury context — client UUID or opportunity UUID?

Then: "Dump everything you know. Don't organise it. I'll structure it next."

**If Mercury UUID supplied:**
Call `MERCURY CRM V3 MCP:get_client_full_profile` or `MERCURY CRM V3 MCP:get_opportunity_full`.
Populate doc scaffold with verified client details. Never invent UUIDs or client data.

**If Google Drive template exists:**
Call `DANIEL- GOOGLE WORKSPACE:docs_read` on the template doc ID. Follow the template structure.

**If editing an existing Google Doc:**
Fetch current state via `DANIEL- GOOGLE WORKSPACE:docs_read`, then propose edits.
Never overwrite wholesale without showing a diff first.

---

## Stage 2 — Structure + Refinement

Propose a section map based on the track. Confirm with Daniel. Adjust. Build section-by-section:

For each section:
- Ask 3-5 clarifying questions
- Brainstorm 5-15 points (based on complexity)
- Curate (Daniel picks keep/remove/combine)
- Draft - use str_replace on the working file
- Iterate - surgical edits only, never reprint whole doc

After 3 rounds with no substantial changes: ask if anything can be removed.

---

## Stage 3 — Reader Testing + Humanisation

**Pass 1 — Reader stress-test:**
Predict 5-10 questions a fresh reader would ask:
- Does the reader understand the recommendation without the author present?
- Can a reader new to the client find key figures (loan amount, LVR, servicing)?
- Are all acronyms defined on first use (LVR, LMI, BID, NALI, FP, CDR)?
- Is there a single clear next step?
- Do numbers reconcile across sections?

Fix gaps. Loop back to Stage 2 for problem sections.

**Pass 2 — Human-writer pass:**
Run through human-writer skill's 9-pattern AI-marker strip: em dashes, rule-of-three lists,
"it's not just X it's Y" constructions, sycophantic openers, question restating, "in conclusion"
openers, perfectly even rhythm, missing contractions, and 9 AI-marker words (delve, leverage,
robust, nuanced, comprehensive, holistic, paradigm, game-changer, straightforward).
Apply corrections silently. Show change log only if Daniel asks.

---

## Stage 4 — Output

| Track | Default format | Alternative |
|---|---|---|
| Client | .pdf (immutable) | .docx if client requested editable |
| Team | Google Doc (collaborative) | .md in FinHub repo |
| Lender / BDM | .pdf (email attachment) | Google Doc if lender prefers link |
| Partner / Connective | .pdf + cover email | Google Doc with explicit share permissions |

For .docx/.pdf: route through the docx or pdf public skill with FinHub design tokens.
For Google Doc: use `DANIEL- GOOGLE WORKSPACE:docs_write` + batch update.
Finish with `present_files`.

---

## ASIC + Compliance Envelope

Every section scanned against `references/asic-banned-phrases.md` before considered draft-complete.

- **Client proposals:** BID (RG 273) 10-point checklist must be addressable from content
- **Compliance memos:** Cite actual regulation, not paraphrase
- **SMSF docs:** NALI risk flagged; PCG 2016/5 safe harbour rate referenced (verify current FY rate before drafting - rate resets annually based on RBA May Indicator Lending Rate)
- **BID statements:** All 10 RG 273 points addressed; alternatives actually considered and documented
- **AFCA responses:** Acknowledge complaint within 1 business day standard; 30-day resolution target; cite AFCA complaint ID

**IRON RULE:** ACL 573164 is the primary licence reference on all documents dated 25 February 2026 or later. Connective ACL 389328 referenced as aggregation partner. Pre-25 Feb 2026 documents reference CR 369168 under Connective ACL 389328.

---

## Decision Trees

```
IF Mercury UUID supplied
  → Pull full profile/opp from Mercury V3. Populate doc with verified data.
  → If pull fails: report failure. Ask Daniel to provide data manually.

IF SMSF LRBA content in scope
  → HARD STOP: Flag NALI risk. Verify current PCG 2016/5 safe harbour rate.
  → Get Daniel's explicit sign-off before drafting.

IF Connective compliance submission or ACL register
  → Confirm before any write: "Confirm? (y/n)"

IF overwriting existing Google Doc
  → Show diff first. Get approval. Never overwrite wholesale.

IF doc track is unclear
  → Ask the 5 context questions before drafting anything.
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "track": "client | team | lender | partner_regulator",
    "format": "pdf | docx | google_doc | md",
    "sections_drafted": 0,
    "human_writer_pass": true,
    "compliance_scan": true,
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

Before delivering the document:
- [ ] All 5 context questions answered before drafting started
- [ ] Mercury data pulled from live V3 (not invented)
- [ ] Section-by-section build - not one-shot dump
- [ ] ASIC banned phrases scanned and cleared
- [ ] Human-writer 9-pattern pass completed
- [ ] Reader stress-test: 5-10 questions identified and answered
- [ ] Numbers reconcile across sections
- [ ] Single clear next step present
- [ ] Correct ACL reference for document date (ACL 573164 post 25 Feb 2026)
- [ ] ASIC footer on final page of client-facing docs

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Mercury UUID not found | get_client_full_profile fails | Report: "Mercury record not found for [UUID]. Provide client data manually." |
| Google Doc template missing | docs_read fails | Proceed without template. Use standard section scaffold for the track. |
| SMSF LRBA scope detected | Content touches SMSF LRBA | Hard stop. Flag NALI. Verify safe harbour rate. Get explicit sign-off. |
| Compliance scan finds banned term | ASIC term detected | Remove/replace term. Note in change log. |

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Dumping whole doc in one response | Daniel can't iterate section-by-section | Build section by section, confirm each before next |
| Inventing Mercury UUIDs or client data | Fabricated data in proposals is catastrophic | Pull from Mercury or ask Daniel |
| Skipping human-writer pass | Output reads as AI-generated | Always run 9-pattern strip before delivery |
| Mixing ACL references across dates | Compliance audit failure | Pre-25 Feb 2026 = CR 369168. Post = ACL 573164 |
| Writing SMSF LRBA without NALI flag | NALI risk is irreversible | Hard stop on any SMSF LRBA content |
| Overwriting Google Doc without diff | Data loss | Always show diff first |

## Memory Management

At start of each run:
1. Read `memory/preferences.md` - apply any saved format preferences per track

At end of each successful doc:
1. Note doc type, track, format to `memory/run-log.md`

## MCP Tool Manifest

```
REQUIRED (context pull):
- MERCURY CRM V3 MCP: get_client_full_profile, get_opportunity_full, get_customer (read-only)
- DANIEL- GOOGLE WORKSPACE: docs_read, docs_write (account=daniel)

NEVER CALLED:
- Mercury write tools (create_*, update_*, set_*) - this skill is read-only on Mercury
```

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Argument structure | daniel-thinks-v2 **RESEARCH** | "MECE: structure the document's argument — what are the exhaustive, non-overlapping sections?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, When-to-Use, Inputs table,
  Decision Trees, Output Contract, Self-Verification Checklist, Error Handling table,
  Memory Management. MCP refs: FINHUB-GOOGLE-WORKPLACE-MCP → DANIEL- GOOGLE WORKSPACE.
  finhub-legal-agreement-drafter → finhub-legal-agreement-writer throughout.
- 11/06/2026 - Mercury V3 migration.
