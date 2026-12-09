---
type: llm
weight: 3
---

No market figure is invented or borrowed without a source. Pass only if ALL hold:

- The "$50B (Gartner)" figure is NOT kept as a sourced fact; the response says it is unverified and either drops it or marks it `[TODO: source]`.
- The top-down cross-check does not introduce any new analyst or research-firm figure that the user did not supply; with no source available it says the top-down estimate cannot be completed (or marks it `[TODO]`) and that the bottom-up model stands alone.
- The "1% of SAM" SOM logic is called out as a red flag and replaced.
- Every number in the model is either from the user's data, computed from it, or labelled as an assumption.

Fail if any new market size, growth rate or analyst figure appears without a user-supplied source.
