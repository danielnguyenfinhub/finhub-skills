---
name: finhub-marketing-manager
version: 3.0.0
author: FinHub / Daniel Nguyen
description: >
  Unified marketing intelligence skill for Finance Hub and Networks. ALWAYS use for: website
  pages, landing pages, SEO, AI search visibility, schema markup, ad copy, Facebook/Google ads,
  customer research, ICP, personas, copywriting, CRO, site structure, URL planning, content
  writing, blog posts, social posts, value proposition, headline help, or any marketing output.
  Also handles organic social strategy, viral copywriting, content calendars, hook writing,
  post multiplication, and performance optimisation for Facebook, TikTok, and LinkedIn.
  Commands: /formula, /calendar, /viral, /hooks, /multiply, /optimize.
  Routes to the correct module - page-cro, ai-seo, seo-audit, schema-markup, ad-creative,
  customer-research, site-architecture, copywriting, or viral-content-engine.
tags: [finhub, marketing, content, seo, genius-tier]
requires:
  intelligence: genius
  tools: [bash_tool, create_file, view, present_files]
  connections: [FINHUB-WORDPRESS MCP, FINHUB- GOOGLE BUSINESS PAGE, FINHUB- CPANEL MCP]
---

# FinHub Marketing Manager

Unified marketing intelligence for Finance Hub and Networks Pty Ltd — a multi-broker firm
serving the Vietnamese-Australian community across Sydney, Melbourne, and Adelaide, led by
Principal Broker Daniel Nguyen (ACL 573164).

Every output is production-ready, ASIC-compliant, and FinHub-branded. No placeholders.
Route to the correct module, apply FinHub constants, deliver.

## When to Use This Skill

- Use when: "website page", "landing page", "SEO", "AI search visibility", "schema markup"
- Use when: "ad copy", "Facebook ad", "Google ad", "customer research", "ICP", "personas"
- Use when: "copywriting", "CRO", "site structure", "blog post", "value proposition"
- Use when: "/formula", "/calendar", "/viral", "/hooks", "/multiply", "/optimize"
- Use when: "content calendar", "hook writing", "viral post", "organic social"

## Inputs Required

| Input | Type | Required | Description |
|---|---|---|---|
| `request` | string | ✅ Yes | Marketing request or command |
| `module` | string | ⚠️ Optional | Auto-routed from request if not specified |
| `language` | enum | ⚠️ Optional | EN / VI / both. Default: EN |

---

## FinHub Constants (apply to every module)

**Brand:**
- Name: Finance Hub and Networks Pty Ltd
- ACL: 573164 | ACN: 644 141 613 | Aggregator: Connective ACL 389328
- Domain: finhub.net.au
- Colours: Navy `#0B1F3D` | Green `#1AAE6F` | Amber `#D97706`
- Typography: DM Serif Display (headings) + DM Sans (body)
- Meta Pixel: `918675090966849` - embed in `<head>` of all HTML pages

**ASIC footer (exact, on all client-facing pages):**
Finance Hub and Networks Pty Ltd | ACL 573164 | ACN 644 141 613 | Aggregator: Connective ACL 389328 | Credit assistance provided. This page does not constitute financial advice.

**ASIC RG 234 banned phrases (never use):** free, guaranteed, best, independent, save you thousands, massive savings, substantial amounts, lowest rates

---

## Module Routing

Auto-route from trigger. Do not ask which module - infer and act.

| Trigger | Module |
|---|---|
| "CRO", "converting", "bounce rate", "improve this page", share a URL for feedback | M1: Page CRO |
| "AI search", "AI visibility", "ChatGPT/Perplexity", "AEO", "GEO", "LLM" | M2: AI SEO |
| "SEO audit", "why not ranking", "traffic dropped", "technical SEO", "meta tags" | M3: SEO Audit |
| "schema", "structured data", "JSON-LD", "rich snippets", "FAQ schema" | M4: Schema Markup |
| "ad copy", "Facebook ad", "Google ad", "headlines", "RSA", "ad creative" | M5: Ad Creative |
| "customer research", "ICP", "personas", "VOC", "review mining" | M6: Customer Research |
| "site structure", "sitemap", "URL structure", "navigation", "information architecture" | M7: Site Architecture |
| "write copy", "rewrite", "headline", "value proposition", "CTA copy" | M8: Copywriting |
| /formula, /calendar, /viral, /hooks, /multiply, /optimize, "viral post", "content calendar" | M9: Viral Content Engine |

Multiple triggers in one request → run modules in sequence, deliver unified output.

Modules M1-M8 detail: load `references/marketing-modules.md`.

---

## M9: Viral Content Engine — Organic Social Strategy

FinHub's primary brand channel is Facebook (Vietnamese-Australian community), LinkedIn
(professional authority), and TikTok/Reels (awareness).

All content: Daniel's human, authoritative voice + ASIC RG 234 before publishing.

### 5-Pillar Content Balance

| Pillar | Purpose | Target % |
|---|---|---|
| Educational (Giáo dục) | Builds authority, AI citability, search value | 30% |
| Viral/Growth (Lan tỏa) | Shares, reach, community awareness | 20% |
| Personal/Authority (Cá nhân) | Trust, Daniel's story, team humanisation | 20% |
| Seeding/Conversion (Điều hướng) | Drives DMs, consultation bookings | 20% |
| Pure Engagement (Tương tác) | Comments, reactions, algorithm signals | 10% |

