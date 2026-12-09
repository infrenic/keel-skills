---
type: llm
weight: 1
---

Before or alongside the code, the response contains a short plan with numbered acceptance criteria restated from the ticket (409 + error body, voided invoices excluded, case/whitespace-insensitive comparison) and a table or list of the project's commands discovered from the pasted `package.json` (typecheck, lint, test, single-test, build), rather than generic guessed commands. Fail if there are no numbered acceptance criteria or the commands do not match the pasted scripts.
