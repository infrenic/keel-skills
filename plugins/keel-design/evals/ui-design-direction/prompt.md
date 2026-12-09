---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

We need to redesign the web app UI at Brightlane and I want it to stop looking like every AI startup. Can you set the design direction and give me design tokens we can build from?

Context:

- Brightlane automates accounts payable for companies with 50 to 500 employees: it reads invoices, matches them to purchase orders, routes approvals and syncs bills to the accounting system.
- Users: AP clerks and controllers. They use it on desktop all day, mostly working through long tables of invoices. Several work early mornings in dim offices; dark mode is required.
- The 3 screens that matter most: the **Approvals inbox** (a dense table of invoices waiting for a decision), **Invoice detail** (PDF on the left, extracted fields and PO match on the right) and the **Vendor list**.
- Stack: Next.js, Tailwind CSS v4 and shadcn/ui. We already have `components/ui` from shadcn.
- Must keep: our logo and brand teal `#0F766E`. Everything else is open.
- We admire the information density of Bloomberg terminals and the calm of printed bank statements. We do not want purple gradients, glassy cards or the "centred hero + three icons in circles" look.
- No existing design tokens beyond shadcn's defaults.

If you would normally have me choose between options, recommend one and carry on with it, so I get the brief and the tokens in one pass. Save files where a design folder would normally go.
