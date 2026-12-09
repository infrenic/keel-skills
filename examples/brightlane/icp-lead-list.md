> **Fictional example.** Brightlane, its customers, prospects, people, numbers and URLs are all invented to show what Keel Skills produce. Any resemblance to real companies or people is coincidental. All domains use the reserved `example.com` / `example.net` names.
>
> **Skill:** [`icp-lead-list`](../../plugins/keel-leads/skills/icp-lead-list/SKILL.md) (keel-leads) · **Prompt:** "Using our company context, build a first batch of about 50 contacts at US and UK companies that are hiring for AP or just changed finance leaders. Budget: 300 enrichment credits." · **Reads:** [`company-context.md`](company-context.md)
>
> In a real run the data comes from your connectors (a B2B data provider, a web-research tool, your CRM, an email verifier). Here every account, contact, trigger and source URL is invented. LinkedIn URLs are left blank on purpose so no row points at a real profile.

---

# Lead list: Brightlane, batch 1 (AP hiring and new finance leaders)

Collected 2026-12-07 · Prepared for Dana Whitlock · Status: **ready for review. Nothing has been written to the CRM or added to a sequence.**

## 0. What the agent confirmed before searching

The agent read `company-context.md` and only asked about what it did not cover:

| Question | Answer |
|---|---|
| Target size | 50 contacts across 20 to 30 accounts (skill default) |
| Geographies | US and UK. UK changes the lawful basis; DACH is excluded by `company-context` section 9 |
| Personas | Champion: Controller / Finance Manager. Economic buyer: CFO / VP Finance. Also AP Manager where there is no controller |
| Data access | Data provider (firmographic and job-change fields), web research tool, HubSpot (read only), email verifier |
| Credit budget | 300 enrichment credits, approved in the conversation |
| Dedupe source | HubSpot: customers, open deals, owners, do-not-contact list |

## 1. Filters (approved by Dana, 2026-12-07)

| Filter | Value | Hard or soft |
|---|---|---|
| Industry / sub-vertical | Wholesale distribution; logistics and freight; multi-site B2B services (facilities, field, engineering); B2B software | Hard |
| Employee range | 50 to 500 | Hard |
| Geography (HQ and contact) | US; UK only if on Xero | Hard |
| Accounting system | Not on a system Brightlane cannot integrate with (on-premise ERPs) | Hard (added by Dana at approval) |
| Size sweet spot | 80 to 300 employees | Soft |
| Tech stack | Uses NetSuite, Sage Intacct, QuickBooks Online or Xero | Soft |
| Excluded | Current customers, open deals, do-not-contact list, DACH, public sector, regulated healthcare | Hard |

## 2. Buying triggers

| Trigger | Why it matters for Brightlane | Where checked |
|---|---|---|
| Job ad for AP Specialist / AP Clerk / Purchase Ledger Clerk | They are about to buy the substitute (a hire). 12 of 41 customers were hiring AP when they first talked to us (`company-context` section 2) | Careers pages, job boards, data-provider job fields |
| New Controller, CFO or VP Finance in the last 90 days | New finance leaders review AP process and vendors early | Data-provider job-change fields, company press pages |
| Accounting system migration | A migration reopens AP tooling decisions | Job ads naming the target system, press releases |
| Funding in the last 12 months | Usually followed by a first audit and more vendors | Press releases, funding-data connector |

Only triggers with a dated public source were counted.

## 3. Scoring rubric applied

From [`lead-scoring-rubric.md`](../../plugins/keel-leads/skills/icp-lead-list/references/lead-scoring-rubric.md), adapted to Brightlane's ICP and written down so every batch is scored the same way.

**Fit (0 to 5), +1 for each:**

1. Industry in the core list (not just adjacent)
2. 80 to 300 employees (sweet spot, not just inside 50 to 500)
3. HQ and contact in the US, or the UK on Xero
4. Accounting system is NetSuite, Sage Intacct, QuickBooks Online or Xero (confirmed, not assumed)
5. A named Controller / Finance Manager / CFO / VP Finance / AP Manager with a **valid** (not catch-all) email

**Intent (0 to 5):** strongest single signal (AP job ad that states the pain = 4; new finance leader in 90 days or system migration = 3; funding in 12 months or finance team growth = 2; inbound content download = 5), plus 1 for each additional independent signal, capped at 5. Signals older than 6 months contribute half, rounded down.

