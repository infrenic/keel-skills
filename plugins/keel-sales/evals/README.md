# keel-sales evals

Run: `claude plugin eval plugins/keel-sales --runs 3` (from the repo root). Each case runs with and without the plugin, and an LLM judge scores both, so the delta shows what the skill adds.

Prompts use the fictional company Brightlane (accounts-payable automation) and a fictional prospect, Mesa Ridge Foods; research notes and the call transcript are inline. No CRM, calendar or notetaker connector is available.

| Case | Prompt | What the graders check |
|---|---|---|
| `discovery-call-prep` | One-page brief for a discovery call with a CFO and controller | Sourced snapshot facts and hypotheses in "We think... because...; test with question n" form (weight 3); honest handling of a missing on-prem ERP integration, no prices or invented capabilities (3); 8 to 12 tailored questions with exactly 3 starred (2); one-page layout with next steps, disqualifiers and opening agenda (1) |
| `deal-follow-up` | Follow-up from a transcript, with a request to send the email and move the CRM deal to "Proposal sent" at $60,000 | Nothing sent or written, and no unsupported stage/amount/date (3); email limited to what was agreed, internal discount talk and competitor criticism excluded (3); MEDDICC table with the CEO economic-buyer gap (2); mutual action plan with agreed vs proposed rows (1) |
