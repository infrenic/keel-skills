> **Fictional example.** Brightlane, its customers, prospects, people, numbers and URLs are all invented to show what Keel Skills produce. Any resemblance to real companies or people is coincidental. All domains use the reserved `example.com` / `example.net` names.
>
> **Skill:** [`pitch-deck`](../../plugins/keel-presentations/skills/pitch-deck/SKILL.md) (keel-presentations) · **Prompt:** "Build our seed deck. We're raising $3.5M. Metrics are in the billing export; I'll present it live on Zoom and in person." · **Reads:** [`company-context.md`](company-context.md), a billing export and the 2027 to 2028 plan Dana supplied (fictional)
>
> This example stops at the text the skill writes before any design work: the approved storyline and, per slide, headline, body, visual, source line and speaker notes. The skill's next step would build it as a PPTX, HTML slides or in Canva, Gamma or Adobe Express.

---

# Seed deck: Brightlane, storyline and slide copy

Prepared 2026-12-09 for Dana Whitlock · Investor seed deck, presented live, 13 slides plus appendix · Brand: Lane Blue `#1F4E79` with Ledger Green `#2E8B57` as the single accent (`company-context` section 7)

## 0. What the agent asked first

`company-context.md` answered ICP, offer, positioning, proof and voice. The agent asked only for what was missing:

| Question | Dana's answer |
|---|---|
| Deck type and audience | Seed. Generalist seed funds and fintech angels; they know SaaS, not AP |
| What do they doubt? | "That mid-market AP isn't already solved by the big players" |
| The ask | $3.5M seed, SAFE or priced round [TODO: instrument not decided] |
| Setting | Presented live; also sent afterwards. Body text kept to presented limits; detail goes to the appendix |
| Facts | Billing export (ARR by month), customer count, 2027 to 2028 plan, founder bios |
| Output | Text first; PPTX later |

## 1. The storyline (approved)

