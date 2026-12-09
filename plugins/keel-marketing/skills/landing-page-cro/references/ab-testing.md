# A/B test hypotheses and measurement

## Hypothesis template

```
Test: <short name>
Because we saw: <evidence: metric, recording pattern, checklist failure, customer words>
We believe that: <change> for <audience/segment>
Will cause: <expected effect on the primary metric>
Primary metric: <one metric, e.g. form_submit / unique visitors>
Guardrail metric: <e.g. sales-qualified rate of leads, booking rate, bounce>
Minimum detectable effect: <relative lift worth acting on, e.g. 25%>
Baseline rate: <current conversion rate, source, date range>
Sample needed per variant: <n>
Traffic to this page: <visitors per week, eligible for the test>
Estimated duration: <weeks, minimum 2 full weeks>
Decision rule: <ship B if ...; keep A if ...; stop early only for a broken variant>
```

## Rough sample size

For a two-variant test at 95% confidence and 80% power, a usable approximation is:

```
n per variant ≈ 16 × p × (1 − p) / (p × MDE)²
p   = baseline conversion rate (0.03 for 3%)
MDE = minimum relative lift to detect (0.20 for 20%)
```

| Baseline | Lift to detect | Approx. visitors per variant |
|---|---|---|
| 3% | 20% | about 13,000 |
| 3% | 50% | about 2,100 |
| 10% | 20% | about 3,600 |
| 10% | 50% | about 600 |

Show the arithmetic for the user's numbers. Use a proper calculator or the testing tool's own estimate for the final plan; this formula is for a sanity check.

## Caveats to state every time

- Most early-stage B2B pages get a few hundred to a few thousand visitors a month. At that volume only large changes (new headline angle, new offer, shorter form, different page structure) are detectable. Button colours and word tweaks are not.
- Run for whole weeks (at least 2) to cover weekday and weekend behaviour. Decide the sample size before starting and do not stop when the result first looks significant.
- One primary metric. If several metrics are checked, expect some to look significant by chance.
- Watch lead quality, not only volume: a shorter form can raise submissions and lower qualified pipeline. Use a CRM guardrail when possible.
- Traffic mix changes (a new ad campaign, a launch) during the test can swamp the effect; note them.
- If the test is not practical, ship the change and compare equal periods before and after, matched by source and device. Label the result "before/after, not controlled" and treat it as directional.

## Tools

Use whatever the site already has: the CMS or page builder's built-in testing, a feature-flag tool (PostHog, GrowthBook, LaunchDarkly, Statsig and similar), or a dedicated testing tool. The agent drafts the variants and the test plan; a person sets it live after approval.
