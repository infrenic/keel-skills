> **Fictional example.** Brightlane, its customers, prospects, people, numbers and URLs are all invented to show what Keel Skills produce. Any resemblance to real companies or people is coincidental. All domains use the reserved `example.com` / `example.net` names.
>
> **Skill:** [`company-context`](../../plugins/keel-foundation/skills/company-context/SKILL.md) (keel-foundation) · **Prompt:** "Set up my company context from our website, this deck and our last few sales calls." · **Sources the agent was allowed to read (all fictional):** the Brightlane website, the seed deck draft, three call transcripts, a CRM export of closed-won accounts, five founder emails, and a 40-minute founder interview to fill the gaps.
>
> Everything below the line is the file exactly as the agent saved it. `[TODO: ...]` markers are deliberate: the skill never guesses a fact the sources did not give it.

---

# Company context: Brightlane

- Website: https://brightlane.example.com
- Owner: Dana Whitlock, Co-founder and CEO
- Last updated: 2026-11-20
- Status: approved (sections 1 to 6 and 8 to 9); section 7 draft

## 1. One-liner

Brightlane helps finance teams at 50 to 500 person companies pay vendor bills without adding AP headcount by routing approvals to where approvers already work, unlike spreadsheets and inbox chasing.

Variant B (the deck and the site disagree on the lead benefit; pick one) [deck p2] [site/home]:
Brightlane helps controllers at 50 to 500 person companies close the month faster by capturing, coding and approving every vendor bill in one flow, unlike ERP add-ons built for data entry.

Elevator version (2 to 3 sentences, for intros and about pages):
Brightlane is accounts-payable automation for companies with 50 to 500 people and a finance team of two to eight. It reads bills from the AP inbox, suggests GL coding from your own history, sends approvals to approvers by email, Slack or Teams, and syncs everything to your accounting system. Customers handle more invoices with the same team and stop chasing approvals at month end.

## 2. Ideal customer profile (ICP)

### Firmographics
| Field | Value | Filterable as |
|---|---|---|
| Industry / vertical | Wholesale distribution; logistics and freight; multi-site B2B services (facilities, field services, engineering); B2B software [CRM export 2026-11] | LinkedIn industries: Wholesale, Transportation/Logistics, Facilities Services, Engineering Services, Software Development |
| Company size | 50 to 500 employees; sweet spot 80 to 300 [CRM export 2026-11: 29 of 41 customers sit in 80 to 300] | Headcount range |
| Invoice volume | 300 to 3,000 vendor invoices a month [founder interview] | Not directly filterable; proxy: AP job ads that state volume, or 2+ AP staff |
| Revenue or funding stage | Bootstrapped or venture-backed; no stage requirement [founder interview] | Not used as a hard filter |
| Geography | United States (primary); United Kingdom (secondary, Xero customers only) [founder interview] | HQ country US or UK |
| Tech stack signals | Uses NetSuite, Sage Intacct, QuickBooks Online or Xero [site/integrations] | Technographic filter; job ads naming these tools |
| Business model | B2B, with 150+ active vendors [call 2026-10-28] | Not filterable; confirm on call |

### Buying roles
| Role | Typical titles | What they care about | What they fear |
|---|---|---|---|
| Economic buyer | CFO, VP Finance, Head of Finance | Close speed, audit readiness, not adding headcount | A failed rollout that lands on their desk mid-audit |
| Champion | Controller, Assistant Controller, Finance Manager (UK) | Getting AP off their own plate; clean books at month end | Being blamed for duplicate or late payments during the switch |
| Daily user | AP Specialist, AP Supervisor, Purchase Ledger Clerk (UK), Staff Accountant | Fewer keystrokes, no chasing approvers | Being replaced; learning a tool that breaks on odd invoices |
| Approvers (influencers, often blockers) | Site managers, department heads, operations directors | Not having to log in to another tool | Getting blamed for late vendor payments |

### Pains (in the buyer's words)
1. "Approvals sit with site managers for a week and I chase them on Slack." - cost today: late fees and vendor calls; controller time at month end [call 2026-10-28]
2. "We're about to hire a third AP person just to keep up with data entry." - cost today: one AP salary, [TODO: typical loaded cost for an AP Specialist in our segment, Dana to confirm source] [call 2026-11-04]
3. "Close takes 10 to 12 days because AP is always the last thing reconciled." - cost today: late management reporting; auditor questions [call 2026-11-12]
4. "Vendor statement reconciliation is a full day every month." [founder email 2026-09-30]

