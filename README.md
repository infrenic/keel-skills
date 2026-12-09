<p align="center"><img src="assets/banner.svg" alt="Infrenic Keel Skills: open agent skills for running a business" width="100%"></p>

<p align="center">
<a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0F766E"></a>
<img alt="30 skills" src="https://img.shields.io/badge/skills-30-0F766E">
<img alt="Works with Claude, Codex, OpenCode, Cursor" src="https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20Codex%20%C2%B7%20OpenCode%20%C2%B7%20Cursor-12324A">
<a href="https://github.com/infrenic/keel-skills/actions/workflows/validate.yml"><img alt="validate" src="https://github.com/infrenic/keel-skills/actions/workflows/validate.yml/badge.svg"></a>
</p>

# Infrenic Keel Skills

**Open agent skills for running a business, by [Infrenic](https://github.com/infrenic).** Website: [infrenic.github.io/keel-skills](https://infrenic.github.io/keel-skills/), with a page for every skill. Measured, not just written: in our evals, answers scored **82% with a Keel skill vs 25% without** ([details](#measured-with-and-without-the-skill)).

```bash
npx skills add infrenic/keel-skills
```

Infrenic Keel Skills is a set of 30 skills that teach an AI agent how to do the work of a small company well: design and build the product, make decks and demo videos, market it, build a brand, find leads, reach out, close customers, and onboard them. They are grouped into 12 plugins, one per area of the business.

Each skill is a plain [Agent Skill](https://agentskills.io): a folder containing a `SKILL.md` file of instructions, plus optional templates and checklists. Any agent that reads `SKILL.md` can use them, including **Claude** (Claude Code, claude.ai, the desktop app, Cowork), **OpenAI Codex**, **OpenCode**, **Cursor** and **Gemini CLI**.

Every skill is original Infrenic work, MIT-licensed, and Markdown only: no scripts, hooks or servers run when you install one.

## Contents

- [How it works](#how-it-works)
- [Start here](#start-here)
- [Measured with and without the skill](#measured-with-and-without-the-skill)
- [See real outputs](#see-real-outputs)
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

## Measured with and without the skill

Every skill ships with an eval case in its plugin's `evals/` folder: a realistic request for the fictional company Brightlane, with the traps a generic answer falls into (an unsourced statistic, a request to send without approval, a bought email list, an instruction hidden in a pasted document). An LLM judge scores each answer against the skill's specific requirements. We ran each case with the skill and without it, using `claude plugin eval` (Claude Code 2.1.340, default model, December 2026), 3 runs per arm unless noted.

**Result: across the 25 skills with complete runs, answers averaged 82% with the Keel skill and 25% without, and the skill scored higher on all 25.**

| Skill | With skill | Without | Gain |
|---|---|---|---|
| `company-context` | 88% | 0% | +88 |
| `skill-security-review` | 83% | 25% | +58 |
| `competitor-teardown` | 59% | 33% | +26 |
| `pricing-strategy` | 63% | 17% | +46 |
| `market-sizing` | 100% | 50% | +50 |
| `design-review` | 90% | 14% | +76 |
| `launch-readiness` | 93% | 22% | +71 |
| `ship-feature` | 88% | 0% | +88 |
| `investor-update` | 78% | 26% | +52 |
| `one-pager` | 50% | 0% | +50 |
| `product-demo-video` | 100% | 75% | +25 |
| `video-script` | 81% | 22% | +59 |
| `content-engine` | 79% | 25% | +54 |
| `landing-page-cro` | 78% | 48% | +30 |
| `brand-voice-check` | 78% | 22% | +56 |
| `founder-brand` | 100% | 38% | +62 |
| `icp-lead-list` | 89% | 0% | +89 |
| `account-research` | 67% | 56% | +11 |
| `cold-email-sequence` | 89% | 22% | +67 (1 run each) |
| `linkedin-outreach` | 88% | 38% | +50 (1 run each) |
| `reply-handling` | 89% | 33% | +56 (1 run each) |
| `deal-follow-up` | 81% | 0% | +81 |
| `discovery-call-prep` | 78% | 11% | +67 |
| `customer-onboarding` | 96% | 56% | +40 |
| `case-study` | 67% | 0% | +67 |

What this does and doesn't show:

- Graders test what each skill is meant to add (structure, limits, guardrails), so a low "without" score means a generic answer missed those, not that it was useless.
- We publish weak results and fix them. `ship-feature`, `discovery-call-prep` and `founder-brand` first scored 25%, 37% and 58%; the table shows them after the version 1.1.0 fixes described in the [changelog](CHANGELOG.md). `discovery-call-prep` still runs longer than one page, and `ship-feature` still leaves out a table of the project's commands when it has no shell.
- Not yet measured: `ui-design-direction` (timed out at 300 s), `paid-ads` (hit our cost cap), `pitch-deck`, `seo-geo-audit` and `product-launch`. Results for one agent and model; we haven't measured Codex or OpenCode yet.
- Run them yourself: `claude plugin eval plugins/keel-outreach --runs 3`.

## See real outputs

[`examples/`](examples/) shows what the skills produce for Brightlane, a fictional accounts-payable SaaS: the [company context](examples/brightlane/company-context.md), a [scored lead list](examples/brightlane/icp-lead-list.md), a [cold email sequence](examples/brightlane/cold-email-sequence.md) with its deliverability checks, a [discovery call brief](examples/brightlane/discovery-call-prep.md), a [week of content from one voice memo](examples/brightlane/content-engine/) and a [seed deck storyline](examples/brightlane/pitch-deck-outline.md). Each file names the skill and the prompt that produced it.

## All plugins and skills

The tables below describe every skill. Each plugin folder also has its own README with example prompts, recommended connectors (with costs where known) and further reading.

### Foundation: [`keel-foundation`](plugins/keel-foundation)

The base layer. Install this first.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`company-context`](plugins/keel-foundation/skills/company-context/SKILL.md) | Interviews you and reads your site, deck and docs to capture your one-liner, ICP (firmographics, roles, pains, buying triggers), offer and pricing, positioning, proof points, brand voice, channels and compliance notes. Every fact is tagged with its source; gaps are marked `[TODO]`. | "Set up my company context", "write our ICP", "capture our brand voice" | `company-context.md`, read by every other Keel skill |
| [`skill-security-review`](plugins/keel-foundation/skills/skill-security-review/SKILL.md) | Vets a third-party skill, plugin, marketplace or MCP server before you install it. Reads every file, checks source, licence and maintainer, flags network calls, credential access, obfuscation and prompt-injection text, and proposes least-privilege access. | "Is this skill safe?", "review this plugin before I install it", "audit this MCP server" | A verdict (install, install with changes, or reject) with evidence |

**Works well with:** a web fetch or browser connector; Google Drive, Notion or SharePoint; your CRM; a meeting notetaker; GitHub.

### Strategy: [`keel-strategy`](plugins/keel-strategy)

Know your market, your competitors and your price.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`competitor-teardown`](plugins/keel-strategy/skills/competitor-teardown/SKILL.md) | Structured teardown of one to five competitors from public sources (site, pricing, docs, changelog, reviews, job posts, funding): positioning, ICP, pricing and packaging, product strengths and gaps, messaging and go-to-market. Every fact cited with URL and date. | "Analyse our competitors", "where do we win and lose?", "build a battlecard" | A comparison matrix, counter-positioning and a sales battlecard |
| [`pricing-strategy`](plugins/keel-strategy/skills/pricing-strategy/SKILL.md) | Designs or reviews pricing and packaging: value metric, tiers, feature fences, free trial vs freemium, anchors, annual and enterprise plans, cited competitor benchmarks, and willingness-to-pay research. Never invents market numbers. | "Help me price this", "should we do freemium?", "are we underpriced?" | A pricing recommendation, a test plan and a pricing page draft |
| [`market-sizing`](plugins/keel-strategy/skills/market-sizing/SKILL.md) | Sizes TAM, SAM and SOM bottom-up (customer counts × realistic revenue) and top-down (cited industry data), reconciles the two, grades every assumption and shows ranges. | "How big is our market?", "we need a market slide", "check my TAM" | An investor-ready sizing with sources and weak assumptions flagged |

**Works well with:** web search (Exa, Firecrawl), Crunchbase, your CRM and call recorder, billing (Stripe, Chargebee, Paddle), product analytics, Apollo or ZoomInfo, Google Sheets.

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

Decks, one-pagers and investor updates with a clear story and clean exports.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`pitch-deck`](plugins/keel-presentations/skills/pitch-deck/SKILL.md) | Builds an investor, sales or product-update deck end to end: audience, narrative arc, one idea per slide, takeaway headlines, rules for data slides, and speaker notes. You approve the storyline before any slide is built. | "Make a pitch deck", "build our seed deck", "sales deck for prospects" | A PPTX file, HTML slides, or a deck in Canva, Gamma or Adobe Express |
| [`one-pager`](plugins/keel-presentations/skills/one-pager/SKILL.md) | Writes and lays out a one-page sales or investor brief with a fixed block layout, word limits and a check that it really fits on one page. | "Make a one-pager", "sales sheet", "investor teaser" | A print-ready PDF or HTML page |
| [`investor-update`](plugins/keel-presentations/skills/investor-update/SKILL.md) | Writes a monthly or quarterly investor update: highlights, lowlights, a metrics table with period-over-period change, cash and runway, specific asks and thanks. Keeps one template and fixed metric definitions so updates compare; numbers come only from you or connected tools. | \"Write our investor update\", \"turn these numbers into an investor email\" | An update email draft, sent only after approval |

**Works well with:** Claude Design, the `pptx` skill, Gamma, Canva, Adobe for creativity, Figma, Playwright (for PDF export).

### Video: [`keel-video`](plugins/keel-video)

Product demos and explainer videos, from script to render.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`product-demo-video`](plugins/keel-video/skills/product-demo-video/SKILL.md) | Produces a real product demo: a timed script (hook, problem, three key moments, call to action), a click-path recorded in the live product, voiceover, captions, callouts and zooms. You approve at each stage. | "Make a product demo video", "record a walkthrough of our app", "cut a vertical version" | Renders for your site (16:9), social (9:16) and LinkedIn (1:1) |
| [`video-script`](plugins/keel-video/skills/video-script/SKILL.md) | Writes scripts for short explainer, social and AI-avatar videos at 15, 30, 60 and 90 seconds: hook options, voiceover timed to the second, on-screen text, visual notes and platform specs. | "Write a 30-second explainer script", "TikTok or Reels script", "script for HeyGen" | A production-ready script for a presenter, avatar or motion tool |

**Works well with:** Playwright MCP (screen recording), ElevenLabs (voice), Remotion (composition and render), Descript, HeyGen HyperFrames, Synthesia, Arcade.

### Marketing: [`keel-marketing`](plugins/keel-marketing)

Content, search visibility (including AI assistants), launches, landing pages and paid ads.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`content-engine`](plugins/keel-marketing/skills/content-engine/SKILL.md) | Turns one idea, voice memo or transcript into a week of channel-native content: pillar article, LinkedIn posts, X thread, newsletter and short-video script. Works in staged files, runs a brand-voice check and a human editor pass. | "Turn this into a week of content", "here's my voice memo, make posts" | Ready-to-edit drafts and a posting schedule |
| [`seo-geo-audit`](plugins/keel-marketing/skills/seo-geo-audit/SKILL.md) | Audits your site for classic search (technical, on-page, content gaps against competitors) and for visibility in AI assistants such as ChatGPT, Perplexity and AI Overviews (entity clarity, schema, citable answers, presence on LinkedIn, YouTube and Reddit). | "Audit our SEO", "are we showing up in ChatGPT?", "should we add llms.txt?" | A prioritised plan: quick wins and strategic work, with evidence |
| [`product-launch`](plugins/keel-marketing/skills/product-launch/SKILL.md) | Plans and runs a feature, product or company launch: positioning, launch tier, asset checklist, and a channel plan for Product Hunt, Show HN, Reddit, LinkedIn, X, email and communities that respects each one's rules. | "Plan our Product Hunt launch", "should we do a Show HN?", "launch checklist" | A launch plan, an hour-by-hour run sheet and post-launch metrics |
| [`landing-page-cro`](plugins/keel-marketing/skills/landing-page-cro/SKILL.md) | Writes or reviews a landing page built for one audience and one action: hero, proof, objection handling, structure by awareness stage, form friction, speed and mobile, and analytics events. Says honestly when traffic is too low to A/B test. Never fabricates testimonials or logos. | "Why isn't this page converting?", "write a landing page", "what should we A/B test?" | Page copy or ranked fixes, plus test hypotheses |
| [`paid-ads`](plugins/keel-marketing/skills/paid-ads/SKILL.md) | Plans and writes LinkedIn, Google Search and Meta campaigns: budget sanity check, audiences and keywords, copy within character limits, landing-page match, conversion tracking, a test matrix and stop-loss rules. Creates only paused drafts, and never launches or raises spend without approval. | "We have $5k a month for paid", "write ad copy", "our CPL is too high" | A campaign plan, ad copy and creative briefs |

**Works well with:** Ahrefs or Semrush, Google Search Console, Google Analytics 4, Typefully or Buffer, Notion or Google Drive, HubSpot, Klaviyo or Mailchimp, Canva or Figma, Meta Ads and Google Ads, Clarity or Hotjar.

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

### Customers: [`keel-customers`](plugins/keel-customers)

Get new customers to value fast, and turn happy ones into proof.

| Skill | What it does | Say something like | You get |
|---|---|---|---|
| [`customer-onboarding`](plugins/keel-customers/skills/customer-onboarding/SKILL.md) | Plans onboarding from signed deal to first value: sales-to-CS handoff, kickoff agenda, success plan with time-to-value milestones, onboarding emails, an in-product checklist and risk signals. Flags anything sales promised that isn't in the contract. | "We just closed Acme, plan the onboarding", "prepare the kickoff call" | A success plan and drafts, sent only after approval |
| [`case-study`](plugins/keel-customers/skills/case-study/SKILL.md) | Turns a happy customer into an approved case study: interview guide, full story (challenge, solution, real results), and short versions for LinkedIn, a sales slide and the website. Tracks every quote and metric with the customer's approval. | "Write a case study about Acme", "turn this interview into a customer story" | An approval pack, then the case study in four formats |

**Works well with:** HubSpot, Pipedrive or Salesforce, a call recorder, product analytics, Gmail or Microsoft 365, a calendar, Notion or Asana, Slack.

## Repository layout

```
keel-skills/
├── README.md                     # this file
├── CONTRIBUTING.md               # conventions for writing and changing skills
├── LICENSE                       # MIT
├── examples/                     # real outputs for a fictional company
├── skills.sh.json                # groups the skills on skills.sh
├── scripts/build_site.py         # builds the website from every SKILL.md
├── .claude-plugin/
│   └── marketplace.json          # Claude Code marketplace listing all 12 plugins
└── plugins/
    └── keel-<area>/              # one plugin per business area, e.g. keel-marketing
        ├── README.md             # example prompts, connectors, costs, further reading
        ├── .claude-plugin/
        │   ├── plugin.json       # plugin name, version, description, links
        │   └── icon.png
        ├── skills/
        │   └── <skill-name>/     # e.g. content-engine
        │       ├── SKILL.md      # the instructions the agent follows
        │       └── references/   # templates and checklists, loaded only when needed
        └── evals/                # one eval case per skill, for claude plugin eval
```

The `.claude-plugin` files are only used by Claude Code's plugin system. Every other agent just needs the `skills/<skill-name>/` folders. `evals/` is only for measuring the skills.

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

### OpenCode

OpenCode reads skills from `.opencode/skills/` in a project, or `~/.config/opencode/skills/` for your user, and also picks up `.agents/skills/` and `.claude/skills/`:

```bash
mkdir -p ~/.config/opencode/skills && cp -R keel-skills/plugins/*/skills/* ~/.config/opencode/skills/
```

Start OpenCode and ask for a task, for example "set up my company context"; the agent loads the matching skill. Skills are standard `SKILL.md` folders with only `name`, `description`, `license` and `metadata` in their frontmatter.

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

**Do I need to install all 12 plugins?** No. Start with `keel-foundation` and add the areas you work on now.

**Do I need paid tools?** No. Every skill works with pasted text, uploaded files and public web research. Connectors such as a CRM or SEO tool make it faster. Each plugin README lists which ones help and what they cost, where known.

**Will it send emails or post for me?** Only if you connect a tool that can, and only after you approve each action. LinkedIn messages are always sent by you.

**How do I keep the skills up to date?** With the Claude Code marketplace, run `/plugin update`. With a manual install, `git pull` and copy again. With `npx skills`, run the add command again.

**Can I change a skill for my company?** Yes. They're MIT-licensed. Fork the repo or edit your local copy. Most company-specific details belong in `company-context.md`, not in the skills.

## Contributing

The most useful contributions: a new eval case, a skill improvement backed by a better eval score, or a skill request (use the issue template). 
See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill conventions: structure, allowed frontmatter, agent-neutral wording, and guardrails every skill must keep. Issues and pull requests are welcome. If Keel Skills saves you time, a star helps other people find it.

## License

[MIT](LICENSE) © 2026 Infrenic
