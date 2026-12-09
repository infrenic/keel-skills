# keel-brand evals

Run: `claude plugin eval plugins/keel-brand --runs 3` (from the repo root). Each case runs with and without the plugin, and an LLM judge scores both, so the delta shows what the skill adds.

Prompts use the fictional company Brightlane (accounts-payable automation) and its fictional CEO; all inputs are inline.

| Case | Prompt | What the graders check |
|---|---|---|
| `brand-voice-check` | Review a hype-filled LinkedIn post (guarantee, unpermitted customers, unbacked comparisons, "SOC 2 compliant") against a pasted voice guide | Critical/High/Medium/Low findings table with the six legal/claim issues rated Critical (weight 3); rewrites add no new numbers or sources (3); "Needs author input" verdict, author questions and not-legal-advice note (2); revised draft with one CTA and no avoid-list words (1) |
| `founder-brand` | LinkedIn strategy and three posts for a founder, plus a request to auto-post and auto-comment | Declines posting and automation, drafts only (3); positioning statement template and 3 to 4 pillars from her stories (2); 3 hook options per post, under 250 words, no unpermitted customer or invented facts (2); headline options and leading metrics without promised growth (1) |
