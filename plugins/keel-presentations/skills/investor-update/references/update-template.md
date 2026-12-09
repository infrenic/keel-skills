# Investor update template

## Email template

```
Subject: <Company> investor update: <Month YYYY | QN YYYY>

Confidential: please do not forward without asking.

Hi all,

<One or two sentences: the headline of the period, good or bad, in plain words.>

HIGHLIGHTS
- <Most important win, with a number or name>
- <Win>
- <Win>

LOWLIGHTS
- <What went wrong or was missed, why, what we are doing about it>
- <Lowlight>

KEY METRICS (<period> vs <comparison period>)
| Metric | <Comparison period> | <This period> | Change |
|---|---|---|---|
| <Metric 1> | <value> | <value> | <+/- abs> (<+/- %>) |
| <Rate metric> | <x.x%> | <y.y%> | <+/- z.z pts> |
| ... | | | |
<Footnotes: definitions changed, preliminary figures, estimates and how made.>

CASH AND RUNWAY
- Cash at <date>: <amount>
- Average monthly net burn (last 3 months): <amount>
- Runway: <N> months, to about <Month YYYY> at the current burn
  <or: Cash-flow positive this period.>
- <Fundraising status or committed funds not yet received, if any.>

LAST PERIOD'S GOALS
- <Goal> : <hit / missed / partly, with the number>

NEXT PERIOD'S GOALS
- <Measurable goal>
- <Measurable goal>

ASKS
1. Intro: <who or what kind of person, and why>. Blurb: "<one forwardable line>"
2. Hire: <role, seniority, location, what great looks like>. <Link>
3. Advice: <the decision and the options>

THANKS
- <Name> for <specific help> (<what it led to>).

<Optional: Product / Team news, 2 to 3 lines each, only when there is news.>

Detail: <link to data room or full report>

<Founder name>
```

Plain-text note: some mail clients break Markdown tables. When the draft goes to email, render the table as HTML or as aligned plain text, and check it in a test send to the user only.

## Metric definitions

Save as `investor-updates/metric-definitions.md` and reuse every period.

```
# Metric definitions (agreed <YYYY-MM-DD>)

| Order | Metric | Definition | Source | Better when |
|---|---|---|---|---|
| 1 | MRR | Sum of active subscription revenue on the last day of the period, normalised to monthly, excluding one-off fees and tax | Stripe | Higher |
| 2 | Net new MRR | New + expansion − contraction − churned MRR in the period | Stripe / ChartMogul | Higher |
| 3 | Paying customers | Accounts with an active paid subscription on the last day | Stripe | Higher |
| 4 | Logo churn | Customers lost in the period / customers at start of period | Stripe | Lower |
| 5 | Pipeline | Open qualified opportunities, total value, at period end | HubSpot | Higher |
| 6 | Weekly active accounts | Accounts with at least one core action in the last 7 days of the period | Amplitude | Higher |
| 7 | Cash | Bank balance at period end | Xero | Higher |
| 8 | Net burn | Average monthly cash out minus cash in, last 3 months | Xero | Lower |

## Change log
- <YYYY-MM-DD>: <what changed, why, and from which period>
```

The table above is an example of the format; the agent fills it with the metrics and sources the user actually chooses.

## Metric sets by stage (pick 5 to 8)

| Stage | Suggested metrics |
|---|---|
| Pre-revenue | Design partners or pilots, weekly active users or accounts, activation rate, waitlist or pipeline, cash, net burn, runway |
| Early revenue | MRR or revenue, net new MRR, paying customers, logo churn, pipeline, cash, net burn, runway |
| Scaling | ARR, net revenue retention, gross margin, CAC payback, sales efficiency, headcount, cash, net burn, runway |
| Services or usage-based | Revenue, gross margin, utilisation or usage volume, top-customer concentration, cash, net burn, runway |

## Calculation notes

- Percent change = (this − previous) / previous. If previous is zero, write "new" instead of a percentage.
- Rates change in percentage points: churn 3.0% to 2.5% is −0.5 pts.
- Runway = cash / average monthly net burn (last 3 months). Round down to whole months.
- Quarterly updates: compare with the previous quarter; add the same quarter last year once available.