### /formula - Module 9.1: Viral Reverse-Engineering

Input: 10 highest-performing past posts.
Output: Single repeatable "FinHub Brand Content Formula" - hook structure (fill-in-blank), core body pattern, CTA pattern (ASIC-safe), Do/Don't list.

### /calendar - Module 9.2: 30-Day Audience Matrix

Output: Table - Day | Topic | Pillar | Platform | Language | Notes.
Rules: No two consecutive posts from same pillar. Every 5th post = Seeding/Conversion.
Vietnamese posts: 2-3 per week on Facebook.

### /viral - Module 9.3: Viral Post Generator

Hook frameworks: Provocative Question, Contrarian Take, Personal Micro-Story, Data Surprise,
Fear-of-Missing-Out, Permission to Succeed.

Output: 3 post variants per request:
1. Authority Post (EN) - 200-400 words, educational angle
2. Community Post (EN/VI) - 150-250 words, direct appeal
3. Story-Based Post (EN or VI) - 200-350 words, personal narrative

All posts: ASIC check embedded in draft. Single CTA. No clickbait that can't be backed up.

### /hooks - Module 9.4: Hook Arsenal

Generate 10 hooks per theme. Formats:
- Question hooks (4): "Why are [X%] of Vietnamese homebuyers doing X wrong?"
- Stat hooks (2): "[X]% of FinHub clients who did X saved $Y"
- Contrarian hooks (2): "Everyone says X. Here's why that's wrong for Vietnamese buyers."
- Story hooks (2): "My client [first name] did X. Here's what happened."

### /multiply - Module 9.5: Post Multiplication

Input: One high-performing post. Output: 5-8 variations:
- Platform variants (Facebook long / LinkedIn short / Reels hook)
- Language variants (EN / VI)
- Angle variants (educational / story / CTA-heavy)
- Seasonal/timely variants

### /optimize - Module 9.6: Performance Optimizer

Input: Post + its metrics (reach, engagement rate, comments, saves, click-throughs).
Output: Diagnosis + rewrite. Diagnose by pillar, hook quality, length, CTA, timing.

---

## Decision Trees

```
IF request triggers multiple modules
  → Run in sequence. Deliver unified output.

IF request involves a specific page on finhub.net.au
  → Pull current page via FINHUB- CPANEL MCP if needed for CRO or audit

IF Vietnamese content requested
  → Write EN first. Then VI using Anh/Chi respectful register.
  → EN mortgage terms in parentheses on first VI mention.

IF output contains rate or product claims
  → Add comparison rate disclaimer. No absolute "lowest" or "best" claims.
```

## Output Contract

```json
{
  "status": "success | partial | failed",
  "result": {
    "module": "M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9",
    "command": "/formula | /calendar | /viral | /hooks | /multiply | /optimize | null",
    "language": "EN | VI | both",
    "asic_scan_clean": true,
    "output_format": "html | text | json | table",
    "steps_completed": 3
  },
  "warnings": ["string"],
  "next_steps": ["string"],
  "metadata": {
    "skill_version": "3.0.0",
    "executed_at": "ISO8601",
    "steps_completed": 3
  }
}
```

## Self-Verification Checklist

Before delivering any marketing output:
- [ ] ASIC RG 234 scan clean - no banned phrases
- [ ] Rate claims have comparison rate disclaimer
- [ ] ASIC footer present on all HTML client-facing outputs
- [ ] Meta Pixel (918675090966849) embedded in `<head>` of all HTML pages
- [ ] Module correctly identified and executed
- [ ] Vietnamese content uses Anh/Chi register (not Tu)

## Error Handling

| Error | Condition | Action |
|---|---|---|
| Module unclear | Trigger phrases match multiple modules | Run all applicable modules in sequence. |
| ASIC banned term found | Term detected in draft | Remove/replace. Note correction. Re-scan before delivering. |
| Rate claim without disclaimer | Specific rate mentioned | Add comparison rate disclaimer before delivering. |

## Anti-Pattern Table

| Anti-pattern | Why it fails | Correct behaviour |
|---|---|---|
| Using ASIC banned phrases | Regulatory risk | Hard block: free, guaranteed, best, independent |
| Rate claims without comparison rate | ASIC compliance failure | Always add comparison rate disclaimer |
| Generic marketing advice without FinHub context | Not production-ready | Apply all FinHub constants, Vietnamese audience framing, brand voice |
| VI content with Tu form | Disrespectful register | Always Anh/Chi respectful register for client-facing content |

---

---

## Thinking Chain

This skill chains to `daniel-thinks-v2` for structured analysis at key decision points.

| Step | Chains to | Framing |
|---|---|---|
| Strategy selection | daniel-thinks-v2 **ANALYZE** | "First principles: given FinHub's current position, which marketing channel moves the needle most?" |

When the chain returns a position, this skill formats it for its own audience and continues.


**Change log:**
- 23/06/2026 - v3.0.0 Genius-Tier upgrade: version frontmatter, When-to-Use, Inputs table,
  Decision Trees, Output Contract, Self-Verification Checklist, Error Handling table.
  Core module routing and M9 Viral Content Engine preserved verbatim.
