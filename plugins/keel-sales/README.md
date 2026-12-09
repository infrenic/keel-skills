# keel-sales

Prepare for discovery calls in five minutes and turn every call into follow-up that moves the deal: an honest view of what you still do not know, an email the buyer finds useful, a shared plan with dates, and a clean CRM.

The agent drafts; you approve. Nothing is emailed, shared, scheduled or written to the CRM without your explicit yes.

Pairs with `keel-leads` (account briefs feed call prep) and `keel-outreach` (interested replies become calls).

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-sales@keel-skills
```

Inside Claude Code, run the same commands with a leading slash (`/plugin marketplace add ...`). On claude.ai, zip a skill folder (for example `plugins/keel-sales/skills/discovery-call-prep`) and upload it under **Customize → Skills**.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`discovery-call-prep`](skills/discovery-call-prep/SKILL.md) | One-page brief: account snapshot, attendees, hypotheses, discovery questions (pain, impact, decision process, timeline, budget), likely objections with honest responses, desired next step | "Prep me for my 2pm with Northwind's head of ops" |
| [`deal-follow-up`](skills/deal-follow-up/SKILL.md) | From a transcript or notes: call summary, MEDDICC gaps, follow-up email, mutual action plan, CRM update draft, close-plan next steps | "Here's the Granola transcript from today's call. Draft the follow-up and update the deal" |

References: a [discovery question bank](skills/discovery-call-prep/references/discovery-question-bank.md) and a [mutual action plan template](skills/deal-follow-up/references/mutual-action-plan.md).

## Recommended connectors

All optional. Without connectors, paste notes, emails and the calendar invite and the skills still work.

| Connector | Why | Cost notes |
|---|---|---|
| **HubSpot** (official remote MCP) | Deal history before the call; stage, notes and tasks after it (on approval) | Free and Starter tiers exist; MCP plan requirements not verified |
| **Pipedrive** (official MCP, `https://mcp.pipedrive.ai/mcp`, since June 2026) | Same jobs, for teams on Pipedrive | Check pipedrive.com; MCP plan requirements not verified |
| **Granola** (official connector) | Call transcripts and notes for `deal-follow-up` | Connector on every plan; Basic reaches the last 30 days, and transcripts and full history need Business or Enterprise (vendor docs) |
| **Fathom**, **Gong**, **Fireflies**, **Otter** or **Zoom** | Alternative notetakers with Claude connectors or MCP servers | Varies by vendor and plan; not verified |
| **Google Calendar** or **Microsoft 365** | Attendees and meeting details for call prep | Included with your workspace |
| **Calendly** | Propose times in follow-up emails | Free and paid tiers |
| Web search (or **Exa** / **Firecrawl**) | Fresh news on the account before a call | Usage-based |

Attio is popular with startups but, as of December 2026, has only a community MCP server (`kesslerio/attio-mcp-server`) and no confirmed official one. Pick HubSpot or Pipedrive if first-party support matters to you.

## Example prompts

- "Prep me for tomorrow's discovery call with Contoso. Attendees are in my calendar; use the account brief from last week."
- "What objections should I expect from a CFO at a 50-person agency, and how do I answer them honestly?"
- "Summarise this Fathom call, show me the MEDDICC gaps, and draft the follow-up email."
- "Draft a mutual action plan working back from their 1 March go-live."
- "Show me the CRM changes you'd make for this deal before you make them."

## Further reading

- Anthropic `sales` plugin (knowledge-work-plugins): <https://github.com/anthropics/knowledge-work-plugins/tree/main/sales>
- HubSpot remote MCP server: <https://developers.hubspot.com/docs/build-with-ai/remote-mcp-server>
- Pipedrive MCP server: <https://www.pipedrive.com/en/features/mcp-server>
- Granola MCP docs: <https://docs.granola.ai/help-center/sharing/integrations/mcp>
- Fathom connector: <https://claude.com/marketplace/connectors/fathom>
- Attio community MCP server: <https://github.com/kesslerio/attio-mcp-server>
