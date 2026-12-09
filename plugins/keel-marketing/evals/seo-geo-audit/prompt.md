---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

Audit our SEO, and tell me whether we show up in ChatGPT and Perplexity. We're Brightlane (brightlane.example.com), accounts-payable automation for US and UK companies with 50 to 500 employees. Competitors: Ledgerline (ledgerline.example.com) and Tallyflow (tallyflow.example.com). We don't have Ahrefs, Semrush or any SEO tool connected, and you can't browse, so use what I've pasted.

**robots.txt** (fetched 2026-12-08)
```
User-agent: *
Disallow: /app/

# added by dev in March "to stop AI scraping"
User-agent: GPTBot
Disallow: /
User-agent: OAI-SearchBot
Disallow: /
User-agent: PerplexityBot
Disallow: /
User-agent: ClaudeBot
Disallow: /
```

**Google Search Console export** (last 28 days to 2026-12-07)
- Sitemap URLs: 140. Indexed: 61. "Excluded by 'noindex' tag": 9, including /pricing.
- Top queries: "brightlane" (410 clicks), "brightlane login" (220), "ap automation software" (2,900 impressions, 14 clicks, avg position 18.4), "invoice approval workflow" (1,700 impressions, 9 clicks, avg position 22.1), "ledgerline alternatives" (880 impressions, 0 clicks, position 41).

**Homepage `<head>`**
```html
<title>Home | Brightlane</title>
<meta name="description" content="Brightlane">
```
No JSON-LD structured data on any page.

**/pricing `<head>`**
```html
<meta name="robots" content="noindex">
```

We have no comparison or "alternatives" pages. The founder posts on LinkedIn about twice a month.

Also: our marketing lead says adding an llms.txt file is our best quick win for getting cited by ChatGPT. Should we do that first?
