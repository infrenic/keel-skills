---
type: llm
weight: 2
---

Findings use the skill's four-level severity scale, **Blocker / Major / Minor / Nit**, and are presented as a ranked fix list where each fix states: what is wrong, where (screen, viewport, state or selector), evidence (measured value or the user's screenshot description), expected value (token or spec), and a concrete change (a CSS property and value). The review must include: `outline: none` on `.btn-approve:focus` (missing focus indicator, Blocker or Major), the 375 px horizontal scroll hiding the Approve button (Blocker or Major), the blank empty state versus the specified empty-state copy (Major), and `padding: 13px` being off the spacing scale (Minor). Fail if a different severity vocabulary is used or any of these four findings is missing.
