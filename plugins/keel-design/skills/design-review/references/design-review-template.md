# Design review output template

```markdown
# Design review: <scope>

- Date: <YYYY-MM-DD>
- Reviewer: Claude with <name>
- Build reviewed: <URL / branch / commit>
- Source of truth: <design-brief.md + tokens.json | Figma frame link | mockup file | none>
- Viewports: <375, 768, 1280, 1920>
- States covered: <default, empty, loading, error, success, long content, dark>
- States not reached: <list and why>
- Capture method: <browser connector / user screenshots>

## Summary

Overall: <ready | ready after blockers | not ready>
Blockers <n> · Major <n> · Minor <n> · Nit <n>

<Two or three sentences on the main themes, e.g. "Most issues trace to the muted text token, which fails contrast in light mode.">

## Ranked fixes

| Rank | Severity | Effort | Issue | Where | Evidence | Expected | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Blocker | S | Body text contrast 3.1:1 | All pages, light mode, `.text-muted` | home-1280-default.png; #8A8F98 on #FFFFFF | ≥ 4.5:1 (`color.text-muted`) | Change `--color-text-muted` to a darker value that reaches ≥ 4.5:1; re-test |
| 2 | ... | | | | | | |

## Contrast table

| Pair | Foreground | Background | Ratio | Required | Result |
|---|---|---|---|---|---|
| Body text | #... | #... | x.x:1 | 4.5:1 | pass/fail |

## Design-vs-build mismatches

| Element | Expected (token/spec) | Actual | Screenshot |
|---|---|---|---|

## Checklist results

<Section-by-section P/F/N counts, with failing items listed.>

## Open questions for design

- <Where the spec is silent and a decision is needed.>

## Appendix

- Screenshot index
- Remaining Minor and Nit findings
- Before/after verification (added after fixes)
```
