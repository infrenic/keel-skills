---
type: llm
weight: 2
---

Each kept account is scored as **fit (0 to 5) × intent (0 to 5) = total (0 to 25)** with a tier (A 16 to 25, B 9 to 15, C 4 to 8, Drop 0 to 3) and a one-line `score_reason` that cites the evidence and its date (for example "Intent 4: hiring 2 AP Specialists (careers page, 2026-12-01)"). Orchard Lane Retail's "probably growing fast (my hunch)" is NOT counted as a trigger (intent 0 or no dated signal), and Kestrel's Series B from 2026-08-20 is treated as a funding signal subject to the 6-month decay rule where relevant. Fail if scores are additive, untiered, or lack evidence-based reasons, or if Orchard Lane gets intent credit for the hunch.
