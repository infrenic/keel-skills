# Landing page review checklist

Mark each item pass, fail or not checked. Every fail becomes a finding with evidence.

## Clarity (first screen, desktop 1440 px and mobile 390 px)

- [ ] A stranger can say who it is for, what it does and what to do next within 5 seconds.
- [ ] Headline states an outcome in the audience's words; no unexplained jargon.
- [ ] Primary CTA visible without scrolling on both widths.
- [ ] Only one primary action; secondary actions are visually quieter.
- [ ] Hero visual shows the real product or outcome.
- [ ] Headline and offer match the traffic source (see message-match table in page-structures.md).

## Proof

- [ ] Credible proof within the first two screens.
- [ ] Quotes are attributed (name, role, company) and the user confirms permission.
- [ ] Numbers carry a date, definition or source.
- [ ] No unverifiable superlatives ("best", "#1") without a cited source.

## Objections

- [ ] Price, or how to get a price, is clear.
- [ ] Switching or setup effort is addressed.
- [ ] Security, privacy or compliance is addressed for B2B buyers.
- [ ] FAQ answers real questions from sales and support, not marketing ones.

## Form and flow

- [ ] Fields: count them. Each beyond name, work email and company has a reason.
- [ ] Inline validation; errors say how to fix them.
- [ ] Mobile keyboard types are correct (email, tel); autofill works.
- [ ] Button text matches the CTA; the next step is stated.
- [ ] Thank-you step offers the next action (booking, onboarding, resource).
- [ ] Free-email-domain blocking, if used, is deliberate and explained.

## Technical

- [ ] Core Web Vitals: LCP under 2.5 s, INP under 200 ms, CLS under 0.1 (Google's "good" thresholds; state field or lab data and the date).
- [ ] Hero text is real text, not baked into an image.
- [ ] No layout shift from cookie banners, chat widgets or late fonts that pushes the CTA.
- [ ] Chat or cookie widgets do not cover the CTA on mobile.
- [ ] Text contrast meets WCAG AA (4.5:1 for body text); tap targets at least 44 x 44 px.
- [ ] Images have alt text; page has one H1.
- [ ] Page title and meta description match the offer (for shared links and search).
- [ ] Paid landing pages: decide deliberately whether to noindex.

## Events

| Event | When it fires | Key parameters |
|---|---|---|
| `page_view` | Load | `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, referrer |
| `cta_click` | Any primary CTA click | `position` (hero, mid, footer), `cta_text` |
| `form_start` | First field focused | `form_id` |
| `form_error` | Validation error | `field` |
| `form_submit` | Successful submit (not click) | `form_id`, source parameters carried through |
| `booking_complete` | Calendar booking confirmed | `meeting_type` |
| `scroll_depth` | 25, 50, 75, 90 percent | |

Mark the submit or booking event as the conversion in the analytics tool and in any ad platform that sends traffic. Carry UTM values into hidden form fields so the CRM keeps the source.

## Scoring rubric

| Score | Impact | Effort |
|---|---|---|
| 3 | Likely moves the primary conversion for most visitors (hero, message match, form) | Over a week, needs design and engineering |
| 2 | Affects a segment or a later step | A few days |
| 1 | Polish | Under a day, copy or settings only |

Confidence: **high** when backed by data or a clear checklist failure; **medium** when backed by one recording or a heuristic; **low** when it is a judgment call (these are test candidates).

Rank by impact descending, then effort ascending, then confidence.
