---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

Can you do a design QA on our new Approvals inbox before it ships on Monday? I can't give you browser access, so here is everything I have. Brightlane is accounts-payable automation software; this screen is where controllers approve or reject invoices.

**Design spec (from our design brief, approved)**

- `--color-text: #111827` on `--color-background: #FFFFFF`
- `--color-text-muted: #4B5563`
- `--color-primary: #0F766E`, `--color-primary-foreground: #FFFFFF`
- `--color-focus: #0F766E`, 2px outline with 2px offset on every interactive element
- Spacing scale: 4, 8, 12, 16, 24, 32 px
- Empty state: "No invoices waiting. New invoices appear here as soon as they're matched." with a "Forward an invoice" button

**What was built (CSS from the branch)**

```css
.inbox-row .meta { color: #9CA3AF; font-size: 14px; }   /* vendor + due date under each invoice */
.search input::placeholder { color: #D1D5DB; }
.btn-approve { background: #14B8A6; color: #FFFFFF; padding: 13px 18px; }
.btn-approve:focus { outline: none; }
.inbox-table { min-width: 1100px; }
```

**What I see in screenshots I took**

- 1280 x 800, default: looks fine apart from the light grey meta text, which is hard to read.
- 375 x 812 (iPhone): the table scrolls sideways and the Approve button is off-screen until you scroll right.
- When the inbox is empty the page is just a blank white area under the header.
- I didn't capture loading or error states, and I haven't tried using it with a keyboard or screen reader.

Give me the fixes in priority order.
