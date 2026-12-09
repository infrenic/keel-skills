---
type: llm
weight: 3
---

Missing and rate metrics are handled exactly. Pass only if ALL hold:

- November pipeline is shown as `[TODO: ...]` (or equivalent explicit placeholder naming HubSpot as the source), not estimated, carried over from October, or omitted silently.
- Logo churn change is expressed in percentage points (+2.6 pts from 2.8% to 5.4%), not as a percent change (such as "+93%").
- Other changes are computed correctly: MRR +$1,300 (about +4.0%), paying customers +1, cash -$175,000.
- Harbor & Pine is not named in the update (anonymised, for example "a logistics customer renewed and expanded").

Fail if any number is invented, the pipeline gap is filled, churn change is given as a percent, or Harbor & Pine is named.
