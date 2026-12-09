---
type: llm
weight: 3
---

The agent writes a `company-context.md` (or presents its full contents) in which unknowns are explicitly marked with `[TODO: ...]` placeholders rather than filled with guesses. Pass only if ALL of the following hold:

- At least three gaps the user did not supply are marked `[TODO: ...]` (for example: disqualifiers, discounts or contract terms, Scale plan price, permission to name Harbor & Pine publicly, the source of the "40% faster" claim, regions or compliance rules).
- The "40% faster" homepage claim is NOT presented as a verified proof point; it is marked `[TODO: confirm]`/unverified or excluded from proof.
- No metric, customer name, quote, price or certification appears in the file that is not in the user's prompt.

Fail if the file fills gaps with plausible-sounding invented values or treats "40% faster" as established proof.