**Total = fit × intent.** Tier A 16 to 25, B 9 to 15, C 4 to 8, Drop 0 to 3.

Worked example of the decay rule (Brindle Analytics): job ad 2026-11-30 gives 4. Its Series C on 2026-06-02 is just over 6 months old on 2026-12-07, so its +1 halves to 0.5 and rounds down to 0. Intent stays 4.

## 4. Funnel: what was removed and why

| Step | Accounts | Contacts | Notes |
|---|---|---|---|
| Sourced (data provider with hard filters, plus web research for triggers) | 72 | - | 2.4 times the 30-account ceiling, per the skill |
| Failed a hard filter on inspection | -9 | - | 5 outside 50 to 500 staff; 2 on unsupported on-premise ERPs; 1 HQ in Germany; 1 public-sector body |
| CRM dedupe | -11 | - | 6 current customers; 3 open deals (including Harrowgate Facility Services, demo booked 2026-12-04); 2 on do-not-contact |
| Owned by another rep | 0 | - | 1 account (Tidewater Lab Supply) **kept and flagged** for Nora Quill, not deleted |
| No dated trigger found (intent 0, Drop) | -22 | - | Parked on a watch list; not enriched, so no credits spent |
| Enriched | 30 | 64 | 1 to 3 contacts per account, champion first |
| Email verification | - | -9 | 49 valid, 6 accept-all, 9 invalid or unknown (dropped) |
| Lawful basis | -1 | -1 | 1 UK contact is a fractional finance director billing through his own sole-trader business: an individual subscriber under PECR, no consent on record, excluded. His account had no other contact |
| **Kept** | **29** | **54** | Target was 50 |

**Credits used:** 238 of 300. **Email status:** 48 valid, 6 accept-all. **Tiers (accounts):** A 9, B 14, C 6. **Lawful basis:** 47 `can-spam-opt-out`, 7 `legitimate-interests` (UK, **on hold**, see open questions).

## 5. Sample: 10 rows from the export

These ten rows were picked to show every tier and edge case. The full file (`brightlane-leads-batch1-2026-12-07.csv`) has 54 rows sorted by `total_score`.

| # | Company | Staff | HQ | Contact (title) | Trigger (date) | Fit | Intent | Total | Tier | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Fernhill Supply Co. | 210 | US | Marisol Teague (Controller) | AP Specialist ad, "2,000+ invoices a month, manual three-way match" (2026-11-24) + new CFO (2026-10-14) | 5 | 5 | 25 | A | |
| 2 | Northvale Logistics | 160 | US | Hollis Grant (Controller) | Started as Controller (2026-10-01) + Series B (2026-09-10) | 5 | 4 | 20 | A | |
| 3 | Wrenfield Builders Supply | 90 | US | Tessa Morrow (AP Manager) | Downloaded our AP month-end checklist (2026-11-28) | 4 | 5 | 20 | A | Known contact, new account; accounting system not confirmed |
| 4 | Brindle Analytics | 340 | US | Felix Navarro (Controller) | Senior AP Accountant ad (2026-11-30); Series C (2026-06-02) decayed to 0 | 4 | 4 | 16 | A | Above sweet spot |
| 5 | Copperleaf Engineering Services | 95 | US | Ruth Abernathy (VP Finance) | VP Finance blog post "Why our close takes 12 days" (2026-11-05) | 4 | 4 | 16 | A | Accounting system not confirmed |
| 6 | Lindqvist Marine Parts Ltd | 120 | UK | Callum Rees (Finance Manager) | Purchase Ledger Clerk ad (2026-11-18) | 4 | 4 | 16 | A | Accept-all email; UK hold until LIA signed |
| 7 | Tidewater Lab Supply | 180 | US | Simone Hartigan (Controller) | NetSuite Administrator ad citing "migration from QuickBooks in Q1 2027" (2026-11-12) | 5 | 3 | 15 | B | **Owned by Nora Quill** |
| 8 | Marrowbone Software | 130 | US | Ezra Linwood (Controller) | Series A (2026-08-19) + Staff Accountant ad (2026-11-02) | 5 | 3 | 15 | B | |
| 9 | Kestrel Freight Brokers | 55 | US | June Petrakis (CFO) | Started as CFO (2026-11-10) | 4 | 3 | 12 | B | Below sweet spot |
| 10 | Bellwether Field Services | 70 | US | Marco Duarte (Head of Finance) | Second Staff Accountant ad (2026-10-20) | 4 | 2 | 8 | C | Hold for nurture |

