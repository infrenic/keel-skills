# Technical checklist

Mark each line Pass, Fail, or Not checked, with evidence (URL, screenshot, tool output). Severity guide: **High** blocks crawling, indexing or rendering of pages that matter; **Medium** weakens them; **Low** is hygiene.

## Crawl and index

- [ ] `robots.txt` exists, is reachable, and does not block important paths, CSS or JS. (High)
- [ ] `robots.txt` stance on AI crawlers (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended) is a deliberate choice, written down. Blocking search-oriented AI crawlers can remove the site from those assistants' answers. (Medium)
- [ ] XML sitemap exists, is referenced in robots.txt or submitted, lists only canonical 200-status URLs. (Medium)
- [ ] Indexed page count is close to the sitemap count; large gaps are explained (GSC page indexing report). (High if key pages are missing)
- [ ] No important page carries `noindex`, or a canonical pointing elsewhere by mistake. (High)
- [ ] No redirect chains over 1 hop on key pages; no redirect loops. (Medium)
- [ ] 4xx and 5xx errors on internal links are fixed or redirected. (Medium)
- [ ] One preferred host and protocol (https, www or non-www); others redirect with 301. (High)

## Rendering

- [ ] Main content and links are present in the server-rendered HTML, or render reliably for Google (URL Inspection "View crawled page"). Many AI crawlers do not run JavaScript, so content that only appears client-side may be invisible to them. (High for JS-heavy sites)
- [ ] Navigation uses real `<a href>` links, not click handlers. (Medium)

## Performance and mobile

- [ ] Core Web Vitals pass for the main templates (GSC report, or PageSpeed Insights field data). (Medium)
- [ ] Pages are usable on mobile: readable text, tap targets, no horizontal scroll. (Medium)
- [ ] Images are compressed, sized and lazy-loaded below the fold. (Low)

## Structure

- [ ] Each indexable page has a unique `<title>` and meta description. (Medium)
- [ ] One H1 per page, matching the page's main topic. (Low)
- [ ] Clean, readable URLs; no session IDs or tracking parameters in canonical URLs. (Low)
- [ ] `hreflang` is correct if the site serves several languages or countries. (High if multilingual)
- [ ] Faceted or filtered URLs do not create thousands of thin indexable pages. (Medium)
- [ ] Orphan pages (no internal links in) are linked or removed. (Medium)

## Security and trust

- [ ] HTTPS everywhere, valid certificate, no mixed content. (High)
- [ ] Contact, about, privacy and terms pages exist and are linked site-wide. (Low)

## Manual fallback (no SEO tool)

- `site:example.com` in Google for a rough index count and obvious junk pages.
- Fetch `/robots.txt` and `/sitemap.xml` directly.
- PageSpeed Insights and the Rich Results Test are free.
- A free crawler (for example Screaming Frog's free tier, up to its URL limit) covers titles, status codes and canonicals on small sites.
