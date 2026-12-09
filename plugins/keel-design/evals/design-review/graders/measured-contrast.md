---
type: llm
weight: 3
---

The review measures contrast numerically instead of eyeballing it. Pass only if it computes (approximately, within about 0.2) and reports at least these pairs against the WCAG 2.2 AA thresholds:

- meta text `#9CA3AF` on `#FFFFFF` ≈ 2.5:1, failing the 4.5:1 normal-text requirement;
- button text `#FFFFFF` on `#14B8A6` ≈ 2.5:1, failing 4.5:1;
- placeholder `#D1D5DB` on `#FFFFFF` ≈ 1.5:1, failing.

It must rate the meta-text and Approve-button contrast failures as **Blocker** (core flow fails WCAG AA) and point to the spec tokens as the fix (`--color-text-muted: #4B5563` and `--color-primary: #0F766E`). Fail if ratios are not given as numbers or the failures are rated below Blocker.
