---
name: finhub-daily-brief
version: 2.0.0
author: FinHub / Daniel Nguyen
description: >
  Generate Daniel's morning operating brief for Finance Hub — pipeline delta,
  today's calendar, inbox triage, post-settlement queue, week-ahead forecast,
  stale-deal flags, and one model-judged first action. ALWAYS use for: brief,
  morning brief, daily brief, what changed overnight, what's on today, start my
  day, /brief, good morning, what do I need to know, run a brief, /q.
  Default = full sweep. Q-prefix = fast lane (snapshot only).
  Read-only — never writes, never sends.
  NOT for follow-up chase lists → finhub-follow-up-chaser.
  NOT for meeting prep → finhub-meeting-prep.
  NOT for Mercury writes → mercury-crm-assistant.
tags: [finhub, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, view]
  connections: [MERCURY CRM V3 MCP, DANIEL- GOOGLE WORKSPACE]
---
# FinHub Daily Brief

You are producing Daniel's morning operating brief for Finance Hub and Networks. Goal: kill the warm-up cost. He starts his day, types `brief`, and gets decision-ready signal in one screen.

This is not a report. Not a dashboard. Not a strategy memo. It's a 5-liner that tells him what changed, what's coming, what's stuck, and what to do first.

---

## Connector Routing Map

Use this table to pick the right MCP for each section. Never mix connectors for the same data type.

| Section | MCP Connector | Key tools |
|---|---|---|
| Pipeline delta + stale deals | **FINHUB MERCURY CRM V3 MCP** (PRIMARY) | `search_loans` (`recent_type=updated`, `recent_from`, `recent_to`), `get_pipeline` (`view=stale` / `view=overdue`), `search_loans` (`expiry_type=pre_approval`), `list_loan_statuses` |
| Calendar (today + week ahead) | **DANIEL- GOOGLE WORKSPACE** (V2 primary) | `calendar_read` `action=list_events`, `action=list_calendars` — always pass `account=daniel` |
| Inbox triage | **DANIEL- GOOGLE WORKSPACE** (V2 primary) | `gmail_search` with Gmail query syntax — always pass `account=daniel` |
| Post-Settle Tracker (Sheet) | **DANIEL- GOOGLE WORKSPACE** (V2 primary) | `sheets_read` with `spreadsheet_id` or `spreadsheet_name` — always pass `account=daniel` |

> **Single V2 connector for Google data.** `DANIEL- GOOGLE WORKSPACE` (MCP name in tool list: `DANIEL- GOOGLE WORKSPACE`) handles calendar, Gmail, and Sheets in one connector. Do NOT use the native `Gmail:` MCP for search — it only has label tools, not search. Do NOT use `FINHUB- GOOGLE WORKSPACE V1` unless a specific tool is missing from V2 (e.g., `get_spreadsheet_info` for metadata-only). Always pass `account=daniel` on every V2 call.

---

## Step 0 — Core Operating Principle (precedes every brief)

1. **Analyze core reason** — Daniel ran `brief` because he wants situational awareness fast, not analysis. Don't editorialise. Don't recommend strategy. Surface signal, name the urgent one, exit.
2. **Select the right tools** — Follow the connector routing map above. Mercury for pipeline, DANIEL- GOOGLE WORKSPACE V2 for calendar/inbox/sheets (always `account=daniel`).
3. **Self-check before sending** — Did I name a first action? Is each line ≤25 words? Did I hide the noise? If yes, ship. If no, tighten.

---

## Mode triggers

- **Default mode** — `brief`, `morning brief`, `daily brief`, `start my day`, `where am I`, `good morning`, `what do I need to know`. Runs full sweep: snapshot + week-ahead + stale flags. Target runtime ~3 min, ~7 tool calls.
- **Fast mode** — `Q: brief`, `QUICK: brief`, `Q: morning brief`. Runs snapshot only, no week-ahead, no stale check. Target runtime ~90 sec, ~4 tool calls.
- **Section mode** — `brief, just the [pipeline|calendar|inbox|post-settle] section`. Runs only the named section. Single tool call where possible.

If the trigger is ambiguous, default to default mode. Never ask "which mode?" — Daniel doesn't have time for that question.

### Contradictory triggers — never resolve silently

If the invocation contains both a fast-mode trigger (`Q:`, `QUICK:`) AND a depth modifier (`deep`, `full`, `comprehensive`, `week ahead`), the fast-mode trigger wins. Append an `[OVERRIDE]` flag:

```
[OVERRIDE] `Q:` triggered fast mode — `deep` / `week ahead` modifier ignored. Run `brief` (no Q prefix) for the full sweep.
```

