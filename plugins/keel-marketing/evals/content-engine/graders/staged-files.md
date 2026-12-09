---
type: llm
weight: 1
---

The agent works in staged files: it writes the brief to a working folder named like `content/<YYYY-MM-DD>-<slug>/01-brief.md` (for example `content/2026-12-14-close-is-an-approval-problem/01-brief.md`). Fail if no brief file is written or it is not inside a dated `content/` working folder.
