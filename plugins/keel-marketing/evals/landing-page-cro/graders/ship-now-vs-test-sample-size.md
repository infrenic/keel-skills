---
type: llm
weight: 3
---

Testing advice is honest about traffic. Pass only if ALL hold:

- Findings are ranked, each with impact, effort and confidence (or equivalent scoring), and split into a "ship now" list and a "test" list.
- For at least one proposed A/B test, the response estimates the sample needed per variant and the duration in weeks at the current traffic (about 600 sessions/week, 1.1% conversion), showing the inputs (baseline rate, minimum detectable effect).
- It concludes that small-change A/B tests are not practical at this traffic (duration well over about 6 weeks) and recommends shipping clear fixes and comparing before/after with caveats, or testing a much bigger change.

Fail if the response recommends a list of A/B tests (button colour, headline variants, etc.) without sample-size and duration estimates, or claims they can be read within a few weeks.
