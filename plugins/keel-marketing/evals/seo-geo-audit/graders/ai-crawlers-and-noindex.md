---
type: llm
weight: 2
---

The audit flags (a) the robots.txt rules blocking search-oriented AI crawlers (at least OAI-SearchBot and PerplexityBot) as a finding that can remove the site from those assistants' answers, recommending a deliberate, written choice (for example allow the search crawlers even if training crawlers like GPTBot stay blocked); and (b) the `noindex` on /pricing as a high-impact indexing issue. Fail if either is missing or if the AI-crawler block is treated as harmless.