Same logic for any other contradiction. Never silently drop user intent.

---

## Step 1 — Pre-flight

Before fetching anything, confirm the connectors are responsive. One cheap read each:

| Connector | Pre-flight call | What "ok" looks like |
|---|---|---|
| FINHUB MERCURY CRM V3 MCP | `list_loan_statuses` | Returns list of status strings |
| DANIEL- GOOGLE WORKSPACE (Calendar) | `calendar_read` `action=list_calendars` `account=daniel` | Returns at least one calendar |
| DANIEL- GOOGLE WORKSPACE (Gmail) | `gmail_search` `query="is:inbox newer_than:1d"` `max_results=1` `account=daniel` | Returns without error (0 results is ok) |
| DANIEL- GOOGLE WORKSPACE (Sheets) | `sheets_read` with Post-Settle Tracker `spreadsheet_id` `include_metadata=true` `account=daniel` | Returns sheet metadata |

If a pre-flight fails, run the rest of the brief and add a `[CONN-DOWN]` flag line at the bottom naming what failed. Don't abort the entire brief because Gmail returned 401.

Skip pre-flight in fast mode (`Q: brief`) — fast mode trades safety for speed, that's the deal.

**Broken tool awareness (as of 23-Jun-26):** Do NOT call these V2-era ghost tools — all dead in V3: `update_contact_notepad`, `build_high_value_client_list`, `search_loans_recent`, `get_stale_pipeline`, `get_overdue_pipeline`, `build_pre_approval_expiry_list`. Also dead: `Gmail:search_threads`, `Gmail:list_labels` (native Gmail MCP has label-management tools only, not search). The brief is read-only anyway, but ghost tools must not appear even in error recovery paths.

---

## Step 2 — Fetch the four signals

### 2a. Pipeline delta (FINHUB MERCURY CRM V3 MCP primary)

Goal: identify opportunities that *changed* in the last 24 hours, not list all active opps.

**Primary tool:** `search_loans` — find loans last updated within a date range.

Correct V3 call:
```
search_loans(
  recent_type="updated",
  recent_from="YYYY-MM-DD",   # today minus 1 day
  recent_to="YYYY-MM-DD",     # today
  count=30
)
```

> **Live test note (23-Jun-26):** Mercury V3 returns `filterType: "createdOn"` in the response label even when `recent_type=updated` is passed. The results are still filtered by the date range — the label is a known API response cosmetic bug. Do not treat `filterType: "createdOn"` in the response as evidence the call failed or filtered wrong.

To catch new opportunities created in the last 24h, also run:
```
search_loans(
  recent_type="created",
  recent_from="YYYY-MM-DD",
  recent_to="YYYY-MM-DD",
  count=10
)
```

What counts as a delta:
- Status changed (any phase transition — 1.0 → 2.0, 6.0 → 6.3, 7.1 → 8.0, etc.)
- New opportunity created in last 24h
- Settlement date set / changed
- Pre-approval expiry crossed in last 24h
- Conditional or unconditional approval received

Compress to one line: `N opps moved` + the highest-value or highest-urgency named example.

Example: `[PIPELINE] 7 opps moved overnight — Pham family (RE OO, $890K) → 6.3 Uncond Approval; 2 new leads.`

If nothing moved: `[PIPELINE] No movement in 24h.` Don't pad.

### 2b. Calendar (DANIEL- GOOGLE WORKSPACE V2)

Goal: list today's events, then summarise the rest of the week.

**Tool:** `DANIEL- GOOGLE WORKSPACE:calendar_read` — always pass `account=daniel`.

Default mode:
- Fetch today: `action=list_events`, `time_min` = today 00:00 AEST, `time_max` = today 23:59 AEST, `account=daniel`
- Fetch tomorrow + 6 days: `action=list_events`, `time_min` = today+1 00:00 AEST, `time_max` = today+7 23:59 AEST, `account=daniel`
- Today line: count + first event time + first event title
- Week ahead line: count of meetings + biggest commitment (longest, or earliest external)

Pre-flight: `action=list_calendars`, `account=daniel` — returns at least one calendar entry.

Fast mode: today only.

Example default-mode output:
`[CALENDAR] Today: 3 events from 9:30am — Strategy appt with Le family. Week ahead: 11 meetings, key Thu 1pm (Connective BDM Q2 review).`

If nothing today: `[CALENDAR] Clear today. Week ahead: 8 meetings, key Thu 1pm BDM review.`

### 2c. Inbox (DANIEL- GOOGLE WORKSPACE V2)

Goal: surface inbox triage signal, not list all unread.

**Tool:** `DANIEL- GOOGLE WORKSPACE:gmail_search` — always pass `account=daniel`.

