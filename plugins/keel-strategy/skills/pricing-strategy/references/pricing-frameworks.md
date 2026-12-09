# Pricing frameworks

## Value metric scoring rubric

Score each candidate metric 1 (poor) to 3 (strong) on each criterion. Write one line of evidence per score.

| Criterion | Question to ask | 1 | 3 |
|---|---|---|---|
| Value alignment | Does the metric rise when the customer gets more value? | Grows with our cost or effort, not their value | Tracks the outcome they buy for |
| Predictability | Can the buyer estimate next quarter's bill? | Volatile, surprising invoices | Easy to forecast and budget |
| Measurability | Can we count it reliably and can the customer verify it? | Disputed or hard to audit | Shown in product, unambiguous |
| Resistance to gaming | Would customers change behaviour to pay less in ways that hurt adoption? | Shared logins, throttled usage | Little incentive to game |
| Expansion potential | Does it grow naturally as the account succeeds? | Flat after purchase | Grows with adoption |
| Buyer familiarity | Do buyers and competitors already think in this unit? | Needs explaining every time | Matches procurement habits |

Total out of 18. A metric under 12 needs a strong reason. A hybrid (platform fee plus usage) is fine when no single metric scores well on both predictability and value alignment.

## Acquisition model comparison

| Model | Fits when | Risks | Primary metric |
|---|---|---|---|
| Free trial (time-limited, full or near-full product) | Value shows within the trial window; buyer can self-evaluate | Trial ends before setup is done; low intent sign-ups | Trial-to-paid conversion |
| Freemium (free forever, limited) | Low cost to serve; usage spreads to new buyers; large market | Free tier too generous; support load; few upgrades | Free-to-paid conversion and time to upgrade |
| Reverse trial | Premium features drive the "aha" moment; you also want a free floor | Users feel a loss on downgrade; more complex billing | Paid conversion at trial end, retained free users |
| Demo or sales-led | Complex setup, many stakeholders, high contract value | Slower cycle; expensive acquisition | Opportunity-to-close rate, cycle length |

## Good-better-best checklist

- Each tier has a named target buyer and a one-line "for teams who..." statement.
- Fences are capabilities the higher segment genuinely needs (security, administration, scale, support, advanced workflows), not arbitrary removals.
- The recommended tier is visually and verbally clear.
- Limits are expressed in the customer's language and shown before purchase.
- There is a path between tiers without a cliff (overages, add-ons or a sensible jump).
- The top self-serve tier and the enterprise plan do not overlap confusingly.

## Pricing test plan template

```
Test name:
Hypothesis: If we <change>, then <primary metric> will <direction> because <reason>.
Change: (exact prices, packages or page copy in control vs variant)
Audience: (new visitors only / region / segment / sales-quoted deals)
Allocation and duration: (split, start and end dates, minimum sample: estimate with the user's baseline and an online sample-size calculator; state the inputs)
Primary metric:
Guardrail metrics: (refund rate, churn after 60 days, support tickets about billing, sales cycle length)
Decision rule: (what result leads to ship, iterate or roll back)
Rollback plan:
Customer fairness and legal notes:
Owner and approver:
```

Low-traffic alternatives to split tests: sequential tests (before/after with a clear cut-off and seasonality note), price quotes in sales conversations with a logged outcome, painted-door tests for a new tier with clear disclosure, and structured interviews.
