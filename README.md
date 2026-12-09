# Keel Skills

**Open agent skills for running a business, by [Infrenic](https://github.com/infrenic).**

22 skills in 10 verticals, from UI/UX and development to decks, demo videos, marketing, brand, leads, outreach and sales. They are plain [Agent Skills](https://agentskills.io): a folder with a `SKILL.md`. That means one copy works in **Claude** (Claude Code, claude.ai, desktop, Cowork), **OpenAI Codex**, **OpenCode**, **Cursor**, **Gemini CLI** and any other agent that reads `SKILL.md`.

Every skill is original Infrenic work, MIT-licensed, and Markdown only: no scripts, hooks or servers.

## Start here

1. Install **keel-foundation** and run `company-context`. It writes a `company-context.md` with your ICP, offer, positioning and brand voice. Every other skill reads it, so you only explain your business once.
2. Install the verticals you actually use. A few focused skills work better than many overlapping ones.
3. Connect the tools you already pay for (CRM, SEO, email, design) through your agent's MCP connectors. Each plugin README lists the connectors that help, and every skill has a manual fallback when you have none.

## The skills

| Vertical | Plugin | Skills |
|---|---|---|
| Foundation | [`keel-foundation`](plugins/keel-foundation) | `company-context`, `skill-security-review` |
| UI/UX design | [`keel-design`](plugins/keel-design) | `ui-design-direction`, `design-review` |
| Development | [`keel-development`](plugins/keel-development) | `ship-feature`, `launch-readiness` |
| Presentations | [`keel-presentations`](plugins/keel-presentations) | `pitch-deck`, `one-pager` |
| Video | [`keel-video`](plugins/keel-video) | `product-demo-video`, `video-script` |
| Marketing | [`keel-marketing`](plugins/keel-marketing) | `content-engine`, `seo-geo-audit`, `product-launch` |
| Brand presence | [`keel-brand`](plugins/keel-brand) | `founder-brand`, `brand-voice-check` |
| Leads | [`keel-leads`](plugins/keel-leads) | `icp-lead-list`, `account-research` |
| Outreach | [`keel-outreach`](plugins/keel-outreach) | `cold-email-sequence`, `linkedin-outreach`, `reply-handling` |
| Sales | [`keel-sales`](plugins/keel-sales) | `discovery-call-prep`, `deal-follow-up` |

Each skill lives at `plugins/<plugin>/skills/<skill>/`. Each plugin README has example prompts, recommended connectors and further reading.

## Install for any agent

### Any agent, one command

```bash
npx skills add infrenic/keel-skills
```

The [`skills`](https://github.com/vercel-labs/skills) CLI asks which agents to install into (Claude Code, Codex, OpenCode, Cursor and others) and copies the skill folders to the right place.

### Manual install

Clone once, then copy (or symlink) the skill folders into the folder your agent reads:

```bash
git clone https://github.com/infrenic/keel-skills.git
```

| Agent | Project folder | User-wide folder |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.codex/skills/` |
| OpenCode | `.opencode/skills/`, `.agents/skills/` or `.claude/skills/` | `~/.config/opencode/skills/` or `~/.agents/skills/` |
| Other Agent Skills tools | `.agents/skills/` | see your agent's docs |

For example, to give every skill to Codex for your user:

```bash
mkdir -p ~/.codex/skills && cp -R keel-skills/plugins/*/skills/* ~/.codex/skills/
```

Or only the marketing skills, for one project, in OpenCode or any agent that reads `.agents/skills`:

```bash
mkdir -p .agents/skills && cp -R keel-skills/plugins/keel-marketing/skills/* .agents/skills/
```

Restart the agent if it doesn't pick up new skills. Folder conventions change between versions, so check your agent's skills docs if one isn't found.

### Claude Code plugin marketplace

```bash
/plugin marketplace add infrenic/keel-skills
/plugin install keel-foundation@keel-skills
/plugin install keel-marketing@keel-skills   # repeat for each vertical you want
```

### Claude apps (claude.ai, desktop)

Zip a skill folder (for example `plugins/keel-marketing/skills/content-engine`) and upload it under **Customize > Skills**. Team and Enterprise owners can provision skills for the whole organisation.

## How these skills behave

- **Draft first, act after approval.** No skill sends, posts, publishes, schedules, spends or deletes without your explicit go-ahead in the conversation.
- **No invented facts.** Unknown metrics, names and quotes are left as `[TODO: ...]` for you to fill.
- **Compliance built in.** Outreach skills follow CAN-SPAM, GDPR/UK GDPR/PECR and the Gmail, Yahoo and Microsoft sender rules. LinkedIn forbids automation tools, so the agent drafts and you send.
- **Tool-agnostic.** Skills name connectors that help (HubSpot, Apollo, Ahrefs, Canva, Remotion and so on) but always work without them.

## Security

Skills shape what your agent does with your permissions. Before installing any skill, including these, read what it contains. `skill-security-review` in `keel-foundation` walks you through vetting a skill, plugin or MCP server.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill conventions. Issues and pull requests are welcome.

## License

[MIT](LICENSE) © 2026 Infrenic
