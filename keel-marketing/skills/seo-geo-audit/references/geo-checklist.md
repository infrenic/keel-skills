# GEO checklist: entity, schema and being cited

AI assistants that search the web tend to cite pages that rank, are easy to parse, and say something specific. They also cite third-party platforms heavily. This checklist covers both.

## Entity and schema

- [ ] One canonical company description (name, category, one line on what it does, for whom) used word-for-word on the home page, About page, LinkedIn, review sites and directories.
- [ ] `Organization` JSON-LD on the home page with `name`, `url`, `logo`, `description`, and `sameAs` links to LinkedIn, YouTube, X, GitHub, Crunchbase, Wikidata (whichever exist).
- [ ] `Product` or `SoftwareApplication` markup on product pages, with real pricing (`offers`) if pricing is public. Never mark up ratings that are not shown on the page or not genuine.
- [ ] `Article` or `BlogPosting` with `author` (a `Person` with a profile URL), `datePublished`, `dateModified`.
- [ ] `FAQPage` only on pages with real, visible questions and answers.
- [ ] `BreadcrumbList` on deep pages.
- [ ] Author pages for people who write: name, role, photo, short bio, links to their profiles.
- [ ] Markup validates in the Schema.org validator and Rich Results Test with no errors.

Minimal `Organization` example to adapt (replace every value):

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[TODO: legal or brand name]",
  "url": "https://[TODO: domain]",
  "logo": "https://[TODO: domain]/logo.png",
  "description": "[TODO: one-line description from company-context]",
  "sameAs": [
    "https://www.linkedin.com/company/[TODO]",
    "https://www.youtube.com/@[TODO]"
  ]
}
```

## Being cited: on-site

- [ ] Each priority buyer question has a page with a direct answer of 40 to 60 words right under a heading phrased as the question, followed by detail.
- [ ] Honest comparison pages ("Us vs X") and alternatives pages ("X alternatives") for the main competitors: factual tables, where the competitor is the better choice said plainly, a date on the page.
- [ ] At least one piece of original data or research a year: survey, benchmark, aggregated product data (with consent and anonymisation). Publish the method.
- [ ] Pricing, limits, integrations and specs in plain text, not only in images or behind a form.
- [ ] Glossary or definitions for the category's terms, if the company wants to own them.
- [ ] Visible "last updated" dates; stale pages refreshed or retired.
- [ ] Tables and lists for comparisons and steps; they are easy for both readers and models to lift.

## Being cited: off-site

Studies of AI-answer citations in 2025 and 2026 (Peec AI, Profound, Semrush, Ahrefs) consistently place Reddit, YouTube and LinkedIn among the most-cited domains, with LinkedIn reported as the top cited domain for professional and B2B queries in Profound's data. Other studies show citation sources vary a lot by assistant and industry, so check your own category in the baseline sample.

- [ ] **LinkedIn**: complete company page using the canonical description; founders and staff posting regularly on the category's questions (see `founder-brand`).
- [ ] **YouTube**: explainer and demo videos answering buyer questions, with accurate titles, descriptions and chapters; transcripts on.
- [ ] **Reddit**: brand mentioned in relevant threads by real users. The company may take part transparently (disclosed affiliation, helpful answers, within each subreddit's rules). Never seed fake posts or buy upvotes.
- [ ] **Review sites and directories** relevant to the category (G2, Capterra, Product Hunt, industry directories): complete, consistent profiles; ask real customers for reviews within each site's rules.
- [ ] **Press and partners**: mentions on sites the assistants already cite for the category (identified in the baseline).

## llms.txt

Optional, low priority. 2026 data (SE Ranking's ~300k-domain study, Ahrefs' May 2026 log analysis, Search Engine Land's 10-site test) shows no measurable citation effect. Keep an existing file; do not present a new one as a win.

## Measuring

- Rerun the same 10 to 20 buyer questions on the same assistants every 30 days; log mentioned / linked / absent and cited domains.
- With Ahrefs Brand Radar or a similar tool, track AI share of voice against the same competitors.
- In GA4, track sessions from AI referrers (for example chatgpt.com, perplexity.ai, gemini.google.com, claude.ai, copilot.microsoft.com).