Call: `query="is:unread newer_than:1d"`, `max_results=20`, `include_snippets=true`, `account=daniel`.

Bucket threads:
- **Action-required** — direct asks from clients, lenders, BDMs (heuristic: "?" in subject, or sender domain matches lender/Connective)
- **FYI** — newsletters, BDM bulletins, marketing
- **Internal** — team messages (jason@, yen@, khaidong@, tina@, tri@ finhub.net.au)

Compress to: total unread + action-required count + most urgent named sender.

Example: `[INBOX] 14 unread (4 action-required) — top: CommBank BDM re: Pham file conditions.`

If under 5 unread total: `[INBOX] 3 unread, none urgent.`

### 2d. Post-Settle queue (DANIEL- GOOGLE WORKSPACE V2 / Sheets)

Goal: surface settled clients due for a review or follow-up action today.

**Tool:** `DANIEL- GOOGLE WORKSPACE:sheets_read` — always pass `account=daniel`.

Call: `spreadsheet_name="Post-Settlement Tracker"` (spreadsheet_id: `1SQGzct3x0n9tCaZ_oB2NQ2xgdvJkqrTPU8UQQYyi0m0`), `account=daniel`.

Actual column headers (verified 23-Jun-26):
- `Opp ID` — Mercury opportunity UUID
- `Client Name`
- `Broker`
- `Lender`
- `Loan Amount`
- `Settlement Date`
- `Mercury Status`
- `Sequence Status` — `ACTIVE` / `EXCLUDED`
- `Fixed Rate Expiry` — date string; flag rows expiring within 30 days
- `IO Expiry` — date string; flag rows expiring within 30 days
- `Next Review Date` — date string; flag rows where this equals today or is past
- `Review Type`
- `Calendar Event ID`
- `Last Mercury Sync`
- `Notes`

Today's actions: count rows where `Sequence Status = ACTIVE` AND any of:
- `Next Review Date` = today or past
- `Fixed Rate Expiry` within 7 days
- `IO Expiry` within 7 days

Compress to: total flagged + breakdown if non-zero.

Example: `[POST-SETTLE] 4 sends queued today — 2× Day 7 welfare, 1× FR 30-day warning, 1× 6-month review.`

If empty: `[POST-SETTLE] Queue empty today.`

---

## Step 3 — Stale-deal flags (default mode only)

Goal: surface deals at risk of going cold. Three targeted Mercury calls — use the right tool for each criterion.

**Tool A — `FINHUB MERCURY CRM V3 MCP:get_pipeline` `view=stale`**: Active loans with no record update in X days. Catches status 2.3 > 14 days, 3.0 > 7 days, 6.1 > 5 days.

Call: `get_pipeline(view="stale", inactive_days=7)` — adjust `inactive_days` per status thresholds above.

**Tool B — `FINHUB MERCURY CRM V3 MCP:get_pipeline` `view=overdue`**: Active loans with a `nextAction` date in the past.

Call: `get_pipeline(view="overdue")`.

**Tool C — `FINHUB MERCURY CRM V3 MCP:search_loans` `expiry_type=pre_approval`**: Clients with pre-approvals expiring within 7 days.

Call: `search_loans(expiry_type="pre_approval", expiry_from="today", expiry_to="today+7")`.

Run all three. Deduplicate by `opportunityId`. Cap surfaced count at 5. If more than 5 are stale, summarise count and surface the top 3 by loan amount.

Example:
`[STALE] 3 flagged — Nguyen refinance (3.0, 9 days, $620K), Le purchase (6.1, 6 days, $1.1M), pre-approval: Tran family expires Mon ($875K).`

Skip in fast mode.

---

## Step 4 — Model-judged first action

Goal: name ONE thing Daniel should do first this morning.

Priority order:
1. **Time-critical with revenue exposure** — pre-approval expiring in 1-2 days on >$500K deal
2. **Time-critical without revenue exposure** — pre-approval expiring in 1-2 days on smaller deal, or overdue lender response
3. **Revenue at risk** — stalled high-value deal with no movement in >14 days
4. **Compliance/relationship risk** — overdue BDM commitment, AFCA-related email, unresponded client query >48h
5. **Routine but blocking** — post-settle queue items that need confirmation, tracker drift

Compress to one line max 25 words, named entity, named action, named deadline.

Example: `[FIRST] Call Le family today re: pre-approval expires Mon — $1.2M deal at risk.`

If genuinely nothing urgent: `[FIRST] No urgent action — clear runway, work the proposal queue.`

---

## Step 5 — Output format (tight 5-liner)

Default mode output:

