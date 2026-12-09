# keel-presentations

Pitch decks, one-pagers and investor updates with a clear narrative, tight slides and clean exports.

These skills write the story before the slides: a storyline of takeaway headlines that
the user approves, then slides with hard word limits, data rules and speaker notes, then
a file or editable design produced with whatever tools are connected. Investor updates
follow one fixed template and metric definitions so each month compares cleanly with the
last. Nothing is invented: missing facts are marked `[TODO]`.

## Skills

| Skill | What it does | Output |
|---|---|---|
| [`pitch-deck`](skills/pitch-deck/SKILL.md) | Investor, sales/customer and product update decks: deck type and audience, narrative arc, one idea per slide, takeaway headlines, data-slide rules, speaker notes, production and review | PPTX, PDF, HTML slides, or a Canva / Gamma / Adobe Express design; Markdown fallback |
| [`one-pager`](skills/one-pager/SKILL.md) | One-page sales or investor brief with a fixed block layout, word caps and a fit-to-one-page check | Print-ready PDF and HTML; Canva / Adobe Express optional |
| [`investor-update`](skills/investor-update/SKILL.md) | Monthly or quarterly investor update email: highlights, lowlights, key metrics table with period-over-period change, cash and runway, numbered asks and thanks, in a consistent template; numbers only from the user or connected tools | Email draft in Markdown with a sourced working table; mail draft only after approval |

All three skills read `company-context.md` from the `keel-foundation` plugin when it is
present, so ICP, positioning and voice do not need to be re-entered.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-presentations@keel-skills
```

On claude.ai, zip a skill folder (for example `plugins/keel-presentations/skills/pitch-deck`) and upload it under
**Customize → Skills**.

## Recommended connectors and tools

None is required. The skills check what is available and fall back to Markdown plus an
HTML or build script; `investor-update` falls back to numbers you paste.

| Tool | Why | Cost notes |
|---|---|---|
| Claude Design / Claude slides | Most Claude-native route: builds slides and one-pagers on your design system and exports PPTX, PDF, HTML or Canva | Included with Claude plans (plan availability has changed since launch; check your plan) |
| Anthropic `pptx` skill | Template-faithful PowerPoint files with speaker notes | Free with Claude; source-available licence |
| Gamma connector | Fastest route to a polished, editable deck; theme, density and audience set in plain language; exports PPTX/PDF | Free tier, paid tiers roughly $9 to $90/month by AI credits (third-party figures, not confirmed on Gamma's pricing page) |
| Canva connector | Finish and collaborate in Canva using brand kits and brand templates | Requires a Canva account; prices not verified here |
| Adobe for creativity connector | Push HTML designs into Adobe Express for editing; fonts, Stock and image edits | Available to free and paid Adobe users; not optimised for enterprise accounts |
| Figma connector | Read brand tokens and existing designs; handles Figma Slides links | Pricing and seats not verified here |
| Stripe, ChartMogul or Baremetrics | Revenue, MRR, customers and churn for investor updates (read-only) | Depends on your existing plan |
| QuickBooks or Xero | Cash balance and net burn for runway (read-only) | Depends on your existing plan |
| HubSpot, Salesforce or Pipedrive | Pipeline and bookings for investor updates (read-only) | Depends on your existing plan |
| GA4, Amplitude, PostHog or Mixpanel | Active users, activation and retention metrics (read-only) | GA4 MCP is free; others depend on plan |
| Google Sheets, Notion or Google Drive | The founder's metrics sheet and past updates | Depends on your existing plan |
| Gmail or Outlook | Create the update as an email draft after approval; the founder sends it | Depends on your existing plan |
| Playwright (or any headless browser) | Print HTML one-pagers to exact A4/Letter PDF | Free, open source |

No first-class Claude connector was found for Pitch or Beautiful.ai at the time of
writing; export PPTX and import it there if your team uses them.

## Example prompts

- "Build our seed deck. We're raising $1.5M; here are our metrics and the founder bios."
- "Turn this product memo into a 10-slide sales deck for heads of finance at mid-market SaaS companies."
- "Make a Q4 product update deck for our design partners, as a PPTX with speaker notes."
- "Our deck is 24 slides. Cut it to 12 and rewrite the headlines as takeaways."
- "Create a one-pager for prospects we meet at the conference, A4 PDF, with a QR code to book a demo."
- "Write an investor one-pager from our deck to send ahead of intro calls."
- "Draft our November investor update. Stripe and Xero are connected; we lost two customers and need intros to fintech CFOs."
- "Turn this metrics sheet into our Q3 update to angels, same format as last quarter's."

## Further reading

- Claude Design announcement: https://www.anthropic.com/news/claude-design-anthropic-labs
- Anthropic skills (includes `pptx`, `brand-guidelines`): https://github.com/anthropics/skills
- Gamma MCP server docs: https://developers.gamma.app/docs/gamma-mcp-server
- Canva MCP server setup: https://www.canva.dev/docs/connect/canva-mcp-server-setup
- Adobe for creativity connector: https://blog.adobe.com/en/publish/2026/04/28/adobe-for-creativity-connector
- Adobe for Claude help: https://helpx.adobe.com/creative-cloud/apps/integration-with-other-apps/adobe-connectors/adobe-for-claude.html
- Playwright MCP: https://github.com/microsoft/playwright-mcp