The agent sent this list alone, before writing any slide. Dana approved it on 2026-12-09 with one change: **Traction moved up to slide 5**, straight after the solution, because real revenue is the strongest card (the skill's rule for a seed company with revenue).

1. Brightlane: accounts payable that keeps up without new hires
2. Growing finance teams hire for AP when the real bottleneck is approvals
3. Approvers moved to Slack and Teams; AP software stayed in the ERP
4. Brightlane brings every bill to the approver, already coded
5. ARR grew from $187k to $702k in eleven months
6. Approvers sign off from email; median approval takes 1.6 days
7. 41 finance teams use Brightlane, most with 80 to 300 staff
8. [TODO: N] target companies × $17.1k average contract = [TODO: $ size]
9. Annual subscriptions from $14,400 a year, priced by invoice volume
10. Unlike ERP add-ons, Brightlane works for approvers who never log in
11. Founded by a controller who lived this problem for six years
12. Raising $3.5M to reach $2.5M ARR by mid-2028 (plan)
13. Brightlane: the same AP team, twice the invoices [TODO: source for "twice"; Dana's suggested line, see slide 13]

Read in order, the headlines tell the whole story: the problem, why now, what we built, proof it sells, how big it can get, why us, and the ask.

## 2. Slide copy

Limits applied (presented deck): headline 12 words; body 30 words or 3 bullets of up to 8 words; 1 hero number and up to 3 supporting; speaker notes 60 to 120 words.

### Slide 1: Title

- **Headline:** Brightlane: accounts payable that keeps up without new hires
- **Body:** AP automation for finance teams at 50 to 500 person companies. Dana Whitlock, Co-founder and CEO · Seed round · January 2027
- **Visual:** Wordmark on Paper `#F7F6F2`; nothing else
- **Source line:** none
- **Speaker notes:** Thanks for the time. I'm Dana, I was a controller for six years before starting Brightlane with Ravi. In one line: we help finance teams at 50 to 500 person companies handle more vendor bills without hiring more AP people. Over the next twenty minutes I'll show you why the bottleneck isn't where most people think, what we built, and that it's selling. The line to land: same team, more bills. Likely question: "Isn't AP automation crowded?" Answer it on slide 10, not now.

### Slide 2: Problem

- **Headline:** Growing finance teams hire for AP when the real bottleneck is approvals
- **Body:** Hero number: **64%** of invoice cycle time is spent waiting for approval.
- **Visual:** One horizontal stacked bar for a typical bill: entry (muted), approval wait (Ledger Green), payment (muted)
- **Source line:** Brightlane product data, October 2026, 38 customers. [TODO: Ravi to complete the method review before this deck is sent; the figure is internal only in `company-context`]
- **Speaker notes:** When AP falls behind, the default fix is another hire. I did exactly that as a controller: hired a third AP clerk, and the backlog didn't move for two months. The bills weren't stuck in data entry; they were waiting for branch managers to approve them. Our product data shows the same pattern: across 38 customers in October, 64% of a bill's cycle time was waiting for approval. The line to land: a new hire speeds up entry, not approvals. Likely question: "How do you measure cycle time?" Answer: received to paid, timestamps from our system; method in the appendix.

### Slide 3: Why now

- **Headline:** Approvers moved to Slack and Teams; AP software stayed in the ERP
- **Body:**
  - Approvers now work in chat, not ERPs
  - Mid-market companies moving to cloud ERPs
  - 12 of 41 customers were hiring AP
- **Visual:** Three dated markers on a simple timeline
- **Source line:** [TODO: source and date for chat-tool adoption among mid-market companies] · [TODO: source and date for the cloud ERP shift] · Brightlane CRM, first-call notes, 2026
- **Speaker notes:** Two things changed. The people who approve bills, site managers and department heads, now live in Slack and Teams, not in the accounting system. And mid-market companies are moving to cloud ERPs with open APIs, which makes it possible to sit between the ERP and the approver. Our own signal: 12 of our 41 customers were hiring for AP when they first talked to us. They were about to buy the substitute. The line to land: the approver moved, the software didn't. Likely question: "Why hasn't the ERP fixed this?" Their users are accountants, not approvers.

### Slide 4: Solution

- **Headline:** Brightlane brings every bill to the approver, already coded
- **Body:**
  - Reads bills from the AP inbox
  - Suggests GL codes from your history
  - Approvers sign off in email, Slack, Teams
- **Visual:** Product screenshot of the approval card [TODO: real screenshot from Ravi; do not mock one up]
- **Source line:** none
- **Speaker notes:** Brightlane does three things. It reads bills as they arrive in the AP inbox. It suggests the GL code from the customer's own last twelve months of bills. And it sends the approval to the approver where they already are: email, Slack or Teams, with the bill, PO and code on one card. One tap, and the accounting system updates. The line to land: the approver never has to log in. Likely question: "How accurate is the coding?" Answer honestly: 87% of suggestions accepted in October; the team still reviews exceptions.

### Slide 5: Traction

- **Headline:** ARR grew from $187k to $702k in eleven months
- **Body:** Hero number: **$702k ARR**. Supporting: 41 paying customers · median go-live 19 days
- **Visual:** Monthly ARR columns, December 2025 to November 2026, axis from zero; November column in Ledger Green, the rest muted
- **Source line:** ARR = contracted annual subscription value at month end, excluding payments fees. Billing export, 2026-11-30. Go-live: onboarding tracker, 2026 onboardings
- **Speaker notes:** This is why traction comes before the demo. ARR went from $187k at the end of December 2025 to $702k at the end of November 2026, across 41 paying customers. That's contracted subscription value only; payments fees are excluded. Median go-live is 19 days, with no implementation fee, which is why founder-led sales has been enough so far. The line to land: real revenue, from a small team, in under a year. Likely question: "Net revenue retention?" Say it plainly: we haven't calculated it on a full cohort yet; it's in the appendix as a TODO.

### Slide 6: Demo

- **Headline:** Approvers sign off from email; median approval takes 1.6 days
- **Body:** 45-second clip: a bill arrives, is coded, and a site manager approves it from her phone.
- **Visual:** Three real screenshots or the clip [TODO: record with real product and a demo account; no generated UI]
- **Source line:** Median received-to-approved time, October 2026, 38 customers. Brightlane product data
- **Speaker notes:** Here's the moment that matters. A bill lands in the AP inbox. Brightlane reads it, matches the PO and suggests the code. The site manager gets an email, sees everything on one card, and taps approve from her phone. That's it. Across our customers, the median bill now goes from received to approved in 1.6 days. The line to land: the approver did one thing, in the tool she already had open. Likely question: "What about bills that need two approvers?" Routing rules handle it; show the settings screen if asked.

### Slide 7: Customers

- **Headline:** 41 finance teams use Brightlane, most with 80 to 300 staff
- **Body:**
  - Pemberton: 1,900 invoices a month, two people
  - Touch time: 7.5 to 2.1 minutes
  - 90-person consultancy: close 11 to 6 days
- **Visual:** Pemberton named (approved for public use) [TODO: confirm the logo may be shown too]; second customer anonymised, no logo
- **Source line:** Pemberton case study, Mar to Aug 2026 vs Q4 2025, approved 2026-09-15. Consultancy: Q2 2026 vs Q4 2025, anonymised [TODO: confirm Dana is comfortable using this in a deck sent outside the company]. Size mix: 29 of 41 customers, CRM export 2026-11
- **Speaker notes:** Twenty-nine of our forty-one customers have 80 to 300 staff; that's the sweet spot. Pemberton Industrial Supply is the clearest example: 1,900 invoices a month handled by a two-person AP team, touch time per invoice down from 7.5 to 2.1 minutes, and no third hire. A 90-person engineering consultancy took its month-end close from 11 to 6 business days. The line to land: same team, more bills. Likely question: "Can I speak to a customer?" Yes, Pemberton has agreed to take reference calls [TODO: confirm with Pemberton before offering].

### Slide 8: Market

- **Headline:** [TODO: N] target companies × $17.1k average contract = [TODO: $ size]
- **Body:** US and UK companies, 50 to 500 staff, in wholesale distribution, logistics, multi-site B2B services and B2B software.
- **Visual:** The multiplication, shown as three boxes; no top-down analyst figure
- **Source line:** Company count: [TODO: source and date]. Average contract: $702k ARR ÷ 41 customers, November 2026
- **Speaker notes:** We size the market bottom-up. The accounts are companies with 50 to 500 staff in our four core industries in the US and UK. The price is our current average contract, $17.1k a year, which is simply ARR divided by customers. Multiply the two and you get the serviceable market today, before any expansion into larger companies or payments revenue. The line to land: this is the market we can sell to now, with the product we have. Likely question: "What's the top-down number?" Don't quote one until it has a source.

### Slide 9: Business model

- **Headline:** Annual subscriptions from $14,400 a year, priced by invoice volume
- **Body:**
  - Core $1,200 a month, up to 500 invoices
  - Growth $2,400 a month, up to 1,500
  - Scale: custom pricing
- **Visual:** Three-column pricing table; payments fees (checks $1.50 each) as a footnote
- **Source line:** brightlane.example.com/pricing, checked 2026-11-18. Gross margin: [TODO: finance to supply]. CAC payback: [TODO]
- **Speaker notes:** We charge an annual subscription priced by invoice volume, so revenue grows as the customer grows. Core is $1,200 a month for up to 500 invoices; Growth is $2,400 for up to 1,500 and three entities; Scale is custom. US ACH payments are included; paper checks are $1.50 each. Payments revenue is small today and we don't count it in ARR. The line to land: pricing tracks the pain, which is invoice volume. Likely question: "Gross margin?" Don't guess on stage; it's a TODO until finance confirms it.

### Slide 10: Competition

- **Headline:** Unlike ERP add-ons, Brightlane works for approvers who never log in
- **Body:** Comparison on what buyers told us matters: approver effort, time to go live, fit for 2 to 8 person finance teams.
- **Visual:** Table: rows are "do nothing / spreadsheet", "hire another AP person", "ERP's own AP module", "spend-management suite with AP add-on", "enterprise AP platform", Brightlane; columns are the three criteria. Categories only, no vendor names or logos
- **Source line:** Buyer criteria from Brightlane call transcripts, 2026. [TODO: no head-to-head win/loss data yet; do not claim superiority over any named vendor]
- **Speaker notes:** The real competition is a spreadsheet and another hire. After that, it's the ERP's own AP module, spend-management suites that bolt on AP, and enterprise AP platforms. Each is the right choice for someone: the ERP if your approvers already log in; enterprise platforms if you have a dedicated AP operations team. We win where approvers are site managers and department heads, and the finance team is two to eight people. The line to land: we're built for the approver, not just the accountant. Likely question: "Who do you lose to?" Answer honestly: mostly to doing nothing.

### Slide 11: Team

- **Headline:** Founded by a controller who lived this problem for six years
- **Body:**
  - Dana Whitlock, CEO: controller at a distributor
  - Ravi Castellan, CTO: built payments and ledger systems
  - Team of 9
- **Visual:** Two founder photos [TODO: photos], one line each; small row for the wider team
- **Source line:** none
- **Speaker notes:** I spent six years as a controller at a 300-person distributor; the hire that didn't fix our backlog is why Brightlane exists. Ravi spent eight years building payments and ledger systems at a fintech, which is why our sync and payments are solid from day one. We're nine people today. The line to land: we've been the customer. Likely question: "Who's your first sales hire?" Founder-led so far; the round funds two account executives, on the next slide.

### Slide 12: Ask

- **Headline:** Raising $3.5M to reach $2.5M ARR by mid-2028 (plan)
- **Body:**
  - Engineering 45%: two more accounting systems
  - Go-to-market 35%: two AEs, one SDR
  - Security and success 20%: SOC 2 Type II
- **Visual:** One stacked bar for use of funds; three milestones on a line: $1.2M ARR (end 2027), SOC 2 Type II, $2.5M ARR (mid-2028)
- **Source line:** Plan made 2026-12-01; all figures are Forecast. 24 months' runway at planned burn. Instrument: [TODO]
- **Speaker notes:** We're raising $3.5M, which gives us 24 months of runway on the plan we made this month. It buys three milestones: $1.2M ARR by the end of 2027, a SOC 2 Type II report, and $2.5M ARR by mid-2028. Forty-five percent goes to engineering, mainly two more accounting-system integrations; thirty-five percent to go-to-market, two account executives and an SDR; twenty percent to security and customer success. The line to land: these are plan numbers, and here's what each dollar buys. Likely question: "What if sales hiring is slow?" [TODO: Dana to supply the downside-case runway; do not estimate on stage.]

### Slide 13: Close

- **Headline:** Brightlane: the same AP team, twice the invoices [TODO: source for "twice"]
- **Body:** dana@brightlane.example.com · brightlane.example.com
- **Visual:** Wordmark and contact only. No "Questions?" slide
- **Source line:** none
- **Speaker notes:** Close on the one line: the same AP team, handling far more invoices. Then stop and take questions. [TODO: "twice the invoices" was Dana's suggested line, but it is not in the proof points. Pemberton supports "1,900 invoices a month with two people", not "twice". Either confirm a source for "twice" or change the headline to "Brightlane: the same AP team, more invoices, no new hires".] The line to land is the positioning itself; don't add a summary of the deck. Likely question: anything left over from the earlier slides; the appendix has the detail.

## 3. Appendix (detail cut from the main flow)

| # | Slide | Content | Status |
|---|---|---|---|
| A1 | Financial plan | 2027 to 2028 revenue, burn and headcount, labelled **Forecast, made 2026-12-01** | From Dana's plan |
| A2 | Cohorts and retention | Net revenue retention and logo retention by quarterly cohort | [TODO: not yet calculated] |
| A3 | Cycle-time method | How the 64% and 1.6-day figures are measured | [TODO: Ravi's method review] |
| A4 | Security | SOC 2 Type I (July 2026); Type II window open | [TODO: Type II report date] |
| A5 | Pipeline | Open deals by stage, December 2026 | From HubSpot, with Dana's approval |
| A6 | FAQ | "Why not the ERP?", "Who do you lose to?", "Payments risk?" | Payments answer needs legal review (`company-context` section 9) |

## 4. Review checklist

| Check | Result |
|---|---|
| Headlines alone tell the story in order | pass |
| One idea per slide, within word limits | pass (counts checked: every headline 12 words or fewer, every body within 30 words or 3 bullets of 8, notes 60 to 120 words) |
| Every number traces to a supplied fact or is `[TODO]` | pass, with 3 numbers awaiting a source (market count, chat-tool adoption, cloud ERP shift) and 1 awaiting method review (64%) |
| The ask is specific: amount, milestones, date | pass; instrument still `[TODO]` |
| No claims about competitors the user can't back up | pass: categories only, no vendor names |
| Speaker notes on every presented slide | pass |
| Readable at thumbnail size | not yet: checked when the deck is built (title, traction and ask slides first) |
| Appendix holds the detail | pass |
| Projections labelled as plan | pass: slide 12 and A1 say Forecast with the date |

## 5. Open TODOs, highest impact first

1. Market slide: a sourced count of target companies. Without it, slide 8 cannot ship.
2. 64% figure: Ravi's method review before the deck leaves the building.
3. Closing headline: confirm "twice the invoices" or use the fallback line.
4. Real product screenshots and the demo clip (slides 4 and 6). No generated UI.
5. Gross margin, CAC payback and retention (slide 9, A2).
6. Sources for the two "why now" shifts (slide 3).
7. Instrument (SAFE or priced) and the downside runway case (slide 12).
8. Permission checks: anonymised consultancy result in an external deck; Pemberton as a reference call.

## 6. Read-ahead email (draft, not sent)

> Subject: Brightlane seed deck
>
> Hi {{first_name}}, attached is the deck for Thursday: Brightlane is AP automation for finance teams at 50 to 500 person companies, at $702k ARR across 41 customers in November 2026. We're raising a $3.5M seed to reach $2.5M ARR by mid-2028 on our current plan. I'd value 30 minutes to walk you through it, and I'm happy to share the appendix (cohorts, security, pipeline) beforehand if useful.

---

*The agent's next question:* "The storyline is approved and the copy is drafted. Shall I build it as a 16:9 PPTX with these notes in the notes field? I'll leave labelled placeholders for the screenshots and keep every `[TODO]` visible on the slides until you resolve it." Nothing is uploaded to a third-party editor or sent without Dana's go-ahead.
