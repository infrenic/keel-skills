# Onboarding templates

## Handoff summary

```
# Handoff: <Customer> (closed <YYYY-MM-DD>, start <YYYY-MM-DD>)
Seller: <name>   Onboarding owner: <name>   Contract: <products, term, value> [source]

## Why they bought (their words)
- "<short quote>" (<source, date>)

## Expected outcome
- Goal: <measurable outcome> by <date>  | Measured by: <how>  | Status: stated / to confirm

## Stakeholders
| Role | Name | Title | Involvement | Contact preference |
| Economic buyer | | | | |
| Champion | | | | |
| Project lead / admin | | | | |
| End users (team, count) | | | | |
| IT / security | | | | |

## Promised by sales
| Promise | Source | Standard? | Status | Action needed |

## Technical context
- Systems to integrate, data to migrate, SSO/security requirements, constraints

## Risks and open questions
- <risk> | <evidence> | <proposed mitigation>
```

## Milestones table

| # | Milestone | Done when | Customer owner | Our owner | Target date | Status |
|---|---|---|---|---|---|---|
| 1 | Kickoff held | Goals confirmed in writing | | | | |
| 2 | Technical setup | <integration live, SSO configured> | | | | |
| 3 | First users active | <N users completed key action> | | | | |
| 4 | First-value moment | <specific result> | | | | |
| 5 | Team rollout | <N% of licensed users active weekly> | | | | |
| 6 | First business review | Progress against goals reviewed with economic buyer | | | | |

## Kickoff agenda (45 to 60 minutes)

```
Pre-read (sent 2 working days before): handoff-based draft of goals and milestones, attendee list, technical prerequisites.

1. Introductions and roles (5 min): who does what on each side.
2. Why you chose us and what success looks like (10 min): confirm goals and measures in their words; agree the first-value moment.
3. Plan walkthrough (15 min): milestones, owners, dates; adjust live.
4. Technical prerequisites (10 min): access, integrations, data, security review.
5. Ways of working (5 min): meeting cadence, channel (email, shared Slack), escalation path.
6. Risks and concerns (5 min): what could get in the way.
7. Next steps (5 min): actions with owners and dates; confirm next meeting.

Questions that must be answered:
- Which goal matters most if we can only achieve one this quarter?
- Who signs off that a milestone is done?
- What internal events (launches, audits, holidays, budget cycles) affect the timeline?
- Who else needs to be involved who is not here?
```

## Success plan structure

```
# <Customer> success plan (draft, <date>)
Goals and measures | First-value moment | Milestones table | Responsibilities (RACI-light)
Communication cadence | Escalation path | Review dates | Change log
```

## Default risk signals

| Signal | Default threshold (adjust to product) | Where measured | Play |
|---|---|---|---|
| Kickoff not held | Not scheduled within 5 working days of start | Calendar, CRM | Owner calls champion; offer two times; involve seller |
| Champion unresponsive | No reply to 2 messages over 7 days | Email, CRM | Try another stakeholder; ask seller for a warm nudge |
| Setup milestone missed | More than 5 working days late | Success plan | Offer a working session; identify blocker; reset date with customer |
| Low activation | Under 30% of invited users active after 2 weeks | Product analytics | Targeted end-user training; check invites and permissions |
| Key feature unused | Core action not performed after setup | Product analytics | Short walkthrough; check the use case matches |
| Sponsor change | Economic buyer or champion leaves | CRM, email, news | Re-run goals with new sponsor; re-confirm value |
| Support friction | 2 or more unresolved tickets older than 5 days | Support tool | Escalate internally; give the customer a dated update |
| Promise gap | A sales promise not delivered by its date | Handoff log | Tell the customer early with a plan; involve leadership if material |

Risk rating: **high** if any sponsor change, promise gap or two or more signals; **medium** if one signal; **low** if none.
