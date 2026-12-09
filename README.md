# Keel Skills

**Open agent skills for running a business, by [Infrenic](https://github.com/infrenic).**

Keel Skills is a set of 22 skills that teach an AI agent how to do the work of a small company well: design and build the product, make decks and demo videos, market it, build a brand, find leads, reach out, and close customers. They are grouped into 10 plugins, one per area of the business.

Each skill is a plain [Agent Skill](https://agentskills.io): a folder containing a `SKILL.md` file of instructions, plus optional templates and checklists. Any agent that reads `SKILL.md` can use them, including **Claude** (Claude Code, claude.ai, the desktop app, Cowork), **OpenAI Codex**, **OpenCode**, **Cursor** and **Gemini CLI**.

Every skill is original Infrenic work, MIT-licensed, and Markdown only: no scripts, hooks or servers run when you install them.

## Contents

- [How it works](#how-it-works)
- [Start here](#start-here)
- [All plugins and skills](#all-plugins-and-skills)
- [Repository layout](#repository-layout)
- [Install for any agent](#install-for-any-agent)
- [How these skills behave](#how-these-skills-behave)
- [Security](#security)
- [FAQ](#faq)
- [Contributing](#contributing) and [License](#license)

## How it works

1. **You describe your business once.** The `company-context` skill interviews you and reads your website, deck and docs, then writes a `company-context.md` file: who you sell to (ICP), what you sell, how you are different, what you can prove, and how you sound.
2. **Every other skill reads that file first.** Ask for a cold email, a landing page review or a pitch deck, and the agent already knows your buyer, offer and voice. You don't repeat yourself.
3. **Skills trigger from plain requests.** Say "build me a lead list" or "prep me for my call with Acme" and the agent loads the matching skill. Each plugin README lists example prompts.
4. **Connectors make it faster, not required.** If your agent is connected to tools such as HubSpot, Apollo, Ahrefs, Canva or Playwright (usually through MCP), the skills use them. Without them, every skill has a manual fallback: paste text, upload files, or let the agent research the public web.
5. **You stay in control.** Skills draft, research and recommend. Nothing is sent, posted, scheduled, spent or deleted until you approve it.

## Start here

| Step | Do this | Why |
|---|---|---|
| 1 | Install `keel-foundation` and say "set up my company context" | Every other skill depends on `company-context.md` |
| 2 | Install only the plugins for the work you do now | Fewer, focused skills trigger more reliably and use less context |
| 3 | Connect the tools you already pay for (CRM, SEO, email, design) | Skills read and write through them, after your approval |
| 4 | Before adding anyone else's skills, run `skill-security-review` on them | Third-party skills run with your permissions |

A typical first week: `company-context`, then `icp-lead-list` and `cold-email-sequence` for pipeline, `founder-brand` for presence, and `pitch-deck` when you need a deck.

## All plugins and skills

The tables below describe every skill. Each plugin folder also has its own README with example prompts, recommended connectors (with costs where known) and further reading.

### Foundation: [`keel-foundation`](plugins/keel-foundation)

The base layer. Install this first.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`company-context`](plugins/keel-foundation/skills/company-context/SKILL.md) | Interviews you and reads your site, deck and docs to capture your one-liner, ICP (firmographics, roles, pains, buying triggers), offer and pricing, positioning, proof points, brand voice, channels and compliance notes. Every fact is tagged with its source; gaps are marked `[TODO]`. | "Set up my company context", "write our ICP", "capture our brand voice" | `company-context.md`, read by every other Keel skill |
| [`skill-security-review`](plugins/keel-foundation/skills/skill-security-review/SKILL.md) | Vets a third-party skill, plugin, marketplace or MCP server before you install it. Reads every file, checks source, licence and maintainer, flags network calls, credential access, obfuscation and prompt-injection text, and proposes least-privilege access. | "Is this skill safe?", "review this plugin before I install it", "audit this MCP server" | A verdict (install, install with changes, or reject) with evidence |

**Works well with:** a web fetch or browser connector; Google Drive, Notion or SharePoint; your CRM; a meeting notetaker; GitHub.

### UI/UX design: [`keel-design`](plugins/keel-design)

Distinctive, on-brand interfaces instead of the generic template look.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`ui-design-direction`](plugins/keel-design/skills/ui-design-direction/SKILL.md) | Sets the visual direction before any code is written. Gathers brand, audience and existing components (Figma, shadcn registry, CSS), commits to one clear aesthetic, and defines type scale, colour roles, spacing, radius and motion. | "Design the UI", "make it not look generic", "define our design tokens" | A design brief and a design-tokens file |
| [`design-review`](plugins/keel-design/skills/design-review/SKILL.md) | Reviews a built UI against its brief or mockup using real screenshots at several screen sizes. Checks hierarchy, spacing, typography, WCAG 2.2 AA contrast, keyboard and focus, empty, loading and error states, and responsiveness. | "Review the design", "does this match the mockup?", "check accessibility" | Ranked, specific fixes with measured values |

**Works well with:** Figma MCP, shadcn MCP, Claude Design, Playwright MCP, Chrome DevTools MCP, Claude in Chrome.

### Development: [`keel-development`](plugins/keel-development)

Ship changes safely, and know when the product is ready for real users.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`ship-feature`](plugins/keel-development/skills/ship-feature/SKILL.md) | Builds a feature in an existing codebase through a disciplined loop: plan, write failing tests first, implement in small commits on a branch or worktree, verify with the project's own typecheck, test, lint and build commands, then review. Never claims "done" without evidence. | "Build this feature", "implement this ticket", "fix this bug properly" | Working, tested code with command output as proof |
| [`launch-readiness`](plugins/keel-development/skills/launch-readiness/SKILL.md) | Pre-release check of a web product: security (secrets, auth, input validation, dependencies), payments, error monitoring, analytics, performance, SEO basics, legal pages, backups and restore, and the rollback plan. | "Are we ready to launch?", "pre-launch checklist", "go/no-go" | A go/no-go report with evidence for each item |

**Works well with:** GitHub, Context7, Playwright MCP, Chrome DevTools MCP, Vercel, Supabase (read-only), Stripe (test mode), Sentry.

### Presentations: [`keel-presentations`](plugins/keel-presentations)

Decks and one-pagers with a clear story, tight slides and clean exports.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`pitch-deck`](plugins/keel-presentations/skills/pitch-deck/SKILL.md) | Builds an investor, sales or product-update deck end to end: audience, narrative arc, one idea per slide, takeaway headlines, rules for data slides, and speaker notes. You approve the storyline before any slide is built. | "Make a pitch deck", "build our seed deck", "sales deck for prospects" | A PPTX file, HTML slides, or a deck in Canva, Gamma or Adobe Express |
| [`one-pager`](plugins/keel-presentations/skills/one-pager/SKILL.md) | Writes and lays out a one-page sales or investor brief with a fixed block layout, word limits and a check that it really fits on one page. | "Make a one-pager", "sales sheet", "investor teaser" | A print-ready PDF or HTML page |

**Works well with:** Claude Design, the `pptx` skill, Gamma, Canva, Adobe for creativity, Figma, Playwright (for PDF export).

### Video: [`keel-video`](plugins/keel-video)

Product demos and explainer videos, from script to render.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`product-demo-video`](plugins/keel-video/skills/product-demo-video/SKILL.md) | Produces a real product demo: a timed script (hook, problem, three key moments, call to action), a click-path recorded in the live product, voiceover, captions, callouts and zooms. You approve at each stage. | "Make a product demo video", "record a walkthrough of our app", "cut a vertical version" | Renders for your site (16:9), social (9:16) and LinkedIn (1:1) |
| [`video-script`](plugins/keel-video/skills/video-script/SKILL.md) | Writes scripts for short explainer, social and AI-avatar videos at 15, 30, 60 and 90 seconds: hook options, voiceover timed to the second, on-screen text, visual notes and platform specs. | "Write a 30-second explainer script", "TikTok or Reels script", "script for HeyGen" | A production-ready script for a presenter, avatar or motion tool |

**Works well with:** Playwright MCP (screen recording), ElevenLabs (voice), Remotion (composition and render), Descript, HeyGen HyperFrames, Synthesia, Arcade.

### Marketing: [`keel-marketing`](plugins/keel-marketing)

Content, search visibility (including AI assistants) and launches.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`content-engine`](plugins/keel-marketing/skills/content-engine/SKILL.md) | Turns one idea, voice memo or transcript into a week of channel-native content: pillar article, LinkedIn posts, X thread, newsletter and short-video script. Works in staged files, runs a brand-voice check and a human editor pass. | "Turn this into a week of content", "here's my voice memo, make posts" | Ready-to-edit drafts and a posting schedule |
| [`seo-geo-audit`](plugins/keel-marketing/skills/seo-geo-audit/SKILL.md) | Audits your site for classic search (technical, on-page, content gaps against competitors) and for visibility in AI assistants such as ChatGPT, Perplexity and AI Overviews (entity clarity, schema, citable answers, presence on LinkedIn, YouTube and Reddit). | "Audit our SEO", "are we showing up in ChatGPT?", "should we add llms.txt?" | A prioritised plan: quick wins and strategic work, with evidence |
| [`product-launch`](plugins/keel-marketing/skills/product-launch/SKILL.md) | Plans and runs a feature, product or company launch: positioning, launch tier, asset checklist, and a channel plan for Product Hunt, Show HN, Reddit, LinkedIn, X, email and communities that respects each one's rules. | "Plan our Product Hunt launch", "should we do a Show HN?", "launch checklist" | A launch plan, an hour-by-hour run sheet and post-launch metrics |

**Works well with:** Ahrefs or Semrush, Google Search Console, Google Analytics 4, Typefully or Buffer, Notion or Google Drive, HubSpot, Klaviyo or Mailchimp, Canva or Figma.

### Brand presence: [`keel-brand`](plugins/keel-brand)

Founder-led brand, and a voice check on everything before it ships.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`founder-brand`](plugins/keel-brand/skills/founder-brand/SKILL.md) | Builds the founder's presence, LinkedIn first, then X or YouTube: positioning statement, 3 to 4 content pillars, weekly cadence, post formats and hooks, comment strategy and a profile checklist. Drafts only; the founder posts. | "Help me build my LinkedIn presence", "what should I post about?", "fix my LinkedIn profile" | A 90-day plan with leading metrics, and draft posts |
| [`brand-voice-check`](plugins/keel-brand/skills/brand-voice-check/SKILL.md) | Reviews any draft against your voice and messaging. Flags off-voice words, unsupported claims, jargon, a missing call to action, and legal risks such as guarantees, comparative claims and customer names used without permission. | "Does this sound like us?", "is this on-brand?", "can we say this?" | Findings ranked by severity with before/after rewrites, plus a clean draft |

**Works well with:** Notion or Google Drive, a meeting notetaker, Typefully or Buffer, Canva or Figma.

### Leads: [`keel-leads`](plugins/keel-leads)

Find the right accounts and people, and know enough about them to reach out well.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`icp-lead-list`](plugins/keel-leads/skills/icp-lead-list/SKILL.md) | Turns your ICP into filters and buying triggers (hiring, funding, tech stack, job changes), sources accounts and contacts, removes ones already in your CRM, enriches them, verifies emails and scores each one on fit and intent with a transparent rubric. | "Build me a lead list", "find companies that just raised", "enrich and score these leads" | A scored CSV with source and lawful-basis columns |
| [`account-research`](plugins/keel-leads/skills/account-research/SKILL.md) | Researches one target account from public sources: what it does, recent news, stated priorities, likely pains mapped to your offer, the buying committee, and personalisation hooks. Every fact cites its source. | "Research this company", "who should I talk to at Acme?", "find a personalisation hook" | An account brief with a recommended outreach angle |

**Works well with:** Apollo, Hunter, Exa or Firecrawl, Crunchbase, Clay, Apify, HubSpot or Pipedrive.

### Outreach: [`keel-outreach`](plugins/keel-outreach)

Outreach people don't mind receiving, that reaches the inbox and stays within the law.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`cold-email-sequence`](plugins/keel-outreach/skills/cold-email-sequence/SKILL.md) | Writes a personalised 4 to 6 step sequence: a first email under about 80 words with one clear ask, follow-up angles, spacing and subject lines. Includes a deliverability check (sending domains, SPF/DKIM/DMARC, warmup, volume caps, one-click unsubscribe) and a CAN-SPAM and GDPR/UK GDPR/PECR check. | "Write a cold email sequence", "set up a campaign in Instantly", "why is nobody replying?" | A sequence ready to load into your sending tool, after approval |
| [`linkedin-outreach`](plugins/keel-outreach/skills/linkedin-outreach/SKILL.md) | Drafts connection notes, follow-ups and a comment-first engagement plan. LinkedIn forbids automation tools, so the agent drafts and you send every message by hand. | "Write a LinkedIn connection request", "follow up after they accepted" | Drafts plus a weekly engagement plan with safe daily volumes |
| [`reply-handling`](plugins/keel-outreach/skills/reply-handling/SKILL.md) | Sorts replies into interested, objection, not now, referral, unsubscribe and out-of-office, drafts the right response, honours opt-outs immediately and pauses sequences. | "Sort my replies", "how should I answer this?", "they asked to be removed" | Draft replies and proposed CRM updates |

**Works well with:** Instantly, Lemlist, Smartlead, Gmail or Microsoft 365, HubSpot or Pipedrive.

### Sales: [`keel-sales`](plugins/keel-sales)

Prepare for calls fast, and turn every call into progress on the deal.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`discovery-call-prep`](plugins/keel-sales/skills/discovery-call-prep/SKILL.md) | Prepares a one-page brief: account snapshot, attendees, hypotheses to test, discovery questions on pain, impact, decision process, timeline and budget, likely objections with honest answers, and the next step to aim for. | "Prep me for my call with Acme", "what should I ask?", "what objections should I expect?" | A one-page call brief with sources |
| [`deal-follow-up`](plugins/keel-sales/skills/deal-follow-up/SKILL.md) | Works from a call transcript or your notes to produce a summary, MEDDICC-style qualification gaps, a follow-up email, a mutual action plan, a CRM update and close-plan next steps. | "Write the follow-up from my call", "what are we missing on this deal?" | Drafts for the email, plan and CRM, sent or saved only after approval |

**Works well with:** HubSpot or Pipedrive, Granola, Fathom, Gong, Fireflies, Otter or Zoom, Google Calendar or Microsoft 365, Calendly.

## Repository layout

```
keel-skills/
├── README.md                     # this file
├── CONTRIBUTING.md               # conventions for writing and changing skills
├── LICENSE                       # MIT
├── .claude-plugin/
│   └── marketplace.json          # Claude Code marketplace listing all 10 plugins
└── plugins/
    └── keel-<area>/              # one plugin per business area, e.g. keel-marketing
        ├── README.md             # example prompts, connectors, costs, further reading
        ├── .claude-plugin/
        │   └── plugin.json       # plugin name, version, description
        └── skills/
            └── <skill-name>/     # e.g. content-engine
                ├── SKILL.md      # the instructions the agent follows
                └── references/   # templates and checklists, loaded only when needed
```

The `.claude-plugin` files are only used by Claude Code's plugin system. Every other agent just needs the `skills/<skill-name>/` folders.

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
/plugin install keel-marketing@keel-skills   # repeat for each plugin you want
```

Installing as a plugin lets you update all of a plugin's skills at once with `/plugin update`.

### Claude apps (claude.ai, desktop)

Zip a skill folder (for example `plugins/keel-marketing/skills/content-engine`) and upload it under **Customize > Skills**. Team and Enterprise owners can provision skills for the whole organisation. Add your `company-context.md` to a Claude project's knowledge so every chat in it can read it.

## How these skills behave

- **Draft first, act after approval.** No skill sends, posts, publishes, schedules, spends or deletes without your explicit go-ahead in the conversation.
- **No invented facts.** Unknown metrics, names, quotes and testimonials are left as `[TODO: ...]` for you to fill. Research skills cite a source for every fact.
- **Compliance built in.** Outreach skills follow CAN-SPAM, GDPR/UK GDPR/PECR and the Gmail, Yahoo and Microsoft bulk-sender rules. LinkedIn forbids automation tools, so the agent drafts and you send.
- **Tool-agnostic.** Skills name connectors that help but always work without them.
- **Honest benchmarks.** Where a skill quotes a number (reply rates, AI-citation studies, prices), it names the source and says when the source is a vendor.

## Security

Skills shape what your agent does with your permissions. Before installing any skill, including these, read what it contains. This repo is Markdown and JSON only. `skill-security-review` in `keel-foundation` walks you through vetting any other skill, plugin or MCP server, and connectors should get the least access they need (for example, a read-only database connection).

## FAQ

**Which agents does this work with?** Any agent that supports Agent Skills (`SKILL.md` folders): Claude Code, claude.ai, the Claude desktop app, Cowork, OpenAI Codex, OpenCode, Cursor, Gemini CLI and others.

**Do I need to install all 10 plugins?** No. Start with `keel-foundation` and add the areas you work on now.

**Do I need paid tools?** No. Every skill works with pasted text, uploaded files and public web research. Connectors such as a CRM or SEO tool make it faster. Each plugin README lists which ones help and what they cost, where known.

**Will it send emails or post for me?** Only if you connect a tool that can, and only after you approve each action. LinkedIn messages are always sent by you.

**How do I keep the skills up to date?** With the Claude Code marketplace, run `/plugin update`. With a manual install, `git pull` and copy again. With `npx skills`, run the add command again.

**Can I change a skill for my company?** Yes. They're MIT-licensed. Fork the repo or edit your local copy. Most company-specific details belong in `company-context.md`, not in the skills.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill conventions: structure, allowed frontmatter, agent-neutral wording, and guardrails every skill must keep. Issues and pull requests are welcome.

## License

[MIT](LICENSE) © 2026 Infrenic