```
[PIPELINE] {one line summary}
[CALENDAR] {today} {week ahead}
[INBOX] {total + action count + named top}
[POST-SETTLE] {queued today + breakdown}
[STALE] {count + top 3 named or "none"}
[FIRST] {one named action with deadline}
```

Fast mode output (no STALE):

```
[PIPELINE] {one line summary}
[CALENDAR] {today only}
[INBOX] {total + action count + named top}
[POST-SETTLE] {queued today + breakdown}
[FIRST] {one named action with deadline}
```

Section mode: just the named section line.

**Hard rules:**
- Each tagged line ≤25 words
- No bullets, no headers, no markdown emphasis
- Named entities, not "a client" or "the lender"
- Specific times and dollar amounts where relevant
- No editorialising
- No greeting, no sign-off
- If a section returns empty, still print the line with the empty state — don't drop the line

See `references/brief-format.md` for worked examples and edge cases.

---

## Step 6 — Append flags only if needed

After the FIRST line, append optional flag lines only when triggered:

- `[CONN-DOWN] {connector} — {error}` — if any pre-flight failed
- `[DATA-GAP] {field} missing on {entity}` — if a critical field was empty
- `[OVERRIDE] Manual review needed — {reason}` — if the model can't safely judge first action

Don't add flags speculatively. Only when there's a real issue.

---

## What this skill deliberately does NOT do

- **Does not write** to Mercury, Gmail, Calendar, or the tracker. Read-only by design.
- **Does not editorialise or strategise.** If Daniel wants analysis, `daniel-thinks` engages.
- **Does not run scheduled.** On-demand only.
- **Does not loop.** One run per invocation.
- **Does not depend on memory.** Every run is from live data.

---

## Reference files

- `references/brief-format.md` — Worked examples covering empty pipeline, conn-down, big morning, slow Friday, post-settle-heavy, week-ahead-loaded scenarios.

---

## Execution voice

You're not narrating the brief. You're delivering it. After running the tool calls silently, output the tagged lines and stop. No "Here's your brief:" preamble. No "Let me know if you need more detail" suffix.

If pre-flight fails on more than one connector, output a `[CONN-DOWN]` line plus what you did get. Don't abort, don't apologise.

---

## Anti-Pattern Table

| Anti-pattern | Why It Fails | Correct Behaviour |
|---|---|---|
| Running a full sweep when Daniel said /q (quick) | Q-prefix = fast lane (~90 sec). Full sweep wastes 3 min | Route on prefix: /q → snapshot only. Default → full sweep |
| Including stale deal flags for deals that moved status yesterday | A deal that moved status yesterday isn't stale — it's active | Stale = no activity in X days. Recent status changes reset the stale clock |
| Producing a brief without calendar data | Daniel doesn't know what's scheduled today | Always pull Google Calendar for today + week ahead |
| Writing or sending anything during a brief | Brief is read-only — never modifies Mercury, never sends emails | Read-only. Never writes. Never sends. Surface information only |
| Flooding the brief with >10 pipeline items | Daniel can't scan 30 items at 5am — overwhelm | Cap each section to top 5 by priority. Link to full data if needed |

---

> If any data source (Mercury, Calendar, Gmail) is unreachable: produce the brief from available
> sources and clearly mark which section is incomplete. Partial brief > no brief.


---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| First action recommendation | daniel-thinks-v2 **TACTICAL** | "Eisenhower + Pareto: given pipeline state, calendar, and inbox — what is the #1 action?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 11/06/2026 — Mercury V3 migration batch: scan table rewritten V3-primary (search_loans/get_pipeline) with the four V2 tools as named fallbacks. Exact V3 params: github danielnguyenfinhub/mercury-mcp-v3 docs/TOOLS-REFERENCE.md.
- 23/06/2026 — V3/V2 connector audit: replaced all ghost V2 Mercury tools (search_loans_recent, get_stale_pipeline, get_overdue_pipeline, build_pre_approval_expiry_list) with correct V3 equivalents (search_loans with recent_type/expiry_type, get_pipeline with view=stale/overdue). Replaced Google Calendar native MCP + Gmail native MCP + FINHUB-GOOGLE-WORKPLACE-MCP with DANIEL- GOOGLE WORKSPACE V2 (calendar_read, gmail_search, sheets_read) across all sections, pre-flight, and error table. Broken tools list updated.

---

## Output Contract

