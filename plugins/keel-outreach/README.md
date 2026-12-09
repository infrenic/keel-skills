# keel-outreach

Write outreach people do not mind receiving, make sure it can reach the inbox, keep it within the law, and handle the replies properly.

Claude researches and drafts; you approve and send. Cold email loads into your sequencer only as a paused draft after you say yes, and launching is a second, separate approval. LinkedIn messages are always sent by a person, because LinkedIn's terms ban automation tools.

Pairs with `keel-leads` (lead lists and account briefs feed the personalisation) and `keel-sales` (interested replies become discovery calls).

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-outreach@keel-skills
```

Inside Claude Code, run the same commands with a leading slash (`/plugin marketplace add ...`). On claude.ai, zip a skill folder (for example `plugins/keel-outreach/skills/cold-email-sequence`) and upload it under **Customize → Skills**.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`cold-email-sequence`](skills/cold-email-sequence/SKILL.md) | 4 to 6 step sequence with a first email under about 80 words, follow-up angles, subject lines, sourced personalisation, deliverability and CAN-SPAM / GDPR / PECR checks, benchmarks with sources | "Write a 5-step sequence for these 30 heads of data who are hiring analytics engineers" |
| [`linkedin-outreach`](skills/linkedin-outreach/SKILL.md) | Comment-first plans, connection notes, follow-ups and a manual daily routine with conservative volumes | "Draft connection notes and a 2-week comment plan for these 12 prospects" |
| [`reply-handling`](skills/reply-handling/SKILL.md) | Classifies replies (interested, objection, not now, referral, unsubscribe, out-of-office and more), drafts responses, suppresses opt-outs, drafts CRM updates | "Triage this week's replies from the Q1 campaign" |

`cold-email-sequence` includes a full [deliverability and compliance checklist](skills/cold-email-sequence/references/deliverability-checklist.md): separate sending domains, SPF/DKIM/DMARC, warmup ramp, volume caps, bounce and spam thresholds, one-click unsubscribe, and the CAN-SPAM, UK GDPR/PECR and EU points to check.

## Recommended connectors

All optional. Without a sequencer, the skills export a CSV and plain text to paste into your tool.

| Connector | Why | Cost notes |
|---|---|---|
| **Instantly** (official hosted MCP, API key) | Create draft campaigns, upload approved contacts, read replies and analytics | Growth reported at about $47/month monthly (about $37.60 annual); other sources list $37/$97/$358 tiers (third-party, mid-2026) |
| **Lemlist** (official MCP, `https://app.lemlist.com/mcp`, OAuth) | Same jobs as Instantly; also email plus manual-task steps | MCP reported as included from the entry Email plan (third-party); no independent price found |
| **Smartlead** (MCP) | Campaign diagnostics and reply data | $39 / $94 / $174 tiers reported (third-party); tool counts in its own docs conflict |
| **Gmail** or **Microsoft 365** | Read replies in the sending mailboxes for triage | Included with your workspace. Do not use a personal mailbox for cold sending |
| **HubSpot** or **Pipedrive** (official MCPs) | Suppression status, lifecycle stage, notes and tasks after approval | Free/entry tiers exist; MCP plan requirements not verified |
| **Google Postmaster Tools** (no connector; web) | Watch spam complaint rate and domain reputation | Free |

Prices come from third-party comparisons collected in December 2026 unless stated; check vendor sites before buying. A realistic small outbound stack (data, verifier, sequencer, domains and mailboxes) has been estimated at around $550/month by one third-party source; yours will vary.

**On LinkedIn automation tools** (for example HeyReach and similar): they have MCP servers, but LinkedIn's User Agreement prohibits automation and accounts can be restricted. These skills do not operate them. If you use one, that is your decision for your own account.

## Example prompts

- "Check my sending setup on outbound-acme.com against the deliverability checklist."
- "Write a 4-step sequence for tier A leads in this CSV. Our ask is a 15-minute call. Show me three rendered samples."
- "Load the approved sequence into Instantly as a paused draft." (Claude asks for confirmation first.)
- "Draft LinkedIn connection notes for these five people; I'll send them myself."
- "Here are 40 replies. Who's interested, who opted out, and what should I say to each?"

## Benchmarks to plan with

Measure replies, not opens. Published averages vary by method: Instantly 3.43% (2026 report), Hunter 4.5% (2025), Smartlead median 0.74%, Belkins 0.45% for strict net-new outreach. Small segments under 50 recipients did better in Woodpecker's data (5.8% vs 2.1%). Sources are linked in `cold-email-sequence`.

## Further reading

- Anthropic `sales` plugin (knowledge-work-plugins): <https://github.com/anthropics/knowledge-work-plugins/tree/main/sales>
- coreyhaines31/marketingskills: <https://github.com/coreyhaines31/marketingskills>
- Instantly MCP help: <https://help.instantly.ai/en/articles/12980002-instantly-mcp-model-context-protocol>
- Instantly Cold Email Benchmark 2026: <https://instantly.ai/cold-email-benchmark-report-2026>
- Google email sender guidelines: <https://support.google.com/a/answer/81126>
- Yahoo sender best practices: <https://senders.yahooinc.com/best-practices/>
- Microsoft Outlook high-volume sender requirements: <https://techcommunity.microsoft.com/blog/exchange/strengthening-email-ecosystem-outlooks-new-requirements-for-high-volume-senders/4399730>
- FTC CAN-SPAM compliance guide: <https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business>
- ICO business-to-business marketing: <https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/>
- LinkedIn Help, prohibited software and extensions: <https://www.linkedin.com/help/linkedin/answer/a1341387>
