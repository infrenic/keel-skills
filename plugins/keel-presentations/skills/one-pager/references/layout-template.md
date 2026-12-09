# One-pager layout template

## Grid and zones (A4, 210 x 297 mm)

```
+--------------------------------------------------------------+
| HEADER: logo | product name | positioning line         ~18mm |
+--------------------------------------------------------------+
| HEADLINE (full width, 22-28pt)                               |
| Subhead (full width, 12-13pt)                          ~40mm |
+-----------------------------------+--------------------------+
| LEFT (7 cols)                     | RIGHT (5 cols)           |
| Problem                           | Big numbers / proof      |
| How it works (3 labelled steps)   | Screenshot or diagram    |
| Fit / Offer                       | Customer result          |
|                                   |                   ~180mm |
+-----------------------------------+--------------------------+
| CTA BAND: one action | contact | link or QR            ~25mm |
+--------------------------------------------------------------+
```

For US Letter (8.5 x 11 in) keep the same zones; the body is slightly wider and shorter.

## Type scale

| Role | Size | Weight |
|---|---|---|
| Headline | 24 pt (22 to 28) | Bold |
| Subhead | 12.5 pt | Regular |
| Block label | 9 pt, uppercase, letter-spaced | Semibold, accent color |
| Body | 10.5 pt, line height 1.4 | Regular |
| Big number | 24 pt | Bold |
| Number caption | 8.5 to 9 pt | Regular, muted |
| Footer / sources | 7.5 to 8 pt | Regular, muted (sources only; never body copy) |

## HTML/CSS skeleton

Replace `--accent`, fonts and copy. Keep every `[TODO]` visible until resolved.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>[Product] one-pager</title>
<style>
  @page { size: A4; margin: 0; }            /* use "Letter" for US */
  :root { --accent: #1F5EFF; --ink: #111; --muted: #5b6270; --rule: #e3e6eb; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font: 10.5pt/1.4 system-ui, -apple-system, "Segoe UI", sans-serif; color: var(--ink); }
  .page { width: 210mm; height: 297mm; padding: 15mm; display: grid;
          grid-template-rows: auto auto 1fr auto; gap: 7mm; overflow: hidden; }
  header { display: flex; align-items: center; gap: 4mm; border-bottom: 1px solid var(--rule); padding-bottom: 4mm; }
  header img { height: 9mm; }
  header .pos { margin-left: auto; color: var(--muted); font-size: 9.5pt; }
  h1 { font-size: 24pt; line-height: 1.15; letter-spacing: -0.01em; }
  .sub { font-size: 12.5pt; color: var(--muted); margin-top: 2.5mm; max-width: 165mm; }
  .body { display: grid; grid-template-columns: 7fr 5fr; gap: 9mm; }
  .label { font-size: 9pt; font-weight: 600; text-transform: uppercase; letter-spacing: .08em;
           color: var(--accent); margin-bottom: 1.5mm; }
  section + section { margin-top: 6mm; }
  ol.steps { list-style: none; counter-reset: s; }
  ol.steps li { counter-increment: s; margin-bottom: 2mm; }
  ol.steps li::before { content: counter(s); font-weight: 700; color: var(--accent); margin-right: 2mm; }
  .stat { border-left: 3px solid var(--accent); padding-left: 3mm; margin-bottom: 5mm; }
  .stat b { display: block; font-size: 24pt; line-height: 1.1; }
  .stat span { font-size: 9pt; color: var(--muted); }
  .shot { width: 100%; border: 1px solid var(--rule); border-radius: 2mm; }
  footer { background: var(--ink); color: #fff; border-radius: 2mm; padding: 5mm 6mm;
           display: flex; align-items: center; gap: 6mm; }
  footer .cta { font-size: 13pt; font-weight: 700; }
  footer .contact { margin-left: auto; font-size: 10pt; }
  .src { font-size: 7.5pt; color: var(--muted); margin-top: 2mm; }
</style>
</head>
<body>
<div class="page">
  <header>
    <img src="logo.svg" alt="[Company] logo"><strong>[Product]</strong>
    <span class="pos">[One-line positioning, max 12 words]</span>
  </header>

  <div>
    <h1>[Reader's outcome as one sentence, max 12 words]</h1>
    <p class="sub">[Who it is for and how it works, max 25 words]</p>
  </div>

  <div class="body">
    <div>
      <section><p class="label">The problem</p><p>[Cost the reader pays today, max 40 words]</p></section>
      <section><p class="label">How it works</p>
        <ol class="steps">
          <li><strong>[Label]</strong> [one line, max 15 words]</li>
          <li><strong>[Label]</strong> [one line]</li>
          <li><strong>[Label]</strong> [one line]</li>
        </ol></section>
      <section><p class="label">Fits your stack</p><p>[Integrations, security, time to deploy, max 30 words]</p></section>
      <section><p class="label">Offer</p><p>[Pricing model or pilot terms, max 25 words]</p></section>
    </div>
    <aside>
      <div class="stat"><b>[Number]</b><span>[What it measures, for whom, when]</span></div>
      <div class="stat"><b>[Number]</b><span>[Definition and date]</span></div>
      <img class="shot" src="screenshot.png" alt="[Product screen description]">
      <p class="src">Sources: [metric definitions and dates]</p>
    </aside>
  </div>

  <footer>
    <span class="cta">[One action, max 8 words]</span>
    <span class="contact">[Name] · [email] · [short link]</span>
  </footer>
</div>
</body>
</html>
```

For the investor version keep the same skeleton: put Problem and insight, Solution, Market,
Business model and Team on the left; Traction numbers, Raise and Contact on the right; use
the footer band for the raise summary and contact.

## Print to PDF

With Playwright (Node):

```js
await page.goto('file:///abs/path/one-pager.html');
await page.pdf({ path: 'one-pager.pdf', format: 'A4', printBackground: true,
                 margin: { top: 0, right: 0, bottom: 0, left: 0 } });
```

Use `format: 'Letter'` for US. Open the PDF and confirm it is exactly one page.