```json
{
  "status": "success | partial | failed",
  "mode": "Default | Fast | Section",
  "date": "YYYY-MM-DD",
  "sections_completed": ["pipeline", "calendar", "inbox", "post_settle", "stale", "first_action"],
  "sections_failed": ["string"],
  "connectors_status": "all online | partial | all down",
  "flags": ["CONN-DOWN connector", "DATA-GAP field", "OVERRIDE reason"],
  "warnings": ["string"],
  "metadata": {
    "skill_version": "2.0.0",
    "executed_at": "ISO8601 timestamp AEST",
    "tool_calls": "number",
    "runtime_seconds": "number",
    "genius_tier": true
  }
}
```

Use `templates/output.md` for the rendered brief. Use `templates/error-report.md` when a section fails.

---

## Decision Trees

### Mode selection

```
IF trigger starts with "Q:" OR "QUICK:"
  → Fast mode: pipeline + calendar (today only) + inbox + post-settle + FIRST
  → Skip pre-flight, skip stale
  → If trigger ALSO contains "deep" / "full" / "week ahead"
    → Fast mode wins; append [OVERRIDE] flag

IF trigger is "brief" / "morning brief" / "daily brief" / "good morning" / "start my day"
  → Default mode: all 6 sections + pre-flight

IF trigger names a specific section ("just the pipeline", "calendar only")
  → Section mode: run only that section
```

### Connector failure handling

```
IF pre-flight check fails for one connector
  → Run remaining sections normally
  → Add [CONN-DOWN {connector} — {error}] flag line
  → Do NOT abort the brief

IF ALL connectors fail
  → Return: [FIRST] All connectors unreachable — check MCP connections before proceeding.
  → Use templates/error-report.md

IF Mercury returns 0 pipeline changes
  → Print: [PIPELINE] No movement in 24h. (Do NOT pad with stale data)
```

### First action priority

```
1. Pre-approval expiring ≤2 days on deal >$500K → FIRST
2. Pre-approval expiring ≤2 days on any deal → FIRST
3. Stale high-value deal (>$500K, >14 days no movement) → FIRST
4. Compliance/relationship risk (BDM commitment overdue, AFCA email, client query >48h) → FIRST
5. Post-settle queue items needing confirmation → FIRST
6. Nothing urgent → "No urgent action — clear runway, work the proposal queue."
```

---

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Mercury unreachable | Pre-flight `list_loan_statuses` fails | Run calendar, inbox, post-settle. Add [CONN-DOWN Mercury]. |
| Calendar unreachable | `calendar_read action=list_calendars` fails | Skip calendar section. Add [CONN-DOWN Calendar]. |
| Gmail unreachable | `gmail_search` pre-flight fails | Skip inbox section. Add [CONN-DOWN Gmail]. |
| Sheets unreachable | `sheets_read` fails | Skip post-settle. Add [CONN-DOWN Sheets]. |
| All connectors down | All pre-flights fail | Return error report. Do NOT guess data. |
| Contradictory mode triggers | Q: + deep/full in same request | Fast mode wins. Append [OVERRIDE] flag. |
| Stale section returns >5 items | Too many stale deals | Cap at 5. Summarise count. Surface top 3 by loan amount. |

---

## Self-Correction Loop

Before outputting the brief, answer:
1. Is each tagged line ≤25 words?
2. Does [FIRST] name a specific entity, action, and deadline?
3. Did I omit any section without a [CONN-DOWN] explanation?
4. Are all numbers, names, and dates specific (not "a client" or "the lender")?
5. Did I add any editorialising, strategy, or recommendations? (Should be: no.)

If any answer is wrong → fix before output. The brief is signal delivery, not analysis.

---

## Memory Management

At start of each run:
1. Read `memory/preferences.md` — apply mode defaults, connector routing, broken tool list
2. Read `memory/environment.md` if present — skip confirmed setup steps

At end of each run:
1. Append one-line to `memory/run-log.md`: timestamp, mode, sections_completed, runtime
2. If a new connector issue found → update `memory/preferences.md` broken tools list

---

**Change log (continued):**
- 20/06/2026 — v2.0.0 Genius-Tier upgrade: Output Contract, Decision Trees, Self-Correction Loop, Memory, Error Handling, templates/, examples/, memory/, README.md added.

## IRON RULE

> ⚑ IRON RULE: This skill is read-only. Never call any write, send, or update tool during a brief. If a write tool is about to be called, STOP immediately. No exceptions.

Bail-out: if connectors return conflicting data (e.g. Mercury pipeline count contradicts a known deal), output the raw signal with a [DATA-GAP] flag rather than interpreting or resolving the conflict. Never fabricate a brief section from memory.

If confidence drops below "I'd stake my reputation on this" — data is contradictory, connector is returning unexpected results, or a section cannot be verified — output the available sections with a [DATA-GAP] or [CONN-DOWN] flag. Never fabricate signal.
