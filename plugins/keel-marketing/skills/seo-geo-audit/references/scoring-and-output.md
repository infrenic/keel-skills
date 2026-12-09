# Scoring and output format

## Scoring each finding

| Score | Impact | Effort |
|---|---|---|
| 3 | Affects pages that drive revenue or most traffic; or blocks indexing | More than 2 weeks, or needs engineering plus content |
| 2 | Affects a meaningful group of pages or a key buyer question | 2 to 10 days |
| 1 | Hygiene or a single low-traffic page | Under a day |

Confidence: **high** (measured with a connector or verified on the page), **medium** (sampled or partly measured), **low** (estimated or inferred).

Priority = impact x (4 - effort). Sort by priority, then confidence. A priority of 6 or more with effort 1 or 2 is a quick win.

## Output structure

```markdown
# SEO and GEO audit: <domain>
Date: <YYYY-MM-DD>   Data sources: <connectors used, or "manual">

## Summary
- Where we stand (2 lines)
- Top 3 actions

## Baseline
| Metric | Value | Source | Date |
|---|---|---|---|
| Organic clicks, last 28 days | | | |
| Indexed pages / sitemap pages | | | |
| Buyer questions where we are cited by AI (sample of N) | x / N | manual sample | |
| Most-cited domains in our category's AI answers | | | |

## Findings
| # | Area | Finding | Evidence | Impact | Effort | Confidence | Fix |
|---|---|---|---|---|---|---|---|

## Quick wins (next 2 weeks)
1. <fix> - owner: <role> - estimate: <hours/days>

## Strategic plan
| Month | Initiative | Why | Success measure |
|---|---|---|---|

## Not worth doing now
- <item> - reason

## How we will measure
30 / 60 / 90-day checks: metrics, method, owner.

## Data gaps and assumptions
```
