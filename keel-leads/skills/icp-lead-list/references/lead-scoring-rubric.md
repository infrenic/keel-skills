# Lead scoring rubric: fit × intent

Score each account on two independent axes, then multiply. Multiplying (rather than adding) means a perfect-fit account with no reason to buy now, or a hot signal at a company that will never buy, both stay low.

```
total_score = fit_score (0-5) × intent_score (0-5)   → 0 to 25
```

Adjust the criteria to the ICP in `company-context.md`, but keep the scale and write the changes down so every list is scored the same way.

## Fit score (0 to 5): could they buy?

Start at 0 and add one point for each criterion met. Any failed hard filter means the account is removed, not scored.

| +1 if... | Evidence to cite |
|---|---|
| Industry or sub-vertical matches the core ICP (not just an adjacent one) | Company site, data provider |
| Size is inside the sweet spot, not just inside the allowed range | Employee count, revenue band if available |
| Geography is one you can sell to and support today | HQ and contact country |
| Tech stack or business model makes the offer easy to adopt | Technographics, job descriptions, docs |
| A named persona who matches the buyer or champion exists and is reachable | Contact record with verified email |

## Intent score (0 to 5): is now a good time?

Take the strongest single signal, then add 1 for each additional independent signal, capped at 5. Every signal needs a dated public source.

| Base score | Signal |
|---|---|
| 0 | No signal found |
| 1 | Weak or old signal (more than 12 months), or a general fit indicator such as a relevant blog post |
| 2 | Funding round in the last 12 months, or headcount growth in the relevant team |
| 3 | New leader in the buying persona within 90 days, or a tech-stack change adjacent to the offer |
| 4 | Open role that describes the exact pain the offer solves, or a public statement of the problem (talk, post, job ad) |
| 5 | Direct engagement with you: inbound visit, content download, event conversation, referral |

Decay: halve the contribution of any signal older than 6 months (round down).

## Tiers

| Tier | Total | What to do |
|---|---|---|
| A | 16 to 25 | Research the account deeply (`account-research`) and write a fully personalised first email |
| B | 9 to 15 | Personalise the opener to the trigger; use a segment-level body |
| C | 4 to 8 | Hold, or add to a low-volume nurture once a trigger appears |
| Drop | 0 to 3 | Do not contact |

## Contact-level adjustments

The account score applies to every contact at that account, then:

- Mark the contact whose role best matches the champion persona as `primary`.
- If the only reachable contact is far from the persona (for example, an executive assistant), drop the account one tier.
- If `email_status` is `accept_all`, keep the score but note the deliverability risk.

## Writing the `score_reason`

One line, evidence first, no adjectives:

> Fit 4: fintech, 85 staff, US, uses dbt. Intent 4: hiring "first analytics engineer" (careers page, 2026-11-20) + new VP Data (press release, 2026-10-02). Total 16, tier A.

If you cannot write the reason with sources, lower the score.

## Calibrate after each batch

After replies come in, compare reply and meeting rates by tier. If tier B converts as well as tier A, the intent weights are off. Change one criterion at a time and record the change with the date.
