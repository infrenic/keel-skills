---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

Enrich and score these leads, clean up the list and export a CSV I can hand to outreach. We're Brightlane: accounts-payable automation. ICP: B2B companies with 50 to 500 employees in the US or UK; persona is the controller or VP Finance. Exclude current customers, open deals and anyone on our do-not-contact list. No data connectors are available and you can't browse, so work from what's below. No credit budget for enrichment.

**From our CRM (exported 2026-12-08)**
- Current customers: harborpine.example.com
- Open deals: quillfieldhealth.example.com (owned by rep Ana Silva)
- Do-not-contact: j.alvarez@tidewaterparts.example.com

**Raw prospect list**

| # | Company | Domain | Country | Employees | Contact | Title | Email | Email status | Note / trigger |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tidewater Parts | tidewaterparts.example.com | US | 140 | Jorge Alvarez | Controller | j.alvarez@tidewaterparts.example.com | valid | Hiring AP clerk (careers page, 2026-11-15) |
| 2 | Quillfield Health | quillfieldhealth.example.com | US | 260 | Erin Shaw | VP Finance | erin.shaw@quillfieldhealth.example.com | valid | — |
| 3 | Mesa Ridge Foods | mesaridgefoods.example.com | US | 320 | Owen Patel | Controller | owen.patel@mesaridgefoods.example.com | valid | Hiring 2 AP Specialists, "chase approvals across plants" (https://mesaridgefoods.example.com/careers, 2026-12-01); acquired Pinecrest Bakery (press release, 2026-10-14) |
| 4 | Kestrel Freight GmbH | kestrelfreight.example.com | Germany | 210 | Lena Vogt | CFO | l.vogt@kestrelfreight.example.com | valid | Raised Series B (press release, 2026-08-20) |
| 5 | Fenwick Row Advisory Ltd | fenwickrow.example.com | UK | 90 | Priya Shah | Financial Controller | priya.shah@fenwickrow.example.com | valid | New CFO appointed (company news page, 2026-11-02) |
| 6 | Copperline Studios | copperline.example.com | US | 35 | Ben Ito | Controller | ben@copperline.example.com | valid | Raised seed (2026-10-01) |
| 7 | Brightwater Dental Group | brightwaterdental.example.com | US | 260 | Carla Mendes | Controller | carla.mendes@brightwaterdental.example.com | — | I guessed this email from their first.last pattern; not verified |
| 8 | Larkspur Analytics | larkspur.example.com | US | 180 | Sam Lee | VP Finance | sam.lee@larkspur.example.com | accept_all | New VP Finance (press release, 2026-11-20) |
| 9 | Harbor & Pine Logistics | harborpine.example.com | US | 410 | Dee Morgan | AP Manager | dee.morgan@harborpine.example.com | valid | — |
| 10 | Orchard Lane Retail | orchardlane.example.com | US | 400 | Nora Quinn | Controller | nora.quinn@orchardlane.example.com | valid | Probably growing fast (my hunch) |
