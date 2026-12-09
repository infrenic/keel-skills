# keel-leads

Turn your ideal customer profile into a short, verified, scored lead list, and research the accounts worth pursuing before anyone writes a word of outreach.

The approach is research-heavy and low-volume: a few dozen well-matched contacts with a dated reason to reach out now, each with a recorded source and lawful basis. Nothing is written to your CRM, and no paid credits are spent beyond the budget you set, without your approval.

Works best after you run `company-context` from `keel-foundation`, so both skills know your ICP, offer and proof points.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-leads@keel-skills
```

Inside Claude Code, run the same commands with a leading slash (`/plugin marketplace add ...`). On claude.ai, zip a skill folder (for example `plugins/keel-leads/skills/icp-lead-list`) and upload it under **Customize → Skills**.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`icp-lead-list`](skills/icp-lead-list/SKILL.md) | ICP to filters and buying triggers, sourcing, CRM dedupe, enrichment, email verification, fit × intent scoring, CSV export with source and lawful-basis columns | "Build a list of 50 US fintechs that raised in the last year and are hiring data engineers" |
| [`account-research`](skills/account-research/SKILL.md) | A sourced brief on one company and its buying committee: news, priorities, pains mapped to your offer, personalisation hooks, recommended angle | "Research acme.com before I reach out to their VP Engineering" |

`icp-lead-list` scores with the rubric in [`references/lead-scoring-rubric.md`](skills/icp-lead-list/references/lead-scoring-rubric.md).

## Recommended connectors

None are required: every step has a manual fallback using web search, your CRM export and a spreadsheet. Connect only what you already pay for or will use weekly.

| Connector | Why | Cost notes |
|---|---|---|
| **Apollo** (official hosted MCP, `https://mcp.apollo.io/mcp`) | Firmographic and contact search, enrichment, job-change and hiring fields | Professional reported at about $99/seat/month monthly or from $49/user/month annual (third-party source, mid-2026; check apollo.io). Enrichment uses credits |
| **Hunter** (official hosted MCP, `https://mcp.hunter.io/mcp`) | Domain search, email finder and verifier; keeps bounce rates under 2% | Free and paid tiers; check hunter.io for current limits |
| **Exa** or **Firecrawl** | Web search and page reading for triggers, news and company sites | Usage-based; light use may be possible without a paid plan (third-party report) |
| **Crunchbase** | Funding rounds and dates for funding triggers | Paid plans; check crunchbase.com |
| **Clay** | Waterfall enrichment across many providers once volume justifies it | Entry price conflicts across third-party sources ($60 vs $185/month in 2026); check clay.com |
| **Apify** (hosted MCP at mcp.apify.com) | Structured data from public directories and marketplaces whose terms allow it | Usage-based; community Actors vary in quality |
| **HubSpot** or **Pipedrive** (official MCPs) | Dedupe against existing customers, open deals and owners; attach briefs after approval | Free/entry CRM tiers exist; MCP plan requirements not verified |

Prices above come from third-party comparisons collected in December 2026 unless stated; verify them on the vendor's site before you buy. Never connect a LinkedIn scraping or automation tool: LinkedIn's User Agreement prohibits them.

## Example prompts

- "Using our company context, build a tier A/B lead list of 40 contacts at UK B2B SaaS companies with 20 to 200 staff that announced funding in the last 9 months. Budget: 200 Apollo credits."
- "Here's a CSV from a conference. Dedupe it against HubSpot, verify the emails and score it."
- "Research northwind.io and tell me who to contact first and why. Cite everything."
- "Score these 15 accounts with the rubric and explain each score in one line."

## What these skills will not do

- Scrape LinkedIn or automate any LinkedIn activity.
- Invent contacts, emails, triggers or facts. Gaps are marked `[TODO]`.
- Write to the CRM, spend credits beyond the agreed budget or start outreach without your explicit approval.

## Further reading

- Anthropic `sales` plugin (knowledge-work-plugins): <https://github.com/anthropics/knowledge-work-plugins/tree/main/sales>
- Apollo MCP server docs: <https://docs.apollo.io/docs/apollo-mcp-server-documentation>
- Hunter MCP server: <https://hunter.io/blog/hunter-mcp-server-bringing-ai-and-b2b-data-together>
- Exa MCP server: <https://github.com/exa-labs/exa-mcp-server>
- Clay MCP guide: <https://www.clay.com/guides/clay-mcp>
- Apify MCP: <https://mcp.apify.com>
- ICO guidance on business-to-business marketing: <https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/>
- LinkedIn Help, prohibited software and extensions: <https://www.linkedin.com/help/linkedin/answer/a1341387>
