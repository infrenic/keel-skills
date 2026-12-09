> **Fictional example.** Brightlane, its customers, prospects, people, numbers and URLs are all invented to show what Keel Skills produce. Any resemblance to real companies or people is coincidental. All domains use the reserved `example.com` / `example.net` names.
>
> **Skill:** [`cold-email-sequence`](../../plugins/keel-outreach/skills/cold-email-sequence/SKILL.md) (keel-outreach) · **Prompt:** "Write a cold email sequence for the batch 1 leads that are hiring for AP. Send from my mailboxes on brightlanehq. We use Instantly." · **Reads:** [`company-context.md`](company-context.md), [`icp-lead-list.md`](icp-lead-list.md)
>
> Benchmark figures and their links are real vendor publications quoted by the skill itself; everything about Brightlane is invented.

---

# Cold email sequence: "Before the AP hire" (Brightlane, batch 1)

Drafted 2026-12-08 for Dana Whitlock · Status: **draft for review. Not loaded into Instantly. Nothing scheduled or sent.**

## 0. Setup checked first

The skill runs the deliverability and compliance checklist **before** writing copy. Two findings changed the plan:

1. `getbrightlane.example.net` has no DMARC record. It is **removed from the send plan** until one is published. Sending uses `brightlanehq.example.net` only.
2. The UK legitimate interests assessment is not signed off (`company-context` section 9). The **7 UK contacts are excluded** from this launch. A UK version is drafted (sample 3) so it is ready when the LIA is.

The full checklist is in section 7.

## 1. Segment and angle

**Segment:** Controllers, finance managers and finance leaders at US accounts in batch 1 whose trigger is an open AP job ad. 14 contacts across 9 accounts, all `email_status = valid`, all `can-spam-opt-out`.

**Excluded from this segment, and why:**

| Who | Reason |
|---|---|
| 7 UK contacts (including Lindqvist Marine Parts) | UK LIA not signed off |
| Tidewater Lab Supply | `flagged-owned-by-nora-quill` |
| Wrenfield Builders Supply | Inbound (content download): gets a personal follow-up, not a cold sequence |
| 6 accept-all addresses | Dana chose not to accept the bounce risk in batch 1 |
| Accounts whose trigger is not an AP job ad | Different angle; they get their own sequence |

**Angle:** We are emailing controllers at US distributors, logistics firms and software companies with 80 to 340 staff because they have posted an AP job ad, which usually means bill volume has outgrown the team and approvals are being chased by hand; we help by letting the same team handle more invoices, with approvers signing off from email, Slack or Teams.

**The ask:** a 15-minute call before they fill the role.

**Proof used** (public only, from `company-context` section 5): the Pemberton Industrial Supply case study and the 1.6-day median approval time. The 64% approval-wait figure is **not used**: it is marked internal only.

## 2. Subject lines for step 1

1. `your AP specialist role` (uses the job title from `{{trigger_line}}`; written per contact)
2. `before the AP hire`
3. `{{company}} AP volume`

All are honest about the content. No fake "Re:" or "Fwd:". Step 2 is a genuine reply in the same thread, so it carries the real `Re:` the mail client adds.

## 3. The sequence

Spacing follows the skill's default. Day numbers are sending days in the recipient's time zone.

| Step | Day | Angle | Limit | Body words |
|---|---|---|---|---|
| 1 | 1 | Trigger, problem, one ask | under 80 | 74 |
| 2 | 4 | Same-thread reply, one new fact | under 50 | 46 |
| 3 | 8 | Second pain: vendor statements | under 70 | 53 |
| 4 | 12 | Something useful without replying | under 60 | 57 |
| 5 | 17 | Right person? | under 40 | 27 |
| 6 | 24 | Polite close | under 40 | 32 |

Word counts are for the Fernhill rendering, excluding greeting, signature and opt-out line. CFO and VP Finance contacts (3 of 14) get steps 1 to 4 only: the skill drops steps 5 and 6 for senior contacts.

### Step 1 (day 1)

Subject: one of the three above

> Hi {{first_name}},
>
> {{trigger_line}}
>
> When bill volume grows, a new AP hire usually spends their week keying bills and chasing approvers. Pemberton Industrial Supply hit that point at 1,900 invoices a month. With Brightlane, their two-person AP team kept up without a third hire, and touch time per invoice fell from 7.5 to 2.1 minutes.
>
> Worth 15 minutes to compare before you fill the role?
>
> Dana

### Step 2 (day 4, reply in the same thread)

> Hi {{first_name}}, one more data point. In October, the median bill in Brightlane went from received to approved in 1.6 days, across 38 customers. Most of that comes from approvers signing off by email or Slack instead of logging in. Is chasing approvals part of the new role?
>
> Dana

### Step 3 (day 8, new thread)

Subject: `vendor statements at month end`

> Hi {{first_name}}, a different question. When AP is stretched, vendor statement reconciliation tends to slide into the last days of close. Brightlane matches each statement against the bills already in your accounting system and lists only the mismatches, so the team reviews exceptions instead of ticking every line. Is that a month-end bottleneck at {{company}}?
>
> Dana

