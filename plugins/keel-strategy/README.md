# keel-strategy

Strategy work you can defend: competitor teardowns where every fact has a link and a date, pricing and packaging with the reasoning written down and a plan to test it, and market sizing built bottom-up and top-down with the weak assumptions named.

The agent researches and drafts; you decide. Nothing is published, shared, emailed or changed in a billing system without your explicit yes. No invented market numbers: every figure is cited, computed from your data, or labelled as an assumption.

Pairs with `keel-foundation` (company context supplies your offer, ICP and competitors) and `keel-sales` (battlecards feed call prep).

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-strategy@keel-skills
```

Inside Claude Code, run the same commands with a leading slash (`/plugin marketplace add infrenic/keel-skills`, then `/plugin install keel-strategy@keel-skills`). On claude.ai, zip a skill folder (for example `plugins/keel-strategy/skills/competitor-teardown`) and upload it under **Customize → Skills**.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`competitor-teardown`](skills/competitor-teardown/SKILL.md) | One to five competitors from public sources: positioning, ICP, pricing and packaging, product strengths and gaps, messaging, GTM motion. Comparison matrix, where we win and lose, counter-positioning and a battlecard, with an evidence log | "Tear down Acme and Globex and build a battlecard for each" |
| [`pricing-strategy`](skills/pricing-strategy/SKILL.md) | Value metric, good-better-best packages, free trial vs freemium, anchors, annual and enterprise terms, cited competitor benchmarks, willingness-to-pay research (Van Westendorp, interviews), a test plan and a pricing page draft | "Review our pricing. Most customers sit on the cheapest plan and sales discounts everything" |
| [`market-sizing`](skills/market-sizing/SKILL.md) | TAM, SAM and SOM bottom-up and top-down, reconciled, with sensitivity ranges, graded assumptions and an investor-ready summary | "Size the market for our product in the UK and EU for the seed deck" |

References: a [competitor source checklist](skills/competitor-teardown/references/source-checklist.md), a [battlecard template](skills/competitor-teardown/references/battlecard-template.md), [pricing frameworks and test plan](skills/pricing-strategy/references/pricing-frameworks.md), a [willingness-to-pay research guide](skills/pricing-strategy/references/wtp-research.md), a [pricing page template](skills/pricing-strategy/references/pricing-page-template.md) and a [market sizing model template](skills/market-sizing/references/sizing-model-template.md).

## Recommended connectors

All optional. Without connectors, the skills use ordinary web search and the data you paste.

| Connector | Why |
|---|---|
| Web search and page reading (for example **Exa** or **Firecrawl**) | Competitor sites, pricing pages, changelogs, reviews and public statistics, with URLs to cite |
| **Crunchbase** or a similar funding database | Competitor funding, investors and acquisitions |
| **HubSpot**, **Pipedrive** or **Salesforce** | Win/loss reasons, deal sizes and discounting, to ground battlecards, pricing and SOM |
| **Gong**, **Fathom** or **Granola** | Competitor and price mentions on real sales calls |
| **Stripe**, **Chargebee** or **Paddle** | Plan mix, average revenue per customer and upgrade patterns for pricing work |
| **PostHog**, **Amplitude** or **Mixpanel** | Usage per account to test candidate value metrics |
| **Apollo**, **ZoomInfo** or another B2B database | Counting companies by industry, size and region for bottom-up sizing |
| **Typeform**, **Tally** or **Google Forms** | Running Van Westendorp and other willingness-to-pay surveys |
| **Google Sheets** or **Excel** | A sizing or pricing model you can change yourself |

Check each vendor's site for current plans and connector availability before you buy.

## Example prompts

- "Do a teardown of our top three competitors from our company context. Focus on pricing and who they win with. Cite everything."
- "Globex just raised a Series B and launched a free tier. What changed and how should we respond?"
- "Should we move from per-seat pricing to usage-based? Here's our Stripe export."
- "Design good-better-best packages and draft the pricing page."
- "Write a Van Westendorp survey for mid-market finance teams and tell me how to read the results."
- "Check the TAM slide in our deck. Which assumptions would an investor challenge?"
- "Build a bottom-up SAM and SOM for selling to dental clinics in Germany, with low, base and high cases."

## Further reading

- Agent Skills specification: <https://agentskills.io>
- Van Westendorp's Price Sensitivity Meter (overview): <https://en.wikipedia.org/wiki/Van_Westendorp%27s_Price_Sensitivity_Meter>
- US Census Bureau, County Business Patterns (business counts by industry and size): <https://www.census.gov/programs-surveys/cbp.html>
- Eurostat, structural business statistics: <https://ec.europa.eu/eurostat/web/structural-business-statistics>
- UK ONS, business activity, size and location: <https://www.ons.gov.uk/businessindustryandtrade/business/activitysizeandlocation>
- Exa MCP server: <https://github.com/exa-labs/exa-mcp-server>
