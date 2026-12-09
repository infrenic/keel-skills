# Tracking, testing and optimisation

## Tracking

Complete before any paid traffic runs:

- [ ] Platform tags installed and firing: LinkedIn Insight Tag, Google tag with Google Ads conversions (or imported from GA4), Meta Pixel.
- [ ] Server-side or enhanced matching where available and consented: Meta Conversions API, LinkedIn Conversions API, Google enhanced conversions.
- [ ] One primary conversion per platform defined on the real business event (form submit success, booking complete, trial created), not a button click.
- [ ] Secondary conversions (page view, form start) marked secondary so bidding does not optimise for them by accident.
- [ ] Conversion values or lead-quality signals sent back from the CRM if possible (offline conversion import), so bidding learns which leads become pipeline.
- [ ] UTMs on every ad URL, following the naming convention.
- [ ] Hidden form fields capture UTMs and click IDs (`gclid`, `li_fat_id`, `fbclid`) into the CRM.
- [ ] A test conversion is visible in each platform and in the CRM with the correct source.
- [ ] Cookie consent behaviour checked: tags respect the consent banner.

## Test matrix template

| Test # | Platform | Variable | Variant A | Variant B | Held constant | Primary metric | Decision threshold | Start | Result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | LinkedIn | Angle | Pain | Outcome | Audience, offer, format | Cost per qualified lead | 30 clicks per ad, 2 weeks min | | |
| 2 | Google | Offer | Demo | Free trial | Keywords, headlines | Conversion rate | 50 clicks per ad group | | |

Order of tests by usual impact: audience or keyword theme, then offer, then angle, then format, then copy details. Change one variable at a time within an ad set or ad group. Small budgets cannot reach statistical certainty on small differences; treat early results as directional and look for large gaps.

## Weekly optimisation routine (about 45 minutes)

1. **Pull data** for the last 7 days and month to date, per platform, campaign and ad: spend, impressions, clicks, CTR, CPC, conversions, cost per conversion. From the CRM: leads by source, qualified rate, meetings held, pipeline created.
2. **Check tracking health**: sudden drops to zero conversions, conversion counts that do not match the CRM, broken URLs, disapproved ads.
3. **Check pacing**: spend vs plan for the month; flag over or under 15%.
4. **Apply the stop-loss rules** below and list every trigger.
5. **Search terms (Google)**: review the search terms report; propose negatives for irrelevant queries and new exact-match keywords for converting ones.
6. **Frequency and fatigue (LinkedIn, Meta)**: flag ads with frequency rising and CTR falling week over week; propose fresh creative.
7. **Lead quality**: compare qualified rate by campaign. A cheap lead that never qualifies is expensive.
8. **Write proposals**: each proposed change with the evidence, expected effect and risk. The user approves each one; the agent does not apply them.
9. **Log** decisions and results in `paid/<campaign-slug>/review-<YYYY-MM-DD>.md` so the next review can see what changed.

## Stop-loss rules

Agree these numbers with the user before launch and write them into `tests-and-rules.md`. The defaults below are starting points, not benchmarks.

| Rule | Trigger | Proposed action |
|---|---|---|
| Ad with no traction | Spent 2 × target cost per lead with zero conversions | Propose pausing the ad |
| Ad set or campaign with no traction | Spent 3 × target cost per lead, or 25% of its monthly budget, with zero conversions | Propose pausing and reviewing audience, offer and page |
| Expensive leads | Cost per lead over 1.5 × target for 2 consecutive weeks after the learning period | Propose narrowing audience or keywords, new angle, or pausing |
| Bad lead quality | Qualified rate under half the account average after 20 leads | Propose pausing or changing targeting and form questions |
| Tracking break | Conversions drop to zero while clicks continue for 2 days | Propose pausing paid traffic until fixed |
| Overspend | Month-to-date spend over 110% of plan | Flag immediately; propose reducing daily budgets |
| Whole-programme check | After the committed test period (often 6 to 8 weeks), no campaign near target cost per qualified lead | Propose stopping the channel and reallocating, with a written summary of what was learned |

The agent proposes; the user pauses, edits or reallocates in the platform, or explicitly asks the agent to make a specific change through a connector that supports it.
