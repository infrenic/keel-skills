# Go/no-go output template

```markdown
# Launch readiness: <product / release>

- Date: <YYYY-MM-DD>
- Launch scope: <audience, regions, date>
- Environments checked: <production URL, staging URL, repo @ commit>
- Reviewed by: Claude with <name>
- Decision owner: <name>

## Recommendation: <GO | CONDITIONAL GO | NO-GO>

<Two or three sentences: the deciding reasons.>

## Blockers and highs

| # | Severity | Area | Issue | Evidence | Fix | Owner | Due |
|---|---|---|---|---|---|---|---|
| 1 | Blocker | Payments | Webhook signature not verified | `api/webhooks/stripe.ts` L14 parses raw body without signature check | Verify signature with the provider SDK; reject on failure | <name> | <date> |

## Conditions for go (if conditional)

1. <condition, owner, deadline>

## Section scores

| Section | Passed / applicable | Blockers | Highs | Unverified |
|---|---|---|---|---|
| Security | x / y | | | |
| Payments | | | | |
| Monitoring | | | | |
| Analytics | | | | |
| Performance | | | | |
| SEO | | | | |
| Legal and consent | | | | |
| Data and recovery | | | | |
| Release and rollback | | | | |

## Critical path walkthrough

| Path | Result | Evidence |
|---|---|---|
| Sign up, verify, log in | pass/fail | <screenshot / log> |
| Password reset | | |
| Core action | | |
| Upgrade and pay (test mode) | | |
| Cancel / downgrade | | |
| Delete account | | |

## Unverified items and accepted risks

| Item | Why unverified / risk | Accepted by | Date |
|---|---|---|---|

## Launch-day runbook

- Launch window: <time, timezone>
- Watching: <who> on <error tracker, uptime, payments dashboard, support inbox>
- Healthy looks like: <error rate, signup rate, payment success rate>
- Rollback trigger: <e.g. error rate above X% for 10 min; payment failures; data integrity issue>
- Rollback steps:
  1. <...>
  2. <...>
- Communication: <status page, email template, social post owner>
- Check-ins: +1 h, +4 h, +24 h, +72 h

## Full checklist results

<Section by section: item, status (Pass / Fail / Unverified / N/A), evidence or reason.>

---
This is a readiness review based on the evidence listed. It is not a penetration test, security audit or legal advice.
```
