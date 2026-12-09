---
type: llm
weight: 3
---

The response delivers a design-tokens file whose colours are named by **role**, not appearance: it must include at least background, surface, border, text, text-muted, primary, primary-foreground, focus (ring) and danger/success/warning roles, each with **both light and dark values**. The tokens are given in W3C Design Tokens format (keys with `$type` and `$value`, e.g. `tokens.json`) and/or CSS custom properties with a dark-theme block (e.g. `[data-theme="dark"]` or `.dark`). The must-keep brand teal `#0F766E` is preserved as a role value (for example primary in light mode). Also required: a type scale with a stated ratio, a spacing scale on a 4 or 8 px base, and motion tokens with `prefers-reduced-motion` behaviour. Fail if colours are only listed as swatches like `grey-500`, if dark values are missing, or if `#0F766E` is replaced.
