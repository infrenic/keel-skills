# keel-marketing

Marketing skills for a small B2B or AI company: turn one idea into a week of content, find out why you are or are not found in search and AI assistants, run launches that respect the communities you launch in, build landing pages that convert, and run paid campaigns that stop spending when they stop learning. Every skill reads your `company-context.md` (from `keel-foundation`) for audience, offer and voice. Every skill drafts first and waits for your approval before anything is posted, sent, scheduled or spent.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

In Claude Code:

```
/plugin marketplace add infrenic/keel-skills
/plugin install keel-marketing@keel-skills
```

On Claude Code 2.1.275 or later, one step also works: `/plugin install keel-marketing --marketplace infrenic/keel-skills`. For claude.ai, zip a skill folder (for example `skills/<skill-name>/`) and upload it under Customize > Skills.

## Skills

| Skill | What it does | Main output |
|---|---|---|
| [`content-engine`](skills/content-engine/SKILL.md) | Turns a pillar idea, voice memo or transcript into a pillar article, LinkedIn posts, an X thread, a newsletter and a short-video script, using staged files, a brand-voice check, a human editor pass and a schedule plan | `content/<date>-<slug>/` folder with one file per stage |
| [`seo-geo-audit`](skills/seo-geo-audit/SKILL.md) | Audits technical SEO, on-page, content gaps, entity and schema, and how often AI assistants cite you, with an honest view of what does not work (llms.txt) | Prioritised audit with quick wins and a strategic plan |
| [`product-launch`](skills/product-launch/SKILL.md) | Positioning, launch tier, asset checklist, per-channel plans with each platform's rules (Product Hunt, Show HN, Reddit, LinkedIn, X, email, communities), day-of run sheet and metrics | `launch/<slug>/` folder with plan, drafts, run sheet and retro |
| [`landing-page-cro`](skills/landing-page-cro/SKILL.md) | Writes or reviews a landing page for one audience and one action: hero, proof, objections, structure by awareness stage, form friction, speed and mobile, analytics events; reviews give ranked fixes and A/B test hypotheses with honest sample sizes | `landing-pages/<slug>/` page copy or dated review |
| [`paid-ads`](skills/paid-ads/SKILL.md) | Plans and writes LinkedIn, Google Search and Meta campaigns: budget sanity maths, audiences and keywords, copy and creative briefs within character limits, landing-page match, tracking, test matrix, weekly routine and stop-loss rules; creates only PAUSED drafts after approval | `paid/<campaign-slug>/` folder with plan, ads, tracking, rules and build sheet |

Works well with `keel-brand`: `content-engine`, `product-launch` and `landing-page-cro` call `brand-voice-check` when it is installed, and `founder-brand` covers the founder's own LinkedIn presence. `paid-ads` hands landing-page fixes to `landing-page-cro`.

## Recommended connectors

All optional. Each skill has a manual fallback.

| Connector | Why |
|---|---|
| Ahrefs or Semrush | Keyword, ranking, backlink and content-gap data; Ahrefs Brand Radar also tracks mentions in AI answers. |
| Google Search Console (community MCP server, read-only) | Real queries, impressions and indexing status for your own site. |
| Google Analytics 4 (official, read-only) | Landing-page traffic and conversion by device and source, AI-referral sessions and launch-day signups. |
| Amplitude, PostHog or Mixpanel | Funnel and form-step data for landing-page reviews. |
| Microsoft Clarity or Hotjar | Session recordings and heatmaps for landing-page reviews. |
| Browser or web fetch, PageSpeed Insights | Full-page screenshots at desktop and mobile widths; Core Web Vitals. |
| Meta Ads MCP (official, hosted) | Reporting, audiences and campaign drafts; new entities are created paused. Keep it read-only except for approved paused drafts. |
| Google Ads MCP (official, self-hosted) | Reporting and limited asset changes behind a confirm step; it cannot change bids or budgets. |
| Supermetrics, or a Campaign Manager export | LinkedIn Ads reporting; there is no official LinkedIn Ads MCP at the time of writing. |
| Typefully or Buffer | Queue approved posts to X, LinkedIn and other networks through official APIs. |
| Notion or Google Drive | Source voice memos, past posts and briefs; store drafts. |
| HubSpot, Klaviyo or Mailchimp | Draft newsletter and launch emails for a human to send; HubSpot also shows lead quality by ad source. |
| Canva or Figma | Social cards, Product Hunt gallery images, launch visuals, ad creative and landing-page wireframes. |

Pick one SEO tool, not both. Keep any connector that can publish, send or spend on a confirm step, and ads connectors read-only by default.

## Example prompts

- "Here's a transcript of my voice memo about why we stopped doing custom onboarding. Make this week's content from it."
- "Rerun the LinkedIn posts from the content folder for last Monday; the editor changed the pillar's second section."
- "Audit example.com for SEO and AI search. Competitors are A, B and C. We have Ahrefs connected."
- "Are we showing up when people ask ChatGPT for the best tools for <category>? What would change that?"
- "Should we add llms.txt?"
- "We ship team workspaces on the 14th. Is that a Tier 1 or Tier 2 launch, and what's the plan?"
- "Draft our Show HN post and maker comment. The repo is public and there's a no-signup demo."
- "Write a landing page for our demo request. Traffic comes from LinkedIn ads aimed at heads of finance."
- "Review example.com/pricing for conversion. Here are mobile and desktop screenshots and last month's GA4 numbers. What should we A/B test?"
- "We have $6k a month for paid. Plan LinkedIn and Google Search campaigns to book demos with RevOps leads."
- "Pull last week's Meta Ads results and tell me which ads hit the stop-loss rules."

## Further reading

Links only; the skills here are original Infrenic work.

- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins): Anthropic's business plugins, including `marketing` and `brand-voice`.
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills): a large community marketing skills library.
- [How I do content engineering with Claude Code (Ahrefs)](https://ahrefs.com/blog/how-i-do-content-engineering-with-claude-code/): a staged-file content pipeline with a human editor.
- [Ahrefs llms.txt study](https://ahrefs.com/blog/llmstxt-study/)
- [SE Ranking's llms.txt analysis, via Search Engine Journal](https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/561542/)
- [Search Engine Land: AI search engines cite Reddit, YouTube and LinkedIn most](https://searchengineland.com/ai-search-engines-cite-reddit-youtube-and-linkedin-most-study-473138)
- [Semrush: most-cited domains in AI search](https://www.semrush.com/blog/most-cited-domains-ai/)
- [Meta Ads MCP server overview](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) · [Google Ads MCP server](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server) · [Supermetrics LinkedIn Ads MCP](https://supermetrics.com/mcp/linkedin-ads-mcp)
- [Core Web Vitals thresholds (web.dev)](https://web.dev/articles/vitals) · [PageSpeed Insights](https://pagespeed.web.dev/)
- [Ahrefs MCP docs](https://docs.ahrefs.com/mcp/docs/introduction) · [Semrush MCP docs](https://developer.semrush.com/api/introduction/semrush-mcp) · [Google Analytics MCP](https://developers.google.com/analytics/devguides/MCP)
- [Typefully connector](https://claude.com/connectors/typefully) · [Buffer MCP](https://buffer.com/mcp)
- [Show HN guidelines](https://news.ycombinator.com/showhn.html) · [Hacker News guidelines](https://news.ycombinator.com/newsguidelines.html) · [Reddit Rules](https://redditinc.com/policies/reddit-rules)
- [FTC CAN-SPAM compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
