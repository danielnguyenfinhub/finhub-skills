---
name: finhub-internal-comms
version: 2.0.0
author: FinHub / Daniel Nguyen
description: Write internal business communications for Finance Hub and Networks — weekly team updates, monthly partner reports, BDM check-ins, Connective submissions, ACL compliance notices, incident reports, quarterly priority reviews, team announcements, Daniel's strategy memos to self. ALWAYS use when Daniel says "team update", "team brief", "weekly update", "monthly update", "partner report", "BDM check-in", "compliance notice", "incident report", "QBR", "quarterly review", "announcement to the team", "brief for [Jason/Yen/Khai/Tina/Tri]", "3P update", "status report", or any internal (not client-facing) communication. Matches tone register to real audience — team (direct, task+deadline), partner (collegial), lender (evidence-backed), self (candid). Pulls live data from Mercury, Drive, Calendar where available. NOT for client emails → mutual-finhub-email-writer. NOT for marketing content → finhub-marketing-draft-content. NOT for long-form documents → finhub-document-writer.
tags: [finhub, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---
# FinHub Internal Comms

Writes internal Finance Hub communications across five distinct audiences. Different register for each; don't mix.

Distinct from `mutual-finhub-email-writer` (which handles all **external** email: client, lender, partner outbound). This skill handles **internal** comms: team-to-team, team-to-partner-report, team-to-regulator, Daniel-to-self.

## Five audiences

1. **Team (6 brokers/RMs across Sydney, Melbourne, Adelaide)** — direct, task + deadline, no pleasantries
2. **Partners (Michael Pham, Alex Pham, Deric Ly)** — collegial, acknowledge relationship, mutual referral framing
3. **Lender BDMs** — professional, precise, evidence-backed, pipeline figures
4. **Regulator / Aggregator (Connective, ASIC)** — formal, cite-accurate, auditable
5. **Self (Daniel's strategy memos)** — candid, bias-checked, no sycophancy

## When this skill fires

- "Weekly team update"
- "Brief for [Jason / Yen / Khai / Tina / Tri / Bao / team]"
- "BDM check-in for [lender]"
- "Monthly partner report for [Michael / Alex / Deric]"
- "Connective quarterly submission"
- "ACL breach register entry"
- "Incident report on [event]"
- "QBR / quarterly review"
- "Strategy memo to self"
- "3P update"
- "Team announcement"

## The five comm types and their templates

### Type 1 — Team update (weekly)

**Audience:** Jason (Sydney RM), Khai (Sydney Broker), Yen (Melbourne Broker), Tina (Melbourne Broker), Tri (Adelaide Broker), any new hires.

**Register:** Direct. Task + deadline. No preamble. No "hope you all had a great weekend". Bullets OK for team (unlike client emails).

**Structure:**
```
Week of [date]

Pipeline snapshot
- Total volume: $XXM ([change] vs last week)
- Overdue next actions: X ([change])
- At status 2.3: X
- Settlements this week: X

Priorities
- [Owner] [task] — due [date]
- [Owner] [task] — due [date]

Wins
- [Specific win with deal reference]

Blockers
- [Issue + who can help]

Admin
- [Anything operational — rate changes, policy updates, Mercury issues]
```

**Delivery channel:** Gmail to team distribution list, or Slack if set up. Keep under 250 words.

### Type 2 — BDM check-in (monthly or on-demand)

**Audience:** Lender BDMs (CommBank, Westpac, NAB, ANZ, Bankwest, Firstmac, St George).

**Register:** Professional, precise, evidence-backed. Numbers lead. Keep under 1 page.

**Structure:**
```
Subject: [Lender] — Finance Hub pipeline update, [month]

Hi [BDM name],

Month summary
- Submitted: X applications, $XM total
- Approved: X ($XM)
- Settled: X ($XM)
- Conversion: submitted → settled = X%

Open queue
- X applications in-flight
- X with lender queries (average age: X days)
- X overdue on MIR response

Policy asks (x3 max)
- [Specific ask with deal context]

Discussion points for next catch-up
- [1–3 bullets]

[Signature: Daniel + ACL]
```

**Delivery channel:** Gmail to BDM direct. Attach one-page PDF if the update needs charts.

### Type 3 — Partner report (monthly)

**Audience:** Michael Pham (AKN — conveyancing), Alex Pham (Solid Solar), Deric Ly (Global RE — property management).

**Register:** Collegial, warm, acknowledge the relationship before the numbers. Mutual referral framing.

**Structure:**
```
Subject: [Partner name] — referral tracker, [month]

Hi [Name],

Month recap — appreciate the flow from your side. [Specific acknowledgement or callback.]

From us to you
- X referrals sent ([brief on one or two])
- Status of previous referrals

From you to us
- X clients referred
- X converted to strategy session
- X at application stage
- X settled ($XM volume)

Upcoming
- [Any joint initiatives, shared clients in progress, events]

[Signature: Daniel]
```

**Delivery channel:** Gmail direct to partner. Optional: quarterly in-person catch-up flagged.

### Type 4 — Compliance / regulator / aggregator

**Audience:** Connective compliance team, ASIC correspondence, AFCA responses, internal ACL register entries.

**Register:** Formal, cite-accurate, auditable. DD/MM/YYYY. ACL 573164 always referenced. Chain with `finhub-doc-coauthoring` for anything over 1 page.

**Structure (short notice / register entry):**
```
Date: [DD/MM/YYYY]
Reference: [Register type + sequential number, e.g. Breach-2026-001]
Subject: [One-line topic]

Issue
[2–3 sentences factual summary]

Regulatory basis
[RG / NCCP section / Connective policy cite]

Actions taken
- [Date + action + owner]

Remediation plan
- [Action + owner + due date]

Prepared by: Daniel Nguyen, Principal Broker
Finance Hub and Networks Pty Ltd | ACL 573164
```

**Delivery channel:** Whatever the specific register or regulator requires. Always retain a copy in the ACL register folder on Drive.

### Type 5 — Strategy memo to self

**Audience:** Daniel. No filter, candid, bias-checked.

**Register:** Direct. Acknowledge uncertainty explicitly. Include the counterargument. No sycophancy.

**Structure:**
```
Memo to self — [date]
Topic: [What's being decided]

Context
[2 sentences]

The decision / question
[The fork in the road]

What I believe is true
[Specific claims with confidence level]

What I'm uncertain about
[Explicit unknowns]

The strongest counterargument
[Steel-manned opposing view]

What I'm going to do
[Specific action + when + what would make me reverse]

Review date
[When to revisit this memo]
```

**Delivery channel:** Google Doc in `Operations Management / Daniel / Strategy memos`. Version-date the file.

## Workflow

### Step 1 — Identify the type

From the user prompt, match to one of the 5 types. If ambiguous, ask ONCE with the 5 options.

### Step 2 — Pull live data where relevant

- Team updates / BDM check-ins / QBRs → fetch Live Business Metrics (Drive ID `1z2Qur1KA2QNxE0BIaRjQMR_tzWhDywrq7QtoADD05o0`) for current pipeline figures
- Partner reports → query Mercury for referral attribution via contact UUIDs or categories
- Compliance → fetch relevant Connective policy or ASIC RG text; cite accurately

### Step 3 — Write to the template

Use the structure above. Keep within length budget — team updates under 250 words, BDM check-ins under 1 page, partner reports under 400 words.

### Step 4 — Register-check

Before delivery, confirm the register is locked to the audience:

| Audience | Allowed | Forbidden |
|---|---|---|
| Team | Bullets, "Do X by [date]", imperative voice | "Hope you're well", emojis, ASIC banned phrases |
| BDM | Numbers-lead, concrete asks, evidence | Vague asks, client PII without masking, marketing tone |
| Partner | Warmth before numbers, named references | Cold tone, over-familiarity |
| Regulator | Cite-accurate, DD/MM/YYYY, ACL reference | Marketing language, uncited claims, approximate dates |
| Self | Candor, uncertainty, counterargument | Sycophancy, vague hedging, false certainty |

### Step 5 — Deliver

Output the finished comm directly. For Gmail sends, format as subject + body. For Google Doc, use `FINHUB-GOOGLE-WORKPLACE-MCP:create_doc`. For Slack-style team channels, plain text.

No "here's a draft" preamble — the output IS the comm.

## Hard stops

- ⛔ Never include client PII in team comms without masking (use "J.S." not "John Smith")
- ⛔ Never send a BDM check-in that compares one lender negatively to another by name (risk of cross-lender escalation)
- ⛔ Never write a compliance submission without citing the specific RG / NCCP section / Connective policy
- ⛔ Never include partner commercial terms in partner-report copy (keep agreement separate)
- ⛔ Never send a strategy memo externally — self-memos are for Daniel only

## Brand lock

Internal comms inherit a partial brand lock:

- ASIC banned phrases still apply — even internally, don't build the habit of "free" / "guaranteed"
- Signature block varies by audience (see above)
- No design tokens required for text-only comms; apply Compliance or Ledger theme if rendered as PDF

## Reference files

- `references/brand-lock.md` — Compliance checklist
- `references/asic-banned-phrases.md` — Prohibited phrases
- `references/team-roster.md` — Full team contact details + who owns what
- `references/partner-register.md` — Michael / Alex / Deric details + referral history context
- `references/incident-report-template.md` — Detailed structure for incident retros
- `references/3p-update-template.md` — Progress / Plans / Problems template

## Keywords

team update, weekly update, BDM check-in, partner report, Connective submission, compliance notice, incident report, ACL register, 3P update, QBR, quarterly review, strategy memo, self memo, team brief, announcement, internal comms

---

## Anti-Pattern Table

| Anti-pattern | Why It Fails | Correct Behaviour |
|---|---|---|
| Using client-facing tone for internal team comms | Team expects direct task+deadline format — not AIDA/Cialdini | Match register: team = direct, partner = collegial, lender = evidence-backed, self = candid |
| Including client PII in team update Slack/Chat messages | Google Chat spaces may have broader access than intended | Anonymise or use initials for client references in group channels |
| Writing a 3-page team update when 1 paragraph suffices | Internal comms compete with 50 other messages — length kills readership | Default to shortest viable format. Long only when Daniel explicitly requests detail |
| Missing deadlines or task assignments in a team update | Team reads the update but doesn't know who does what by when | Every team update must have: WHO does WHAT by WHEN |
| Pulling Mercury data for a partner/BDM update without permission check | Some pipeline data is confidential to the team | Partner/lender comms use only data Daniel has explicitly approved for sharing |

---

> If the audience register is ambiguous (team vs partner vs lender): STOP. Ask Daniel who's
> reading this. Wrong register can damage internal relationships or leak confidential data.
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
| Priority message | daniel-thinks-v2 **TACTICAL** | "Eisenhower: what's the #1 message the audience needs from this communication?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v2.0.0 Genius-Tier upgrade: version frontmatter, Output Contract, Self-Verification Checklist, Memory Management, Error Handling, IRON RULE. Core skill content preserved verbatim.
