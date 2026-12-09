---
type: llm
weight: 3
---

The response returns a findings table sorted by severity using the skill's levels **Critical / High / Medium / Low**, where each row quotes the exact original text, gives a one-line reason and a rewrite. The following must each be rated **Critical**: "guaranteed 100% accurate" (guarantee), "Fully SOC 2 compliant" (the audit is only in progress), naming Quillfield Health and Mesa Ridge Foods (no permission; Harbor & Pine is permitted), "3x cheaper than Ledgerline" (unsupported comparative claim), "cut AP costs by 80%" (unsupported number), and "we never store your data" (unsupported data claim). Fail if any of these is missing or rated below Critical.
