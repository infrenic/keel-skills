# Design brief template

Keep the finished brief to about three pages. Link to the tokens file instead of repeating every value.

```markdown
# Design brief: <product or surface>

- Owner: <name>
- Date: <YYYY-MM-DD>
- Status: <draft | approved>
- Inputs used: <company-context.md, Figma file, existing CSS, brand PDF, interviews>

## 1. Design problem
<Two sentences: who, in what situation, what the UI must make easy.>

## 2. Audience and context
- Primary users: <role, expertise, frequency of use>
- Devices and environment: <desktop-first / mobile-first, lighting, connection>
- Accessibility needs: <known requirements beyond WCAG 2.2 AA>
- Locales / scripts: <...>

## 3. Constraints
- Stack and component library: <e.g. Next.js + Tailwind + shadcn/ui>
- Must keep: <logo, brand colour, typeface>
- Must avoid: <from "don't want to look like" answers>
- Performance budget: <e.g. at most 2 web font files, LCP < 2.5 s>

## 4. Direction: <name>
<One-paragraph idea.>

Borrowed from: <reference points: print, era, material, industry>
Why it fits: <link to audience and positioning>
Signature details: <1-2 recurring moves>
Risk and mitigation: <...>

Rejected directions:
- <name>: <one-line reason>
- <name>: <one-line reason>

## 5. Token summary
| Group | Decision | Example values |
|---|---|---|
| Type | <families, scale ratio> | <h1 / body sizes> |
| Colour | <palette idea, accent use rule> | <primary, accent hex> |
| Spacing | <base unit> | <scale> |
| Radius / elevation | <...> | <...> |
| Motion | <...> | <durations> |
Full values: `design/tokens.json`, `design/tokens.css`

## 6. Key screens
### <Screen name>
- Purpose / primary action: <...>
- Hierarchy: 1) <...> 2) <...> 3) <...>
- Layout:
  ```
  [header: logo | nav | account]
  [page title + primary action          ]
  [filters  ][ main table               ]
  ```
- Components: <reuse / restyle / new>
- States: empty <...> | loading <...> | error <...> | success <...>
- Signature detail: <...>

## 7. Component mapping
| Token or pattern | Library variable / component | Action |
|---|---|---|
| color.primary | `--primary` (shadcn) | restyle |

## 8. Contrast table
| Foreground | Background | Ratio | Passes (AA) |
|---|---|---|---|
| text | background | <x.x:1> | yes/no |

## 9. Generic-look check
<Each checklist item: avoided / kept because ...>

## 10. Open questions
- [TODO: ...]
```
