---
name: finhub-loan-submission-writer
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  6-task BID-compliant loan submission notes writer — three audience registers (client, compliance auditor, lender credit assessor) from raw client docs + lender policy. ASIC RG 273 + RG 209 enforced. ALWAYS use when Daniel says: write submission notes, 6-task pack, BID notes, broker notes, submission writer, loan application notes, pre-lodgement notes, write the notes for this file, compliance notes, credit assessor notes, submission pack, /submission-notes, /loan-notes, /6-task, write task 5, broker notes summary, write the pack for [lender], submission commentary, note writer. Outputs .docx. Delegates to finhub-income-processor, finhub-documents-auditor, [lender]-credit-assessor. NOT lender policy alone → [lender]-credit-assessor. NOT BID audit → finhub-bid-compliance-auditor. NOT emails → mutual-finhub-email-writer. NOT generic docs → finhub-doc-coauthoring.
tags: [finhub, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---
# FinHub Loan Submission Writer

Purpose: Take raw client documentation and a target lender policy, and produce a complete 6-task BID-compliant submission notes package. This is the "writer" layer — it assumes docs have been collected and possibly renamed, and outputs the narrative documentation that accompanies the loan application to lodgement.

**Compliance pinned:**
- ASIC RG 273 — Best Interests Duty (BID)
- ASIC RG 209 — Responsible Lending Obligations (RLO)
- Connective BID framework
- Finance Hub ACL 573164

---

## Step 0 — Document Discovery (runs first, every invocation)

This skill operates autonomously on documents — uploaded files, folders, or Desktop Commander paths. It does NOT wait for interactive uploads. Read everything, then write.

### 0.1 Locate documents

Check all available sources in this order:

1. **Uploaded files** — scan `/mnt/user-data/uploads/` for any files in context
2. **Folder path provided** — if Daniel provides a local path (e.g. `/Users/daniel/Documents/ClientName/`), use Desktop Commander `list_directory` to enumerate all files, then `read_file` each one
3. **Google Drive folder** — if Daniel provides a Drive folder ID or link, use `FINHUB-GOOGLE:list_docs_in_folder` or `search_drive_files` to find docs, then `get_drive_file_content` to read each
4. **Mercury opportunity** — if a UUID or client name is provided, pull context via `get_opportunity_full` and check for linked documents

### 0.2 Read every document

Open and read every file found. Do not guess content from filenames — read the actual content.

**By file type:**
- `.pdf` — extract text. If scanned/image-based, note "OCR required — manual review needed"
- `.docx` / `.doc` — read content via Desktop Commander `read_file` or the `docx` skill
- `.xlsx` / `.csv` — read tabular data, look for income schedules, expense breakdowns
- `.jpg` / `.png` — note as image file, flag if it appears to be a scanned document needing OCR
- `.txt` / `.html` — read directly

### 0.3 Classify documents

After reading, classify each document into the input categories below. Build a document inventory before writing any tasks:

```
DOCUMENT INVENTORY
==================
[✓] Client questionnaire / fact-find: [filename]
[✓] Bank statements: [filename(s)] — [date range]
[✓] Income docs: [filename(s)] — [type: payslip/tax return/NOA/BAS]
[✓] Lender policy / checklist: [filename]
[✗] Product comparison: NOT FOUND
[✓] Contract of Sale: [filename]
[—] Mercury opp: [UUID if available]
```

> **⚑ IRON RULE:** Read every document before writing any task. Do not skip files. Do not guess content from filenames. If a file cannot be read (corrupt, password-protected, unsupported format), log it as UNREADABLE and continue with remaining docs.

### 0.4 Inputs required

| Input | Required? | Source |
|---|---|---|
| Client questionnaire / fact-find | YES | File in folder, uploaded doc, or Mercury opp |
| Bank statements (primary account, 3 months min) | YES | PDF in folder or uploaded |
| Income docs (payslips, tax returns, NOA, BAS) | YES | PDF in folder or uploaded |
| Lender credit policy or application checklist | YES | PDF in folder, uploaded, or skill reference |
| Product comparison / rate sheet | YES for Task 2 | File in folder or broker-provided |
| Contract of Sale | If purchase | PDF in folder or uploaded |
| Mercury opportunity UUID | Optional | For auto-pull of client data |

If any required input is missing after document discovery, list what's missing and stop. Do not fabricate or assume.

---

## Step 1 — Core Operating Principle

1. **Analyze the core reason.** Daniel needs submission-ready notes for a specific client + lender combination. Identify: client name(s), loan purpose, target lender, loan amount, LVR, income type(s), any known policy exceptions.
2. **Select the best tools.** Chain: this skill writes the narrative. Delegate income analysis to `finhub-income-processor`. Delegate bank statement forensics to `finhub-documents-auditor`. Cross-check lender alignment via `[lender]-credit-assessor` if attached policy provided.
3. **Self-check.** Before returning, ask: "If ASIC audited this file tomorrow and a credit assessor reviewed it today, would both be satisfied?" If no, flag what's missing.

---

## Audience Register Rules

These are non-negotiable. Every sentence must match its target reader.

**Tasks 1 & 2 — CLIENT**
- Address client by first name(s): "John and Jane, based on our conversation..."
- Plain English. No jargon without explanation.
- Educational tone — explain WHY, not just WHAT.
- Warm, personal, Daniel's voice.
- ASIC RG 234 banned phrases blocked.

**Tasks 3 & 4 — COMPLIANCE AUDITOR**
- Objective, forensic, third-person.
- Every claim evidence-cited: "Per bank statement dated [date], page [X]..."
- Calculations shown with working.
- ASIC verification rules applied explicitly.
- No persuasion. Facts only.

**Tasks 5 & 6 — LENDER CREDIT ASSESSOR**
- Professional finance terminology.
- Structured per standard broker submission templates.
- Analytical and persuasive — build the case for approval.
- Mitigations for every weakness, minimum 5.
- Policy clause references where arguing exceptions.

> **⚑ IRON RULE:** Never mix audience registers. Task 1 text must never read like Task 3. Task 5 must never read like Task 1. If a section starts sounding like the wrong audience, rewrite it before output. No exceptions.

---

## Task 1: Summary of Customer Credit Requirements and Loan Proposal
**[Audience: CLIENT — write directly to them using their first names]**

Four sections, all in client-facing language:

### 1.1 Client Goals and Objectives
- Short-term and long-term objectives stated in the client's own words
- How conflicting goals were prioritised (if applicable)
- Example: "You want to purchase your first home before the end of this year, and your longer-term goal is to pay off the loan before retirement at 65."

### 1.2 Client Loan Requirements
- Specific product features requested, ranked by client priority
- Fixed vs variable, offset, redraw, split, IO period, extra repayments
- Example: "Your top priority is having an offset account to park your savings, followed by the flexibility to make extra repayments without penalty."

### 1.3 Client Exit Strategy
- How the client intends to repay the loan in full
- Mandatory if loan term extends into retirement age
- Mandatory if Interest-Only loan — document the reversion plan
- Example: "You plan to sell the property if needed, and your superannuation balance at retirement is projected to cover the remaining balance."

### 1.4 Foreseeable Changes & Rate Buffers
- Document any foreseeable changes discussed (maternity leave, retirement, end of fixed rate, job change)
- Mitigation note for each: how capacity to repay is maintained
- Rate buffer scenario: "If rates increased by 3%, your repayments would increase to $X per month. You confirmed you can absorb this because..."

---

## Task 2: Final Product Recommendations & Justification
**[Audience: CLIENT — write directly to them using their first names]**

Uses the "Priority Pyramid": Policy → Features → Cost.

### 2.1 Compare Options
- Side-by-side comparison of top 2–3 products (rate, fees, features)
- Explicit confirmation that the lowest-cost option was presented
- If lowest-cost was not recommended, justify WHY in plain language

### 2.2 Policy & Cost Justification
- Reference the attached lender policy specifically
- Explain why this lender was chosen over alternatives
- Example: "Although Lender A offered a lower rate, their policy does not accept overtime income for casual employees, which applies to your situation."

### 2.3 Client Education
- Document how pros and cons were explained
- Offset vs redraw cost trade-off
- Fixed vs variable flexibility trade-off
- State: "You confirmed you understood these trade-offs."

### 2.4 Conflicts of Interest
- Statement confirming no conflicts existed, OR
- If conflicts existed, explain exactly how they were resolved in the client's favour

### 2.5 Refinancing / Debt Consolidation Analysis (if applicable)
- Break costs / discharge fees itemised
- Net benefit calculation proving switch is worthwhile
- If not applicable, state: "Not applicable — this is a new purchase."

---

## Task 3 & 4 — Bank Statement and Income Verification
Full sub-sections, HEM comparison table, undisclosed liability checks, income verification criteria, and evidence citation rules: see `references/task3-task4-detail.md`.

## Task 5: Broker Notes Summary for Credit Assessor
**[Audience: LENDER CREDIT ASSESSOR — persuasive, professional, structured]**

This is the centrepiece submission document. Structure follows standard broker submission templates, adapted to the target lender's checklist requirements.

### 5.1 Loan Request & Purpose
- Who the customers are (names, ages, dependents, employment)
- Goals summary (1–2 sentences)
- Overall lending position (existing debts, equity, net position)
- Purpose of funds with detailed breakdown if cash-out involved
- Transaction type and purpose codes

### 5.2 Savings & Equity
- Genuine savings amount, source, and verification method
- Commentary on large deposits (>$5,000 one-off credits)
- Gift funds — unconditional gift letter status
- Equity in existing property (if refinance / equity release)
- Fund to complete breakdown

### 5.3 Income Assessment
**PAYG:**
- Calculation method (base salary annualised from payslip / YTD / salary credits)
- Payslip currency confirmation (within 6 weeks / lender requirement)
- Tax deductions: voluntary vs compulsory, salary packaging explanation
- Overtime / allowance / commission: verification period met, shading applied

**Self-Employed (if applicable):**
- Income method: Full Verification / OYFI / Simple Verification
- ABN trading position and years active
- Year-on-year variance analysis (flag if >20%, provide explanation)
- Business structure liabilities
- Interest expenses on financials
- NOA / tax liability status confirmed

**Rental Income (if applicable):**
- Evidence type (lease, RE agent statement, tax return)
- Shading percentage applied per lender policy

**Other Income:**
- Government benefits, child support, boarder income, super pension — evidence and policy acceptance confirmed

### 5.4 Liabilities & Expenses
- Basic + Additional Living Expenses breakdown
- Number of dependents and ages
- HECS/HELP balance and repayment threshold status
- Changes to existing liabilities: recent closures, limit reductions
- Liabilities being closed from loan funds vs own proceeds — specify which
- BNPL / Afterpay / Zip — declared and verified

### 5.5 Guarantors & Other (if applicable)
- Guarantor income type and verification
- Existing mortgage on title being offered as security
- Retirement strategy (if borrower >55 or loan term extends past 65)

### 5.6 Exceptions & Mitigations
- Every policy exception identified
- **Minimum 5 specific mitigations** that counterbalance exceptions or application weaknesses
- Each mitigation must be evidence-backed, not generic
- Example: "While the applicant is 1 month short of the standard 6-month probation policy, an exception is requested based on: (1) 5 years continuous prior experience in the same industry, (2) strong 20% genuine savings position, (3) LVR of 78% well within standard limits, (4) no adverse credit history, (5) stable dual-income household with net surplus of $2,500/month."

> **⚑ IRON RULE:** Every mitigation must cite specific evidence from the client's documents. Generic mitigations like "strong application overall" are not acceptable. No exceptions.

---

## Task 6: Lender Policy Alignment & Exceptions Summary
**[Audience: LENDER CREDIT ASSESSOR & COMPLIANCE — analytical, persuasive]**

### 6.1 Policy Alignment Checklist
- Table format: Policy Requirement | Client Position | Verdict (MET / NOT MET / EXCEPTION)
- Cover: minimum genuine savings, maximum LVR, security postcode, employment tenure, income type acceptance, age limits, property type acceptance

### 6.2 Credit Exceptions / Mitigants
- Each exception identified with the exact policy clause it breaches
- Severity: MINOR (waivable with commentary) / MAJOR (requires escalation)

### 6.3 Business Case for Exception
- Formal exception request drafted for each MAJOR exception
- Lean on compensating strengths from Task 5
- Include alternative broker contact details for further discussion:
  ```
  Daniel Nguyen — 0430 11 11 88 — daniel@finhub.net.au
  Finance Hub and Networks Pty Ltd | ACL 573164
  ```

---

## Output Format

ALWAYS produce as a single .docx file via the `docx` skill.

```
LOAN APPLICATION NOTES
[Client Full Name(s)]
[Target Lender] — [Loan Purpose] — [Loan Amount]
Prepared by Daniel Nguyen | Finance Hub and Networks | ACL 573164
Date: [Today]

---

TASK 1: SUMMARY OF CUSTOMER CREDIT REQUIREMENTS AND LOAN PROPOSAL
[Full Task 1 content]

TASK 2: FINAL PRODUCT RECOMMENDATIONS & JUSTIFICATION
[Full Task 2 content]

TASK 3: VERIFY PRIMARY BANK STATEMENTS & LIVING EXPENSES
[Full Task 3 content]

TASK 4: VERIFY CLIENT INCOME & EMPLOYMENT
[Full Task 4 content]

TASK 5: BROKER NOTES SUMMARY FOR CREDIT ASSESSOR
[Full Task 5 content]

TASK 6: LENDER POLICY ALIGNMENT & EXCEPTIONS SUMMARY
[Full Task 6 content]

---
DISCLAIMER: These notes are prepared for internal broker use and lender
submission. They do not constitute financial advice. Finance Hub and
Networks Pty Ltd | ACL 573164 | ACN 644 141 613.
```

---

## Partial-Scope Requests

If Daniel says "just write Task 5" or "only the broker notes", produce only that task. Don't force the full 6-task pack.

If Daniel says "write Tasks 1 and 2 only", produce only the client-facing sections.

---

## Delegations

| Sub-task | Delegate to | When |
|---|---|---|
| File discovery (local folder) | Desktop Commander `list_directory` + `read_file` | Step 0 — when folder path provided |
| File discovery (Google Drive) | `FINHUB-GOOGLE` `list_docs_in_folder` / `get_drive_file_content` | Step 0 — when Drive folder/ID provided |
| Income verification + shading | `finhub-income-processor` (VERIFY mode) | Task 4, Task 5.3 |
| Bank statement forensics | `finhub-documents-auditor` | Task 3 |
| Lender policy cross-check | `[lender]-credit-assessor` | Task 6 |
| Doc renaming (if needed) | `finhub-broker-assistant` | Before starting if docs unnamed |
| BID audit (post-completion) | `finhub-bid-compliance-auditor` | After all 6 tasks, if Daniel requests |

---

## Anti-Patterns

| Anti-pattern | Why It Fails | Correct Behaviour |
|---|---|---|
| Writing Task 3 in client-friendly language | Compliance auditor needs forensic evidence, not warmth. ASIC audit would flag subjective language. | Use third-person, cite statement page numbers, show calculations with working. |
| Writing Task 1 in compliance language | Client won't understand jargon. BID requires evidence the client was educated. | Use first names, explain terms, warm tone. |
| Generic mitigations in Task 5.6 ("strong application") | Credit assessor dismisses vague claims. Exception request denied. | Every mitigation cites specific evidence: dollar amounts, dates, document references. |
| Fabricating income figures without documents | Compliance breach. RG 209 requires verified income. | If income docs missing, state "NOT PROVIDED — payslips required" and stop that section. |
| Skipping the lowest-cost comparison in Task 2 | BID requirement. ASIC expects evidence lowest-cost was presented. | Always include the cheapest option, even if not recommended. Justify the deviation. |
| Mixing tasks into one narrative | Each task has a different reader. Merged output fails all three audiences. | Keep each task as a distinct section with its own register. |
| Not citing lender policy clauses in Task 6 | Exception requests without policy references get auto-declined. | Quote the specific section/clause number from the attached policy. |
| Guessing document content from filenames | "Payslip_John.pdf" might be a bank statement. Wrong classification cascades into wrong task content. | Read every file. Classify after reading content, not filename. |
| Waiting for interactive uploads in Cowork | Cowork runs autonomously — no user to upload mid-task. Skill stalls. | Use document discovery (Step 0): scan folder, Drive, uploads, Mercury. Read everything first. |

---

## Lender-Specific Submission Enhancements

This skill is lender-agnostic. Task 5 commentary structure follows a standard broker submission format derived from major lender application checklists. The structure below applies to ALL lenders — adapt the specific requirements by reading the attached lender policy document.

**Task 5 commentary must address each of these categories where applicable:**

1. **PAYG Income** — payslip currency, verification period for base/overtime/casual/commission/bonus, salary credits if no payslip, OFI vs lender-held account evidence
2. **Salary Sacrifice** — novated lease or salary packaging details, employer letter status
3. **Self-Employed Income** — verification method (full/reduced/simple), years of tax returns provided, NOA status, business financials, year-on-year variance commentary (especially if >20%), ABN trading history, business structure liabilities
4. **Other Income** — government benefits, child support, boarder income, workers comp, super pension, investor income — evidence type and acceptance per lender
5. **Rental Income** — evidence type (lease, RE agent statement, valuation, tax return), shading applied, number of investment properties
6. **Foreign Income** — employment evidence, salary credits, payslip currency
7. **Customer Behaviour** — credit report review period, CCR reliance, non-CCR items requiring manual evidence (child maintenance, government debts, HELP, rental/board), account conduct commentary
8. **Security** — valuation status, contract of sale, property type eligibility, postcode
9. **Construction** (if applicable) — building contract, progress schedule, as-if-complete valuation, variations, out-of-contract items
10. **Savings & Equity / Funds to Complete** — genuine savings evidence, statement review period, acceptable sources, gift funds and gift letter status, LVR threshold triggering additional evidence
11. **Supplementary** — pricing approval if discount applied, IO simulator if IO terms, any lender-specific supplementary docs

For each category, read the attached lender policy to extract the specific rules (verification periods, shading percentages, acceptable document types, currency requirements). Do not hardcode lender-specific values — always derive from the policy document provided.

For lenders with dedicated FinHub assessor skills (ANZ, Westpac, NAB, Bankwest, Firstmac, Macquarie, CommBank), cross-reference that skill's policy requirements when writing Task 5 and Task 6 commentary.

> **⚑ IRON RULE:** Policy version must be stated at the top of every output. If the attached policy is undated or appears outdated, flag to Daniel before writing. Do not write submission notes against a stale policy.

---

## Output Contract

```json
{
  "status": "success | partial | failed",
  "client_names": ["string"],
  "target_lender": "string",
  "loan_purpose": "string",
  "loan_amount": "number",
  "tasks_completed": ["Task1","Task2","Task3","Task4","Task5","Task6"],
  "tasks_failed": ["string"],
  "output_file": "string (.docx filename)",
  "doc_inventory": {"found": ["string"], "missing": ["string"]},
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601 timestamp AEST",
    "compliance": "ASIC RG 273 + RG 209 + Connective BID",
    "genius_tier": true
  }
}
```

---

## Decision Trees

### Single-task vs full-pack routing

```
IF trigger mentions "write task [N]" or "just task [N]"
  → Run only the named task
  → Still complete Step 0 (document discovery) first

IF trigger mentions "6-task" or "submission notes" or "full pack"
  → Run all 6 tasks

DEFAULT → Full 6-task pack
```

### Missing document handling

```
IF required document is missing:
  IF it's needed for Task 3 or 4 (bank statements / income docs)
    → STOP that task. Flag as incomplete. List what's missing.
  IF it's needed for Task 2 (product comparison)
    → Use [lender]-credit-assessor data. Note source.
  IF it's needed for Task 1 (fact-find / questionnaire)
    → Use Mercury opp data if available. Flag if both missing.
  NEVER fabricate document content.
```

### Audience register enforcement

```
BEFORE writing each task, state the target audience register:
  Tasks 1–2 → CLIENT: first name, plain English, warm, educational, ASIC RG 234 banned phrases blocked
  Tasks 3–4 → COMPLIANCE AUDITOR: objective, forensic, evidence-cited, calculations shown, third-person
  Tasks 5–6 → LENDER CREDIT ASSESSOR: professional, analytical, persuasive, policy clause references, 5+ mitigations

AFTER writing each task, check: "Could this sentence have been written for a different audience?"
  IF yes → rewrite before proceeding
```

---

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Required doc missing | Bank statements / payslips / fact-find absent | Flag missing docs. Stop that task. Do not fabricate. |
| Document unreadable | PDF corrupt / scanned | Flag as unreadable. Ask for re-upload. |
| Income figure ambiguous | Payslip shows different figure to tax return | Flag discrepancy. Use more conservative. Note both. |
| Product comparison missing | Task 2 source document absent | Use lender skill data as source. Note this in the output. |
| Audience register drift | Task 5 text reads like Task 1 | Rewrite the drifted section before proceeding. |
| Task 3 finds red flags | Gambling / dishonours / BNPL detected | Flag risk indicators. Never conclude intent/fraud. Recommend broker commentary. |
| File has no Mercury opp | No UUID available | Proceed from documents only. Note Mercury data absent. |

---

## Self-Correction Loop

Before returning the submission notes package:
1. Were ALL documents read before any task was written (Iron Rule 0.1)?
2. Does each task strictly use the correct audience register?
3. Does Task 5 contain at least 5 specific mitigations for identified weaknesses?
4. Are all income figures in Task 4 reconciled to source documents with page references?
5. Would both ASIC and a CommBank credit assessor accept this as a complete submission pack?

If any answer is "no" → fix before returning. A partial submission pack that looks complete is a compliance risk.

---

## Memory Management

At start of each run:
1. Read `memory/preferences.md` — apply audience registers, compliance pins, delegation map, minimum standards
2. Note target lender — load lender-specific policy if [lender]-credit-assessor is available

At end of each run:
1. Append one-line to `memory/run-log.md`: timestamp, client, lender, tasks_completed, doc_count, warnings_count

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Deal narrative framing | daniel-thinks-v2 **RESEARCH** | "Steel-man: what is the strongest case for this borrower to present to the credit assessor?" |
| Risk mitigation narrative | daniel-thinks-v2 **DIAGNOSE** | "What are the key risks and how has the borrower mitigated them?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log (continued):**
- 20/06/2026 — v2.0.0 Genius-Tier upgrade: Output Contract, Decision Trees, Self-Correction Loop, Memory, Error Handling, templates/, examples/, memory/, README.md, scripts/validate_io.py added.