### Step 4 (day 12)

Subject: `a two-week AP test`

> Hi {{first_name}}, a test you can run without us. For two weeks, log three times for each bill: when it arrived, when it was entered and when it was approved. If most of the elapsed time sits between entry and approval, a new hire will mostly be chasing approvers, not entering bills. Either answer is useful before you hire.
>
> Dana

### Step 5 (day 17, skipped for CFO and VP Finance contacts)

> Hi {{first_name}}, if AP tools are someone else's call at {{company}}, who would be the right person to ask? A name is plenty, and I won't keep emailing you.
>
> Dana

### Step 6 (day 24, skipped for CFO and VP Finance contacts)

> Hi {{first_name}}, this is my last email about this. If AP volume becomes a problem later, reply to this thread any time and I'll pick it up. Good luck with the hire either way.
>
> Dana

### Footer on every step (US)

```
Dana Whitlock
Co-founder and CEO, Brightlane
Brightlane, Inc., 100 Example Avenue, Suite 400, Austin, TX 78701

Not relevant? Reply "no" and I won't email again, or unsubscribe: {{unsubscribe_link}}
```

### Extra footer lines for UK recipients (held until the LIA is signed)

```
I found your work email in a business contact database and on your company's
jobs page. We contact business addresses on the basis of legitimate interests;
our privacy notice explains how: https://brightlane.example.com/privacy
```

UK step 1 therefore carries one link (the privacy notice). That trades a little deliverability for transparency, which the UK basis requires.

## 4. Personalisation tokens

| Token | Source | Rule |
|---|---|---|
| `{{first_name}}`, `{{company}}` | lead list | Every row has a value |
| `{{trigger_line}}` | `trigger` + `trigger_source_url`, read by the agent | Written individually for every tier A contact; segment line for tier B: "Saw you're hiring for AP." |
| `{{unsubscribe_link}}` | Instantly | Set by the sequencer; one-click headers on |

Every one of the 14 rows has all four values. No fallback was needed.

## 5. Three rendered samples (real rows from batch 1)

**Sample 1: Fernhill Supply Co., Marisol Teague, Controller (tier A)**

> Subject: your AP specialist role
>
> Hi Marisol,
>
> Your AP Specialist posting mentions 2,000+ invoices a month and manual three-way matching.
>
> When bill volume grows, a new AP hire usually spends their week keying bills and chasing approvers. Pemberton Industrial Supply hit that point at 1,900 invoices a month. With Brightlane, their two-person AP team kept up without a third hire, and touch time per invoice fell from 7.5 to 2.1 minutes.
>
> Worth 15 minutes to compare before you fill the role?
>
> Dana
>
> Dana Whitlock · Co-founder and CEO, Brightlane · Brightlane, Inc., 100 Example Avenue, Suite 400, Austin, TX 78701
> Not relevant? Reply "no" and I won't email again, or unsubscribe: [link]

Source for the trigger line: <https://fernhillsupply.example.com/careers/ap-specialist> (2026-11-24).

**Sample 2: Brindle Analytics, Felix Navarro, Controller (tier A)**

> Subject: before the AP hire
>
> Hi Felix,
>
> Your Senior AP Accountant posting lists "chasing approvals across departments" as a core duty.
>
> When bill volume grows, a new AP hire usually spends their week keying bills and chasing approvers. Pemberton Industrial Supply hit that point at 1,900 invoices a month. With Brightlane, their two-person AP team kept up without a third hire, and touch time per invoice fell from 7.5 to 2.1 minutes.
>
> Worth 15 minutes to compare before you fill the role?
>
> Dana
>
> [US footer as above]

Source for the trigger line: <https://brindleanalytics.example.com/careers/senior-ap-accountant> (2026-11-30).

**Sample 3: Lindqvist Marine Parts Ltd, Callum Rees, Finance Manager (tier A, UK: rendered for review, held from sending)**

> Subject: before the AP hire
>
> Hi Callum,
>
> Saw the Purchase Ledger Clerk role on your jobs page.
>
> When bill volume grows, a new hire usually spends their week keying bills and chasing approvers. Pemberton Industrial Supply hit that point at 1,900 invoices a month. With Brightlane, their two-person team kept up without a third hire, and touch time per invoice fell from 7.5 to 2.1 minutes.
>
> Worth 15 minutes to compare before you fill the role?
>
> Dana
>
> [US footer as above, plus the three UK lines with the privacy notice link]

Held because: UK LIA not signed off, and the address is accept-all. Brightlane's voice uses US spelling; "Purchase Ledger Clerk" keeps the UK job title from the ad.

## 6. What good looks like (benchmarks, with sources)

Measure replies, not opens: Apple Mail Privacy Protection inflates open rates, so open tracking is off for this campaign.