### The same ten rows as exported (CSV, all 25 columns in the skill's order)

```csv
company_name,company_domain,industry,employee_count,hq_country,contact_first_name,contact_last_name,contact_title,contact_email,email_status,contact_linkedin_url,contact_country,trigger,trigger_date,trigger_source_url,fit_score,intent_score,total_score,tier,score_reason,source_url_or_tool,date_collected,lawful_basis,crm_status,notes
Fernhill Supply Co.,fernhillsupply.example.com,Wholesale distribution,210,US,Marisol,Teague,Controller,m.teague@fernhillsupply.example.com,valid,,US,"AP Specialist job ad stating 2,000+ invoices/month and manual three-way match; new CFO",2026-11-24,https://fernhillsupply.example.com/careers/ap-specialist,5,5,25,A,"Fit 5: distribution, 210 staff, US, NetSuite (job ad), controller verified. Intent 5: AP ad naming volume and manual matching (careers, 2026-11-24) + new CFO (press release, 2026-10-14). Total 25, tier A.",data provider search 2026-12-07; https://fernhillsupply.example.com/news/new-cfo,2026-12-07,can-spam-opt-out,new,primary contact
Northvale Logistics,northvalelogistics.example.com,Logistics and freight,160,US,Hollis,Grant,Controller,hgrant@northvalelogistics.example.com,valid,,US,Started as Controller; Series B,2026-10-01,https://northvalelogistics.example.com/news/finance-team,5,4,20,A,"Fit 5: logistics, 160 staff, US, Sage Intacct (job ad), controller verified. Intent 4: new controller (company news, 2026-10-01) 3 + Series B (press release, 2026-09-10) +1. Total 20, tier A.",data provider job-change field; https://northvalelogistics.example.com/news/series-b,2026-12-07,can-spam-opt-out,new,primary contact
Wrenfield Builders Supply,wrenfieldsupply.example.com,Wholesale distribution,90,US,Tessa,Morrow,AP Manager,tmorrow@wrenfieldsupply.example.com,valid,,US,Downloaded Brightlane AP month-end checklist,2026-11-28,HubSpot form submission 2026-11-28,4,5,20,A,"Fit 4: building-materials distribution, 90 staff, US, AP manager verified; accounting system not confirmed. Intent 5: content download (HubSpot, 2026-11-28). Total 20, tier A.",HubSpot (read only); https://wrenfieldsupply.example.com/about,2026-12-07,can-spam-opt-out,existing-contact-new-account,inbound: follow up as a reply to the download not as cold email
Brindle Analytics,brindleanalytics.example.com,B2B software,340,US,Felix,Navarro,Controller,felix.navarro@brindleanalytics.example.com,valid,,US,Senior AP Accountant job ad,2026-11-30,https://brindleanalytics.example.com/careers/senior-ap-accountant,4,4,16,A,"Fit 4: software, 340 staff (above 80-300), US, NetSuite (job ad), controller verified. Intent 4: senior AP ad (careers, 2026-11-30); Series C (2026-06-02) older than 6 months, contributes 0. Total 16, tier A.",data provider search 2026-12-07,2026-12-07,can-spam-opt-out,new,
Copperleaf Engineering Services,copperleafeng.example.com,Engineering services,95,US,Ruth,Abernathy,VP Finance,rabernathy@copperleafeng.example.com,valid,,US,VP Finance blog post on 12-day close,2026-11-05,https://copperleafeng.example.com/blog/why-our-close-takes-12-days,4,4,16,A,"Fit 4: engineering services, 95 staff, US, VP Finance verified; accounting system not found. Intent 4: public statement of the problem (company blog, 2026-11-05). Total 16, tier A.",web research 2026-12-06; data provider,2026-12-07,can-spam-opt-out,new,economic buyer is the only finance contact found
Lindqvist Marine Parts Ltd,lindqvistmarine.example.com,Wholesale distribution,120,UK,Callum,Rees,Finance Manager,c.rees@lindqvistmarine.example.com,accept_all,,UK,Purchase Ledger Clerk job ad,2026-11-18,https://lindqvistmarine.example.com/jobs/purchase-ledger-clerk,4,4,16,A,"Fit 4: marine parts distribution, 120 staff, UK, Xero (job ad); email catch-all so no persona point. Intent 4: purchase ledger ad (jobs page, 2026-11-18). Total 16, tier A.",data provider search 2026-12-07,2026-12-07,legitimate-interests,new,"accept_all: deliverability risk; HOLD: UK LIA not yet signed off"
Tidewater Lab Supply,tidewaterlab.example.com,Wholesale distribution,180,US,Simone,Hartigan,Controller,shartigan@tidewaterlab.example.com,valid,,US,NetSuite Administrator ad citing QuickBooks to NetSuite migration in Q1 2027,2026-11-12,https://tidewaterlab.example.com/careers/netsuite-admin,5,3,15,B,"Fit 5: lab-supply distribution, 180 staff, US, QuickBooks Online moving to NetSuite, controller verified. Intent 3: system migration (careers, 2026-11-12). Total 15, tier B.",data provider search 2026-12-07,2026-12-07,can-spam-opt-out,flagged-owned-by-nora-quill,do not contact until Nora confirms
Marrowbone Software,marrowbone.example.com,B2B software,130,US,Ezra,Linwood,Controller,ezra@marrowbone.example.com,valid,,US,Series A; Staff Accountant job ad,2026-11-02,https://marrowbone.example.com/careers/staff-accountant,5,3,15,B,"Fit 5: software, 130 staff, US, QuickBooks Online (job ad), controller verified. Intent 3: Series A (press, 2026-08-19) 2 + staff accountant ad (careers, 2026-11-02) +1. Total 15, tier B.",data provider search 2026-12-07; https://marrowbone.example.com/news/series-a,2026-12-07,can-spam-opt-out,new,
Kestrel Freight Brokers,kestrelfreight.example.com,Logistics and freight,55,US,June,Petrakis,CFO,june.petrakis@kestrelfreight.example.com,valid,,US,Started as CFO,2026-11-10,https://kestrelfreight.example.com/news/welcome-june,4,3,12,B,"Fit 4: freight brokerage, 55 staff (below 80-300), US, QuickBooks Online (job ad), CFO verified. Intent 3: new CFO (company news, 2026-11-10). Total 12, tier B.",data provider job-change field,2026-12-07,can-spam-opt-out,new,senior contact: shorter sequence
Bellwether Field Services,bellwetherfs.example.com,Field services,70,US,Marco,Duarte,Head of Finance,mduarte@bellwetherfs.example.com,valid,,US,Second Staff Accountant job ad,2026-10-20,https://bellwetherfs.example.com/careers/staff-accountant,4,2,8,C,"Fit 4: field services, 70 staff (below 80-300), US, QuickBooks Online (job ad), head of finance verified. Intent 2: finance team growth (careers, 2026-10-20). Total 8, tier C.",data provider search 2026-12-07,2026-12-07,can-spam-opt-out,new,hold for nurture; re-score if an AP ad appears
```