### Trigger events (why they look now)
- Job ad for an AP Specialist, AP Clerk or Purchase Ledger Clerk, especially one that states invoice volume [CRM export: 12 of 41 customers were hiring AP when they first talked to us]
- New Controller or CFO in the last 90 days
- Accounting system migration (for example QuickBooks Online to NetSuite or Sage Intacct)
- Funding round in the last 12 months, followed by a first external audit
- New site, entity or acquisition that adds vendors

### Disqualifiers (do not pursue)
- Under 50 employees or under about 200 invoices a month: the price does not pay back [founder interview]
- Accounting systems we do not integrate with today (for example on-premise ERPs) [site/integrations]
- Companies that need payments outside the US and UK [TODO: confirm international payment roadmap with Ravi]
- Public sector, regulated healthcare providers and anything needing HIPAA terms [founder interview]
- Prospects in Germany, Austria or Switzerland until local legal advice on outreach is in place [founder interview]

### Secondary segments (optional)
- UK distributors on Xero, 50 to 250 staff - same pains; titles differ (Finance Manager, Purchase Ledger Clerk); lawful basis for outreach differs (see section 9).

## 3. Offer and pricing

| Plan / package | Price | Billing | Who it is for | Key limits |
|---|---|---|---|---|
| Core | $1,200 / month | Annual | One entity, up to 500 invoices a month | 1 accounting-system sync; email approvals only |
| Growth | $2,400 / month | Annual | Up to 1,500 invoices a month, up to 3 entities | Adds PO matching, Slack and Teams approvals, vendor statement reconciliation |
| Scale | Custom | Annual | Over 1,500 invoices a month or over 3 entities | Adds SSO, custom approval rules, dedicated onboarding |

Source for all three rows: [site/pricing, checked 2026-11-18].

- Free trial / pilot terms: 30-day paid pilot at $1,000, credited against the first year if they sign [founder interview]. No free trial.
- Discounts allowed and who can approve: up to 10% for two-year prepay; Dana approves anything else [founder interview].
- Contract terms (minimums, cancellation, SLA): 12-month minimum; [TODO: uptime SLA figure, Ravi to confirm]; cancellation at term end with 30 days' notice [order form v3].
- Payments: US ACH included; paper checks $1.50 each; UK Faster Payments on Growth and above [site/pricing]. Payments are processed through a partner bank [TODO: confirm how we may name the partner bank in marketing].
- Main call to action: book a demo.
- Pricing visibility: public for Core and Growth; Scale on request.

## 4. Positioning versus alternatives

