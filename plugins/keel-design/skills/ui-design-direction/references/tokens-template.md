# Tokens template

Name tokens by role, not by appearance (`color.text-muted`, not `color.grey-500`), so a theme change does not require renaming. Keep the set small: a token that is used once is probably a one-off style, not a token.

## tokens.json (W3C Design Tokens Community Group format)

The values below are a neutral skeleton to show structure. Replace every value with the chosen direction's values.

```json
{
  "font": {
    "family": {
      "display": { "$type": "fontFamily", "$value": ["<Display Face>", "Georgia", "serif"] },
      "body":    { "$type": "fontFamily", "$value": ["<Body Face>", "system-ui", "sans-serif"] },
      "mono":    { "$type": "fontFamily", "$value": ["<Mono Face>", "ui-monospace", "monospace"] }
    },
    "size": {
      "xs":  { "$type": "dimension", "$value": "0.8rem" },
      "sm":  { "$type": "dimension", "$value": "0.889rem" },
      "md":  { "$type": "dimension", "$value": "1rem" },
      "lg":  { "$type": "dimension", "$value": "1.25rem" },
      "xl":  { "$type": "dimension", "$value": "1.563rem" },
      "2xl": { "$type": "dimension", "$value": "1.953rem" },
      "3xl": { "$type": "dimension", "$value": "2.441rem" }
    },
    "lineHeight": {
      "tight": { "$type": "number", "$value": 1.15 },
      "body":  { "$type": "number", "$value": 1.55 }
    }
  },
  "color": {
    "background":         { "$type": "color", "$value": "<hex>" },
    "surface":            { "$type": "color", "$value": "<hex>" },
    "surface-raised":     { "$type": "color", "$value": "<hex>" },
    "border":             { "$type": "color", "$value": "<hex>" },
    "text":               { "$type": "color", "$value": "<hex>" },
    "text-muted":         { "$type": "color", "$value": "<hex>" },
    "primary":            { "$type": "color", "$value": "<hex>" },
    "primary-foreground": { "$type": "color", "$value": "<hex>" },
    "accent":             { "$type": "color", "$value": "<hex>" },
    "focus":              { "$type": "color", "$value": "<hex>" },
    "success":            { "$type": "color", "$value": "<hex>" },
    "warning":            { "$type": "color", "$value": "<hex>" },
    "danger":             { "$type": "color", "$value": "<hex>" },
    "info":               { "$type": "color", "$value": "<hex>" }
  },
  "space": {
    "1": { "$type": "dimension", "$value": "4px" },
    "2": { "$type": "dimension", "$value": "8px" },
    "3": { "$type": "dimension", "$value": "12px" },
    "4": { "$type": "dimension", "$value": "16px" },
    "6": { "$type": "dimension", "$value": "24px" },
    "8": { "$type": "dimension", "$value": "32px" },
    "12": { "$type": "dimension", "$value": "48px" },
    "16": { "$type": "dimension", "$value": "64px" }
  },
  "radius": {
    "sm":   { "$type": "dimension", "$value": "<px>", "$description": "inputs, tags" },
    "md":   { "$type": "dimension", "$value": "<px>", "$description": "buttons, cards" },
    "full": { "$type": "dimension", "$value": "9999px", "$description": "pills, avatars" }
  },
  "motion": {
    "duration": {
      "fast": { "$type": "duration", "$value": "120ms", "$description": "hover, press" },
      "base": { "$type": "duration", "$value": "200ms", "$description": "menus, toggles" },
      "slow": { "$type": "duration", "$value": "320ms", "$description": "dialogs, page transitions" }
    },
    "easing": {
      "standard": { "$type": "cubicBezier", "$value": [0.2, 0, 0, 1] },
      "exit":     { "$type": "cubicBezier", "$value": [0.4, 0, 1, 1] }
    }
  }
}
```

The type sizes above follow a 1.25 ratio from a 1rem base, as an example of a stated scale. Use the ratio chosen in the brief.

## tokens.css

```css
:root {
  --font-display: "<Display Face>", Georgia, serif;
  --font-body: "<Body Face>", system-ui, sans-serif;

  --color-background: <hex>;
  --color-surface: <hex>;
  --color-text: <hex>;
  --color-text-muted: <hex>;
  --color-primary: <hex>;
  --color-primary-foreground: <hex>;
  --color-border: <hex>;
  --color-focus: <hex>;

  --space-1: 4px;  --space-2: 8px;  --space-4: 16px;  --space-8: 32px;
  --radius-sm: <px>;  --radius-md: <px>;
  --duration-fast: 120ms;  --duration-base: 200ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
}

[data-theme="dark"] {
  --color-background: <hex>;   /* avoid pure #000 */
  --color-surface: <hex>;
  --color-text: <hex>;         /* avoid pure #fff on dark */
  --color-text-muted: <hex>;
  --color-primary: <hex>;      /* re-check contrast; usually lighter than light-mode primary */
  --color-border: <hex>;
}

@media (prefers-reduced-motion: reduce) {
  :root { --duration-fast: 0ms; --duration-base: 0ms; }
}
```

## Mapping notes

- **shadcn/ui:** map roles onto its CSS variables (`--background`, `--foreground`, `--primary`, `--primary-foreground`, `--muted`, `--muted-foreground`, `--border`, `--ring`, `--radius`) in the global stylesheet; keep the role names above as the source of truth in `tokens.json`.
- **Tailwind:** expose the CSS variables through the theme (for example `colors: { primary: "var(--color-primary)" }` or the `@theme` block in Tailwind v4) rather than hard-coding hex values in components.
- **Figma:** create one variable collection per group (colour with light/dark modes, spacing, radius) using the same names, so Figma variables and code tokens round-trip.

## Contrast check

For every text/background and UI-boundary pair, record the ratio. WCAG 2.2 AA thresholds: 4.5:1 for normal text, 3:1 for large text (at least 24 px regular or 18.66 px bold), 3:1 for UI component boundaries, icons that carry meaning and focus indicators.
