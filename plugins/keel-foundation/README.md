# keel-foundation

The base layer for every other Keel plugin. `company-context` captures your ICP, offer, positioning, proof and brand voice once, in a single `company-context.md` file that the design, development, marketing, brand, leads, outreach, sales, presentations and video skills all read first. `skill-security-review` helps you decide whether a third-party skill, plugin or MCP server is safe to install, and how to connect it with the least access.

Install this plugin first.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

In Claude Code:

```
/plugin marketplace add infrenic/keel-skills
/plugin install keel-foundation@keel-skills
```

On Claude Code 2.1.275 or later, one step: `/plugin install keel-foundation --marketplace infrenic/keel-skills`.

On claude.ai, zip a skill folder (for example `skills/<skill-name>/`) and upload it under Customize > Skills.

## Skills

| Skill | What it does | Output |
|---|---|---|
| [`company-context`](skills/company-context/SKILL.md) | Interviews you and reads your site, deck and docs to document one-liner, ICP, offer and pricing, positioning versus alternatives, proof points, brand voice, channels and compliance notes. Updates the file with a reviewed diff later. | `company-context.md` ([template](skills/company-context/references/company-context-template.md)) |
| [`skill-security-review`](skills/skill-security-review/SKILL.md) | Vets a skill, plugin, marketplace or MCP server before install: source, maintainer, licence, every file read, red-flag search, blast radius, least-privilege setup. | Review with a verdict: install, install with changes, or reject |

## Where `company-context.md` lives

- **Claude Code / Cowork:** the project root. Commit it to private repos; keep it out of public ones if it holds non-public pricing or customer names.
- **claude.ai Projects:** add it to the project's knowledge files and replace it whenever it changes.
- **Single chats:** attach it.

## Recommended connectors

All optional. Every skill has a manual fallback (paste text or upload files).

| Connector | Why |
|---|---|
| Web fetch or a browser connector | Lets `company-context` read your homepage, pricing and case-study pages directly. |
| Google Drive, Notion or SharePoint | Pulls your deck, one-pager and best emails as sources for positioning and voice. |
| CRM (HubSpot, Pipedrive, Attio) | Closed-won accounts give a factual ICP instead of a guessed one; use read-only scopes. |
| Meeting notes or call recorder | Buyer language for pains, triggers and objections comes straight from real calls. |
| GitHub (`gh` CLI or GitHub MCP) | Lets `skill-security-review` read a repository's files, history and maintainers without running anything. |

## Example prompts

- "Set up my company context from our website and this deck."
- "Update company-context: we raised prices and added an enterprise plan."
- "Interview me to write our ICP and brand voice."
- "Is this plugin safe to install? https://github.com/<owner>/<repo>"
- "Review this .mcp.json before I add it, and tell me the least access it needs."
- "Audit the skills in ~/.claude/skills that I downloaded last month."

## Further reading

- [Agent Skills in Claude Code (docs)](https://code.claude.com/docs/en/skills)
- [Using skills in Claude (support article)](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [Plugin security (Claude Code docs)](https://code.claude.com/docs/en/plugins/security.md)
- [Anthropic's plugin marketplaces (docs)](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- [anthropics/skills](https://github.com/anthropics/skills)
- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
- [Snyk: ToxicSkills research](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)
- [Supabase MCP (read-only mode)](https://supabase.com/docs/guides/ai-tools/mcp)