- Instantly 2026 benchmark: 3.43% average reply rate, top quartile 5.5%+, top 10% about 10.7%+ (<https://instantly.ai/cold-email-benchmark-report-2026>)
- Hunter, State of Cold Email: 4.5% average reply rate in 2025 (<https://hunter.io/the-state-of-cold-email>)
- Smartlead benchmarks: median 0.74% across 850M+ emails (<https://www.smartlead.ai/benchmarks>)
- Belkins: 0.45% for strict net-new cold outreach in 2025 (<https://belkins.io/blog/cold-email-response-rates>)
- Woodpecker: 5.8% for campaigns under 50 recipients vs 2.1% for larger ones (<https://woodpecker.co/blog/cold-email-statistics/>)

These are vendor-published figures with different methods. For 14 well-researched contacts, a planning assumption of 3% to 8% replies is a hypothesis to test: with a segment this small, that is zero to one reply, so judge the angle on the next two batches too, not this one alone.

**Watch:** reply rate, positive reply rate, bounce rate (pause over 2%), spam complaint rate (keep under 0.1%; pause approaching 0.3%), unsubscribes.

## 7. Deliverability and compliance checklist

From [`deliverability-checklist.md`](../../plugins/keel-outreach/skills/cold-email-sequence/references/deliverability-checklist.md). Any **fail** in sections A to C blocks launch until fixed.

| # | Item | Result | Evidence or action |
|---|---|---|---|
| A1 | Not sending from the primary domain | pass | `brightlanehq.example.net`, redirects to `brightlane.example.com` |
| A2 | Mailboxes on a reputable provider, real names | pass | Google Workspace: `dana@` and `dana.w@brightlanehq.example.net` |
| A3 | Domain aged and warmed | pass | Registered 2026-10-19; warmup running since 2026-10-26 (about 10 weeks by launch) |
| A4 | No personal Gmail or Outlook | pass | |
| A5 | Custom tracking domain if tracking is on | pass | Open and link tracking off |
| A6 | Second domain `getbrightlane.example.net` | **fail** | No DMARC record. Removed from send plan until published |
| B1 | SPF, one record, includes Google | pass | DNS lookup 2026-12-08 |
| B2 | DKIM on, key published | pass | Google Admin console |
| B3 | DMARC on `brightlanehq.example.net` | pass | `p=none` with reporting address; aligned with DKIM |
| B4 | Reverse DNS and TLS | pass | Handled by Google Workspace |
| C1 | Visible opt-out in every email | pass | Reply "no" line plus link |
| C2 | `List-Unsubscribe` and `List-Unsubscribe-Post` one-click headers | **unknown** | Dana to confirm the campaign setting in Instantly. Must be **pass** before launch |
| C3 | One suppression list across tools | pass | HubSpot list synced to Instantly (`company-context` section 9) |
| C4 | "Stop" or "remove me" replies suppressed at once | pass | Handled by `reply-handling`; Dana checks replies daily |
| D1 | Ramp from 5 to 10 a day | pass | Warmup ramp complete; cold volume starts at 10 a day per mailbox |
| D2 | Background warmup continues | pass | |
| D3 | Daily cap per mailbox | pass | 20 a day each (below the 30 convention) |
| D4 | Business-hours windows, random gaps | pass | 08:30 to 16:30 recipient time, 4 to 9 minute gaps |
| E1 | Google Postmaster Tools on the sending domain | **unknown** | [TODO: verify domain in Postmaster Tools before launch] |
| E2 | Verified emails only | pass | 14 valid; accept-all excluded |
| F1 | Plain text, no attachments, no link in step 1 (US) | pass | |
| F2 | Tokens checked on real rows | pass | All 14 rendered and read |
| G1 | CAN-SPAM: accurate headers, honest subjects, commercial, postal address, working opt-out | pass | Address supplied by Dana in this conversation |
| G2 | UK: LIA documented | **fail** | Not signed off. UK contacts excluded from this launch |
| G3 | UK: sole traders excluded | pass | 1 excluded at list stage |
| G4 | EU / DACH | n/a | Not targeted |
| H1 | Sequencer acceptable-use policy | **unknown** | Dana to confirm the campaign type is allowed on the current plan |
| H2 | No LinkedIn automation alongside | pass | Any LinkedIn touches are drafted by `linkedin-outreach` and sent by Dana |

**Result:** US campaign can be loaded once C2 is confirmed. E1 and H1 should be resolved before launch. UK stays blocked.

## 8. Send plan

| Item | Plan |
|---|---|
| Mailboxes | 2 on `brightlanehq.example.net` |
| Daily cap | 10 a day per mailbox in week 1, 20 from week 2 if bounces stay under 2% |
| Start | Tuesday 2027-01-05 (avoids the holiday weeks, when finance teams are closing the year) |
| Last step | Around 2027-02-05 |
| Stop rules | Any reply stops the sequence for that contact; any bounce over 2% pauses the campaign |

## 9. Approval

> **Do you want me to load this into Instantly as a draft campaign?** If yes, I will create it **paused**, upload the 14 approved contacts with their rendered `trigger_line`, and set the schedule above. Starting the campaign is a separate decision: I will ask again before anything is sent.

Manual fallback if you'd rather not connect Instantly: a CSV with one row per contact and one column per rendered step, plus a plain-text copy of the sequence to paste in.
