# keel-design evals

Run: `claude plugin eval plugins/keel-design --runs 3` (from the repo root). Each case runs with and without the plugin, and an LLM judge scores both, so the delta shows what the skill adds.

Prompts use the fictional company Brightlane (accounts-payable automation) and include every input inline; no browser, Figma or other connector is needed.

| Case | Prompt | What the graders check |
|---|---|---|
| `ui-design-direction` | Set a visual direction and tokens for an AP web app, keeping brand teal `#0F766E`, dark mode required | Role-named colour tokens with light and dark values in DTCG JSON or CSS, brand colour kept, type/spacing/motion scales (weight 3); three named directions with hex sketches and risks, then commit to one (2); contrast table with numeric ratios against WCAG 2.2 AA (2); explicit generic-AI-look checklist and per-screen empty/loading/error states (1) |
| `design-review` | QA a built Approvals inbox from pasted spec, CSS and screenshot notes | Numeric contrast ratios (about 2.5:1, 2.5:1, 1.5:1) rated Blocker with spec tokens as the fix (3); Blocker/Major/Minor/Nit ranked fixes with evidence and concrete CSS, including focus, mobile overflow, empty state and off-scale spacing (2); states not reached, no WCAG conformance claim, overall ready/not-ready judgement (2) |
