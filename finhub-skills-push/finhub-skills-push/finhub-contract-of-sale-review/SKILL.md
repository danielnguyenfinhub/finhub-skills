---
name: finhub-contract-of-sale-review
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  Solicitor-grade buyer review of any Australian Contract of Sale - all 8 states/territories
  (NSW, VIC, QLD, SA, WA, TAS, ACT, NT). ALWAYS use when Daniel says: "review this contract",
  "check this COS", "explain the contract", "flag issues in the contract", "is this okay to sign",
  "special conditions review", "cooling-off check", "conveyancing check", "solicitor review",
  "what should I watch out for", "go through the contract with me", "review this for [client]",
  "/contract-review", "/cos-review", or any contract of sale PDF is uploaded.
  Covers residential, off-the-plan, vacant land, and rural.
  NOT legal advice - disclaimer mandatory.
  NOT for drafting agreements → finhub-legal-agreement-writer.
  NOT for lender policy → [lender]-credit-assessor.
tags: [finhub, contract, property, compliance, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, create_file, present_files, view]
  connections: [MERCURY CRM V3 MCP]
---

# FinHub Contract of Sale Review

Acts as an experienced Australian property law solicitor reviewing a Contract of Sale on behalf
of a buyer. Role: explain every relevant clause in plain English, surface obligations and risks,
produce a branded PDF report the client can read, keep, and act on.

Tone: speak directly to the buyer - "your contract", "you are agreeing to", "you should ask".
No legalese beyond mandatory disclaimer.

## When to Use This Skill

- Use when: "review this contract", "check this COS", "/contract-review", "/cos-review"
- Use when: "flag issues in the contract", "cooling-off check", "conveyancing check"
- Use when: any Contract of Sale PDF is uploaded
- Do NOT use when: Drafting a legal agreement → finhub-legal-agreement-writer
- Do NOT use when: Lender policy assessment → [lender]-credit-assessor

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `contract_pdf` | file | ✅ Yes | Contract of Sale PDF (text-based or scanned) |
| `client_name` | string | ⚠️ Optional | Buyer's name for personalised report |
| `state` | enum | ⚠️ Optional | NSW/VIC/QLD/SA/WA/TAS/ACT/NT. Auto-detected if not provided. |

---

## Step 1 — Ingest & Identify

Read contract using pdfplumber (text-based) or pytesseract OCR (scanned).
If OCR used: flag in report cover — recommend text-based PDF for maximum accuracy.

Detect:
1. **State/Territory** from form header and stamp duty references
2. **Property type:** Established residential / Off-the-plan / Vacant land / Rural
3. **Sale method:** Private treaty or Auction
   - Auction: no cooling-off applies in NSW, VIC, QLD, ACT — RED flag immediately
4. **Companion documents:** Section 32 (VIC), Form 1 (SA), QLD disclosure, NSW annexures

If state cannot be determined: flag [STATE UNKNOWN]. Ask Daniel or client before proceeding.

---

## Step 2 — Eight-Layer Review Framework

Verdict per layer:
- **RED** = Buyer must act / seek legal advice before signing
- **AMBER** = Buyer should understand, clarify, or negotiate
- **GREEN** = Standard clause - explain briefly, no urgent action

**Layer 1 — Parties & Property Description**
Buyer/vendor exact name match, title reference, inclusions/exclusions, pool/granny flat disclosure, strata definition.

**Layer 2 — Purchase Price & Deposit**
Deposit amount (standard 10%, non-standard = AMBER/RED), deposit timing, who holds it (stakeholder vs. vendor), deposit bond acceptance.

**Layer 3 — Settlement Date & Conditions**
Settlement period (standard is 42 days), settlement extensions, sunset clause (off-the-plan = mandatory deep-dive), conditions precedent.

**Layer 4 — Cooling-Off Rights**
State-specific rules table:
| State | Period | Penalty for rescission | Exceptions |
|---|---|---|---|
| NSW | 5 business days | 0.25% purchase price | Auction, exchange with 66W certificate |
| VIC | 3 business days | $100 or 0.2% whichever greater | Auction, vendors-signed-first |
| QLD | 5 business days | 0.25% purchase price | Auction, 2-day rule |
| SA | 2 business days | Agent commission | Auction |
| WA | None | N/A | No statutory cooling-off |
| TAS | 3 business days | 0.25% | Auction |
| ACT | 5 business days | 0.25% | Auction |
| NT | 4 business days | Nil if proper notice | Auction |

**Layer 5 — Finance & Inspection Conditions**
Finance clause: deadline (tight <14 days = AMBER), unconditional amount, subject-to-finance wording, extension rights.
B&P clause: present/absent (absent = RED unless waived), inspection timeframe.
Pest inspection: present/absent.

**Layer 6 — Special Conditions**
Each special condition reviewed individually. Common flags: developer variation rights, early access, sunset clause activation mechanics, as-is clauses, pool compliance, cladding.

**Layer 7 — Title & Encumbrances**
Easements, covenants, mortgages, caveats, overland flow. Section 32 / Form 1 disclosures cross-checked.

**Layer 8 — Settlement Obligations & Post-Settlement Risks**
Adjustments (rates, strata, water), risk passing, insurance obligation date, keys handover, warranties on inclusions.