Category we compete in: AP automation for mid-sized companies ("bill pay", "invoice approval software" in buyers' words [call 2026-10-28]).

Competitor names are kept out of this file on purpose: write positioning against the type of alternative, and do not make claims about named competitors in any content.

| Alternative | Type | Pick them when | Pick us when | Evidence for our claim |
|---|---|---|---|---|
| Do nothing / spreadsheet and inbox | status quo | Under ~200 invoices a month and one approver | Approvals are spread across sites or departments and someone chases them weekly | Pain quotes, section 2 |
| Hire another AP person | substitute | The work is judgement-heavy (disputes, vendor negotiation) | The work is data entry and approval chasing | Pemberton case study, section 5 |
| AP module in the accounting system | substitute | Approvals are centralised and approvers already log in to the ERP | Approvers are site managers or department heads who will not log in to the ERP | Approve-from-email usage: [TODO: share of approvals made without logging in, Ravi to pull] |
| Spend-management suite with AP add-on | direct | They want cards, expenses and AP from one vendor and their AP is simple | AP volume and PO matching matter more than cards | [TODO: we have no head-to-head win data; do not claim superiority] |
| Enterprise AP platform | direct | 1,000+ employees, multiple currencies, a dedicated AP ops team | Team of 2 to 8 that needs to be live in weeks, not a quarter | Median go-live 19 days across 2026 onboardings [onboarding tracker 2026-11] |

Our three differentiators (each must be provable):
1. Approvals happen where approvers already are (email, Slack, Teams), no login needed - proof: product behaviour [site/product]; usage share [TODO]
2. GL coding suggestions learned from the customer's own last 12 months of bills - proof: suggestion acceptance rate 87% in October 2026 across 38 customers [product analytics 2026-11-02] (internal only)
3. Live in under a month with no implementation fee - proof: median go-live 19 days, 2026 onboardings [onboarding tracker 2026-11]

Top objections and honest answers:
| Objection | Answer | Proof |
|---|---|---|
| "Our ERP already does AP." | It does entry and payment well. The gap is approvers who never log in. If yours all do, you may not need us. | Positioning table above |
| "Are you SOC 2?" | SOC 2 Type I, completed July 2026. Type II audit window is open; report expected [TODO: date from auditor]. | Auditor letter 2026-07-22 |
| "You're a small company. What if you disappear?" | Data exports any time in CSV; bills and approvals also live in your accounting system. | [site/security] |
| "We need W-9 collection and 1099 vendor onboarding." | Not supported today. Say so plainly. [TODO: roadmap date, Ravi] | - |

## 5. Proof points

| Proof | Type | Metric | Source | Public? |
|---|---|---|---|---|
| Pemberton Industrial Supply (distributor, 180 staff) | case study | Average touch time per invoice fell from 7.5 to 2.1 minutes; 1,900 invoices a month handled by the same 2-person AP team, no third hire. Mar to Aug 2026 vs Q4 2025 baseline | brightlane.example.com/customers/pemberton; written approval 2026-09-15 | yes |
| All active customers | metric | Median 1.6 days from invoice received to fully approved, October 2026, 38 customers | product analytics export 2026-11-02 | yes |
| All active customers | metric | Approval waiting time is 64% of total invoice cycle time, October 2026, 38 customers | product analytics export 2026-11-02 | internal only [TODO: Ravi to review the method before public use] |
| Halden and Rowe Consulting (90 staff) | metric | Month-end close from 11 to 6 business days, Q2 2026 vs Q4 2025 | call 2026-08-19 | internal only [TODO: confirm written permission to name] |
| Customer count and revenue | metric | 41 paying customers; $702k ARR at 2026-11-30 | billing export | internal only (investors) |
| SOC 2 Type I | certification | Completed 2026-07 | auditor letter 2026-07-22 | yes |
| Review-site ratings | rating | [TODO: no reviews collected yet] | - | - |

Rules: quote numbers exactly as the source states them; include the timeframe and baseline; never round up.

## 6. Brand voice

### Traits
| Trait | Do | Don't |
|---|---|---|
| Talks like a controller | Use the words finance teams use: bill, approval, close, GL, three-way match | Marketing words: "streamline", "supercharge", "game-changer" |
| Specific | One real number with its timeframe | Ranges with no source; "up to 80% faster" |
| Calm | State the trade-off, including when we are not the right fit | Urgency, hype, exclamation marks |
| Respects the team | Talk about giving AP staff better work | Imply AP staff are the problem or will be "replaced" |

### Words we use
Brightlane (one word, capital B only); AP team; bill and invoice (interchangeable); approver; close; GL coding; three-way match; vendor statement

### Words we avoid
- "touchless" or "100% automated" -> "fewer touches" (every customer still reviews exceptions)
- "AI-powered" as a lead claim -> say what it does: "suggests GL codes from your last 12 months of bills"
- "seamless", "effortless" -> describe the actual steps
- "replace your AP team" -> "handle more invoices with the same team"
- "fraud-proof" -> do not use (see section 9)

### Mechanics
- Spelling: US
- Person: we / you
- Case for headings: sentence case
- Numbers, dates, currency format: numerals for 10 and over; "December 9, 2026" in copy, ISO dates in internal docs; $1,200 (no cents)
- Emoji and exclamation marks: never in email or site copy; sparingly on LinkedIn, at most one per post

### Sample paragraphs (approved)
Website:
> Most AP teams at growing companies are not slow at data entry. They are waiting. A bill arrives, gets keyed in, and then sits with a site manager who is on a job and will not log in to the accounting system this week. Brightlane sends that approval to the approver's email, Slack or Teams, with the bill, the PO and the suggested GL code on one screen. They tap approve. Your books update. Across our customers in October 2026, the median bill went from received to approved in 1.6 days.

Email:
> Hi Marisol, the AP role on your careers page mentions 2,000 invoices a month and manual matching. Before you hire for it, it may be worth seeing where those invoices actually wait. For most teams our size it is approvals, not entry. Happy to show you how Pemberton Industrial Supply handled 1,900 a month with two people. Worth 15 minutes?

Approved by Dana Whitlock, 2026-11-20.

## 7. Visual identity (optional, used by design and deck skills)

- Logo files: [TODO: link to the brand folder in the shared drive]
- Primary colors: Lane Blue `#1F4E79` (primary, headings); Ledger Green `#2E8B57` (accent, one per screen); Ink `#1B1F24` (text); Paper `#F7F6F2` (background) [site CSS]
- Typefaces: [TODO: confirm licensed heading font; site currently uses a system sans-serif stack]
- Existing design system or tokens: [TODO: none yet]

## 8. Channels

| Channel | Role (acquire / nurture / convert / retain) | Owner | Cadence | Notes |
|---|---|---|---|---|
| Dana's LinkedIn posts | acquire | Dana | 3 a week | Best performer for demo bookings [founder interview] |
| Cold email | acquire | Dana, then Nora Quill (AE) | Batches of under 50 per segment | Sending domain `brightlanehq.example.net`, never the main domain; 2 mailboxes; 20 a day each during ramp |
| Newsletter "The Close" | nurture | Dana | Thursdays, every two weeks | 1,140 subscribers [email tool export 2026-11-15] |
| Blog | acquire | Dana, Ravi | 2 a month | |
| Partner referrals (outsourced accounting firms) | acquire | Dana | ad hoc | [TODO: partner terms not written down] |

Tools in use: CRM HubSpot (free tier); email Google Workspace; sequencer Instantly; analytics GA4; scheduling Typefully.

## 9. Compliance and sensitivities

- Regions we market to and relevant rules: US (CAN-SPAM); UK (UK GDPR and PECR). No outreach to the EU or DACH until local advice is in place.
- Lawful basis for outreach and opt-out handling: US `can-spam-opt-out`; UK `legitimate-interests` with a written LIA [TODO: LIA document link; Dana says it is drafted, not signed off]. One suppression list in HubSpot, synced to Instantly. Opt-outs honoured same business day.
- UK sole traders and partnerships: treat as individuals; do not email without consent.
- Regulated claims to avoid or qualify: do not describe Brightlane as a bank or say we "hold" funds; do not claim fraud prevention or "fraud-proof" (we flag duplicate bills and bank-detail changes; that is all); security certifications only as listed in section 5.
- Customer names: Pemberton Industrial Supply may be named publicly. No other customer may be named in public content [CRM export notes].
- Topics we never comment on: competitors' security incidents; customers' finances.
- Legal review required for: any statement about payments, money movement or the partner bank; the UK LIA.

## 10. Open questions

1. [TODO: Which one-liner leads, A (no extra headcount) or B (faster close)? Dana to decide; it changes the site hero and deck slide 1.]
2. [TODO: SOC 2 Type II report date, from the auditor via Ravi.]
3. [TODO: Sign off the UK legitimate interests assessment before any UK outreach.]
4. [TODO: Ravi to review the 64% approval-wait method so it can be used publicly.]
5. [TODO: Share of approvals made without logging in, from product analytics.]
6. [TODO: Written permission to name Halden and Rowe Consulting.]
7. [TODO: How the partner bank may be named in marketing; needs legal review.]
8. [TODO: Uptime SLA figure for the order form.]

## Changelog

- 2026-11-20 - Sections 1 to 6 and 8 to 9 approved; sample paragraphs approved - Dana Whitlock
- 2026-11-18 - First draft from site, deck, 3 call transcripts, CRM export and founder interview - drafted by agent

---

### What the agent said when it handed the file over (chat, not part of the file)

> Saved `company-context.md` in the project root (keep it out of git if this repo is ever public: it contains internal revenue and unnamed-customer metrics).
>
> **Completed:** one-liner (two variants for you to choose), ICP with filterable fields and disqualifiers, offer and pricing, positioning by type of alternative, proof points with public/internal flags, voice (approved samples), channels, compliance. Section 7 is a partial draft.
>
> **TODOs, highest impact first:** (1) choose the one-liner; (2) sign off the UK LIA, which blocks UK outreach; (3) SOC 2 Type II date, which comes up in every security conversation; (4) method review for the 64% approval-wait figure, which is your strongest content number but is internal until reviewed; (5) to (8) as listed in section 10.
>
> **Suggested next skill:** `icp-lead-list` (the ICP above is already written as filters), then `cold-email-sequence`.
