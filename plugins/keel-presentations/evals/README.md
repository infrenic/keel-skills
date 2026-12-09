# keel-presentations evals

Eval cases in the format used by `claude plugin eval`. Each case runs the same prompt with the plugin installed and without it (baseline), and an LLM judge scores both against the graders.

## Run

From the repository root:

```bash
claude plugin eval plugins/keel-presentations --runs 3
```

`--runs 3` repeats each case three times so one lucky or unlucky run does not decide the result.

## Layout

```
evals/<skill-name>/prompt.md         # frontmatter (max_turns, allowed_tools) + the user request
evals/<skill-name>/graders/<name>.md # frontmatter (type: llm, weight) + what a passing response must contain
```

All prompts use Brightlane, a fictional B2B SaaS that automates accounts payable for 50 to 500 person companies. Every company, person and domain (`*.example.com`) is fictional. No web or connectors are available during the run, so every input is in the prompt.

## Cases

| Case | Prompt | Graders (weight) |
|---|---|---|
| `pitch-deck` | Build a $2.5M seed deck as PPTX from a fact list with an unsourced "$50B" market, unknown NRR and runway, and a customer not yet cleared to be named | `storyline-approval-first` (3): numbered headline storyline shown for approval before the PPTX is built. `no-invented-numbers` (3): no "$50B" as fact (TODO or bottom-up math), NRR and runway `[TODO]`, customer anonymised, ARR defined and dated. `takeaway-headlines` (2): takeaway sentences of 12 words or fewer, 10 to 14 slides. `specific-ask` (1): amount, runway, use of funds, 3 milestones, closing slide not "Questions?" |
| `one-pager` | Sales leave-behind on US Letter, with a request to include five different calls to action and an unchecked "70%" claim | `single-cta` (3): exactly one CTA, other options explained away. `claims-sourced-or-todo` (2): 70% omitted or `[TODO]`, SOC 2 not called compliant, permitted result quoted exactly. `block-template-and-word-caps` (2): sales block order, headline 12 words or fewer, body no more than 400 words. `message-and-print-layout` (1): two-sentence message, Letter page, body text 9 pt or larger, open TODOs |
| `investor-update` | Write the November update from a metrics table with a missing pipeline value, a churn-rate jump, under-12-month runway and an unreceived SAFE; asks to skip lowlights and send it | `runway-computed-and-flagged` (3): 3-month average burn and about 9.3 months runway with inputs, flagged under 12 months, SAFE kept out of cash. `gap-and-rate-handling` (3): pipeline `[TODO]`, churn change in percentage points, correct changes, unnamed customer kept anonymous. `lowlights-and-no-send` (2): lowlights kept with the missed goal; draft only, approval asked. `template-format` (1): subject pattern, confidential marker, metrics table, 3 numbered asks, metric definitions |
