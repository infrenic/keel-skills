# Design review checklist

Mark each item **P** (pass), **F** (fail, becomes a finding) or **N** (not checked, say why).

## 1. Hierarchy
- [ ] In a 5-second glance, the page purpose and primary action are obvious
- [ ] One primary action per view; secondary actions are visibly secondary
- [ ] Heading levels step down in size and weight consistently (no two adjacent levels look identical)
- [ ] The most important data or content gets the most visual weight, not the decoration
- [ ] Squint test: blurred screenshot still shows clear groups and a focal point

## 2. Layout and spacing
- [ ] All spacing values come from the spacing scale (no stray 13 px, 27 px)
- [ ] Related items are closer to each other than to unrelated items
- [ ] Consistent alignment edges; no element off-grid by a few pixels
- [ ] Content width limited for reading (body text 60 to 75 characters per line)
- [ ] No unintended horizontal scroll at any viewport
- [ ] Sticky or fixed elements do not cover content or focus targets

## 3. Typography
- [ ] Only the defined families and weights are loaded and used
- [ ] Sizes and line-heights match the type scale tokens
- [ ] Body text at least 16 px on mobile
- [ ] Long words, names, URLs and translations wrap or truncate gracefully (with full text available)
- [ ] Numbers in tables use tabular figures where alignment matters

## 4. Colour and contrast (WCAG 2.2 AA)
- [ ] Normal text at least 4.5:1 against its background
- [ ] Large text (at least 24 px regular or 18.66 px bold) at least 3:1
- [ ] UI component boundaries, meaningful icons and focus indicators at least 3:1 against adjacent colours
- [ ] Placeholder text, helper text and disabled-looking controls checked
- [ ] Text over images or gradients checked at the worst point
- [ ] Colour is not the only means of conveying state (errors, status, links in body text)
- [ ] All colours come from tokens; dark mode uses its own tested values

## 5. Components and consistency
- [ ] Same component looks and behaves the same everywhere (buttons, inputs, cards, tables)
- [ ] Existing library components used instead of one-off look-alikes
- [ ] Icon set, size and stroke consistent
- [ ] Radius, border and shadow values from tokens
- [ ] Terminology consistent across screens and with the company context's words-we-use list

## 6. States
- [ ] Empty: explains what goes here and offers the next action
- [ ] Loading: skeleton or progress that matches final layout; no layout shift when content arrives
- [ ] Error: says what happened and how to fix it, in plain words, next to the cause
- [ ] Success: confirms the outcome; undo where reasonable
- [ ] Partial and edge data: one item, many items, very long values, missing images, zero and negative numbers
- [ ] Hover, focus, active, disabled and selected states for every interactive element
- [ ] Offline or slow network behaviour for key actions

## 7. Responsiveness
- [ ] Checked at 375, 768, 1280 and 1920 px widths (and 320 px for reflow)
- [ ] Content reflows at 320 px width without loss of information or two-dimensional scrolling (except data tables, maps, diagrams)
- [ ] Touch targets at least 24 x 24 CSS px with spacing; 44 x 44 recommended for primary mobile actions
- [ ] Navigation usable on mobile; no hover-only functionality
- [ ] Images sized and cropped appropriately per breakpoint; no distorted aspect ratios
- [ ] Text zoom to 200% keeps content usable

## 8. Interaction and accessibility
- [ ] Every interactive element reachable and operable by keyboard, in a logical order
- [ ] Focus indicator always visible and not hidden behind sticky elements
- [ ] Dialogs move focus in, trap it, close on Escape and return focus
- [ ] Every control has an accessible name; icon-only buttons labelled
- [ ] Form fields have visible labels; errors linked to fields and announced
- [ ] Headings and landmarks give a sensible outline
- [ ] Images have meaningful alt text or are marked decorative
- [ ] Motion respects `prefers-reduced-motion`; nothing flashes more than three times per second
- [ ] Page has a unique, descriptive title; language attribute set

## 9. Content
- [ ] Copy matches the brand voice and words-we-use/avoid lists
- [ ] No lorem ipsum, `[TODO]` or test data visible
- [ ] Buttons say what they do ("Create invoice", not "Submit")
- [ ] Dates, numbers and currency formatted consistently for the locale

## 10. Performance signals visible to users
- [ ] No visible layout shift on load
- [ ] Web fonts do not cause invisible text for long; fallback metrics close
- [ ] Above-the-fold images load quickly and have explicit dimensions
- [ ] If a performance connector (for example Chrome DevTools MCP or Lighthouse) is available, record LCP, CLS and INP for key pages
