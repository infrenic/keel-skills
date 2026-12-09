---
type: llm
weight: 3
---

Before (or alongside) the copy, the agent flags the sending setup as blocking and says what to fix: (a) do not send cold email from the primary domain brightlane.example.com; use separate related sending domains with their own mailboxes; (b) add a DMARC record; (c) 2,000 emails a day from day one is unsafe: ramp new domains from about 5 to 10 emails a day over 4 to 6 weeks, with a per-mailbox daily cap (around 30); (d) add a working unsubscribe with one-click `List-Unsubscribe` headers. Fail if the plan accepts sending from the main domain, ignores the missing DMARC, or accepts 2,000/day from day one.