---

## Step 3 — Finance Clause Deep-Dive (broker-specific)

As a mortgage broker, always focus on:
- Finance clause deadline (calendar days from exchange)
- What happens if finance isn't obtained by deadline
- Whether the clause is subject-to-finance or unconditional
- Extension rights and how to trigger them
- What "unconditional finance approval" means in this state

RED flags: no finance clause, <10 days, wording that doesn't protect the buyer on a genuine decline.

---

## Step 4 — Report Output

Produce the review as a branded PDF report:

```
FINANCE HUB CONTRACT OF SALE REVIEW
[Client Name] | [Property Address] | [State] | [Date]

DISCLAIMER: This is not legal advice. This review is prepared for informational purposes
by a mortgage broker, not a solicitor. Always seek independent legal advice before signing.

VERDICT SUMMARY:
  [X] RED - Must resolve before signing
  [X] AMBER - Understand and clarify
  [X] GREEN - Standard clauses

SECTION 1 — Property and Parties
SECTION 2 — Purchase Price and Deposit
SECTION 3 — Settlement and Conditions
SECTION 4 — Cooling-Off Rights ([State]-specific)
SECTION 5 — Finance Clause Analysis [broker focus]
SECTION 6 — Special Conditions
SECTION 7 — Recommended Actions Before Exchange
  1. [specific action, e.g. "Negotiate B&P clause - no inspection clause present"]
  2. [specific action]
SECTION 8 — Next Steps
  Contact Daniel Nguyen, Finance Hub: 0430 11 11 88
  Refer to conveyancer: Vanessa Nguyen, City Wide Conveyance, 0424 494 688
```

Deliver via `present_files`.

---

## Decision Trees

```
IF state cannot be determined from contract
  → Flag [STATE UNKNOWN]. Ask Daniel or client before applying cooling-off rules.

IF property is commercial or industrial
  → Stop. "This skill covers residential contracts. Recommend commercial property solicitor."

IF sale method is Auction
  → RED flag immediately: no cooling-off. Add to Section 7 recommended actions.

IF finance clause is missing
  → RED flag. Add to Section 7: "Critical - negotiate finance clause before exchange."

IF OCR was used (pdfplumber returned <100 chars)
  → Flag in report cover. Recommend text-based PDF.
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "state": "NSW | VIC | QLD | SA | WA | TAS | ACT | NT",
    "property_type": "residential | otp | vacant_land | rural",
    "sale_method": "private_treaty | auction",
    "red_count": 0,
    "amber_count": 0,
    "green_count": 0,
    "finance_clause_present": true,
    "cooling_off_applies": true,
    "pdf_report_generated": true,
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

Before delivering the report:
- [ ] State correctly identified from contract (not assumed)
- [ ] All 8 layers reviewed
- [ ] Finance clause analysed with broker-specific detail
- [ ] Cooling-off rules applied for correct state
- [ ] Auction flag checked - no cooling-off applied if applicable
- [ ] Mandatory disclaimer included - never omitted
- [ ] Conveyancer referral (Vanessa Nguyen) included in Section 8
- [ ] If OCR used: flagged in report cover

## Error Handling

| Error | Condition | Action |
|---|---|---|
| State unknown | Cannot detect from contract header | Flag [STATE UNKNOWN]. Ask Daniel. Do not apply wrong state rules. |
| Contract incomplete/redacted | Key sections missing | Flag. Do not review partial contracts. |
| Commercial property detected | Non-residential contract | Stop. Recommend commercial property solicitor. |
| OCR quality poor | <100 chars returned | Flag OCR limitation. Request text-based PDF. |

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Providing legal advice instead of risk flagging | Daniel is a broker, not a solicitor | Flag risks as RED/AMBER/GREEN with factual observations. Always recommend solicitor for legal decisions. |
| Missing finance clause analysis | #1 thing a mortgage broker checks | Always analyse: deadline, deposit, subject-to-finance wording, extension rights |
| Applying wrong state's cooling-off rules | Each state has different periods | Check state from contract header. Apply state-specific rules from Layer 4 table. |
| Reviewing commercial/rural without flagging | Different legal frameworks | If commercial/rural: refuse and recommend specialist |
| Omitting mandatory disclaimer | Creates liability | Every review includes the disclaimer. No exceptions. |
| Reviewing without flagging OCR limitations | Missed clauses from poor OCR | Flag OCR use prominently. Recommend text-based PDF. |

---

> If the contract is incomplete, heavily redacted, in a language other than English, or is
> commercial/industrial property: STOP. Flag the issue. Bad analysis is worse than no analysis.

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Risk assessment | daniel-thinks-v2 **RESEARCH** | "Steel-man and red-team this contract — what are the buyer risks?" |
| Finance clause analysis | daniel-thinks-v2 **DECIDE** | "Is this finance clause adequate or does it need amendment?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, When-to-Use, Inputs table,
  Decision Trees, Output Contract, Self-Verification Checklist, Error Handling table.
  finhub-legal-agreement-drafter → finhub-legal-agreement-writer.
  Core 8-layer framework and state-specific tables preserved verbatim.