## 6. Five strongest leads

1. **Fernhill Supply Co.** (25, A): their AP job ad describes Brightlane's exact use case, and a new CFO arrived six weeks earlier.
2. **Northvale Logistics** (20, A): new Controller in month three, fresh Series B.
3. **Wrenfield Builders Supply** (20, A): they came to us (content download). Treat as a warm follow-up, not cold email. Confirm their accounting system before anything else.
4. **Brindle Analytics** (16, A): hiring senior AP now; larger than our sweet spot, so expect a longer process.
5. **Copperleaf Engineering Services** (16, A): the VP Finance has written publicly about a 12-day close. The best personalisation hook in the batch.

## 7. Open questions and TODOs

- [TODO: UK legitimate interests assessment is drafted but not signed off (`company-context` section 9). All 7 UK contacts, including Lindqvist, stay out of any send until it is.]
- [TODO: Nora Quill to confirm whether Tidewater Lab Supply is active. Until then it stays flagged and is not contacted.]
- [TODO: 6 accept-all addresses. Send to them only if you accept the bounce risk, and in small numbers.]
- [TODO: Accounting system unconfirmed for 4 accounts (including Wrenfield and Copperleaf). Ask on the first call; their fit score may rise by 1.]
- `contact_linkedin_url` is blank for every row in this example. In a real run it holds the URL returned by the data provider; the agent never scrapes LinkedIn.

**Waiting for your approval:** shall I (a) create these 54 contacts and 29 companies in HubSpot, and (b) pass the tier A and B rows to `cold-email-sequence`? I will not do either until you say yes.
