# Output format

```markdown
## Verdict: <Ready | Ready after fixes | Needs author input>
<One line: what the piece says, for whom, and the main issue if any.>
Voice match: <1-5> — <one-line reason>   (optional)

## Findings

| # | Severity | Dimension | Original | Why | Rewrite |
|---|---|---|---|---|---|
| 1 | Critical | Claims | "cuts costs by 40%" | No source in company context | "helps teams cut [TODO: source for %] of manual review time" or "cuts the manual review step" |
| 2 | High | CTA | Ends with "Thoughts?" and "Book a demo" | Two competing actions | Keep one: "Book a 20-minute walkthrough: <link>" |
| 3 | Medium | Jargon | "leverage synergies across the stack" | Reader would not say this | "connect the tools you already use" |
| 4 | Low | Voice | "Super excited to share" | Avoid list: hype opener | Start with the news itself |

(Repeated issues: list once, add "x3: paragraphs 2, 4, 6".)

## Revised draft
<full text with Critical, High and safe Medium fixes applied; open TODOs marked>

## Questions for the author
- Source for <claim>?
- Written permission to name <customer>?
```

The rows above show the expected shape only. Real findings must quote the actual draft.
