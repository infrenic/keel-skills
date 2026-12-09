# Launch checklist

Each item: what to check, and how to verify it. Default severity if it fails is in brackets: [B] Blocker, [H] High, [M] Medium, [L] Low. Adjust severity to context and say why.

## 1. Security

### Secrets
- [B] No secrets in the repository or its history. Verify: run a secret scanner such as gitleaks or trufflehog over the full history, or ask the user to; search for `sk_live`, `-----BEGIN`, `AKIA`, `password=`, `.env` committed.
- [B] No server secrets in client bundles. Verify: inspect built JS for key prefixes; check which env vars are exposed to the browser (for example `NEXT_PUBLIC_`, `VITE_`, `REACT_APP_` prefixes) and that none is secret.
- [H] Production secrets live in the host's secret store, differ from staging, and have named owners. Any key ever exposed is rotated.
- [M] `.env.example` lists every required variable without real values.

### Authentication and sessions
- [B] Passwords hashed with a modern algorithm (bcrypt, scrypt, Argon2) or delegated to an auth provider.
- [B] Password reset tokens single-use and expiring; reset does not reveal whether an account exists.
- [H] Session cookies `HttpOnly`, `Secure`, `SameSite=Lax` or stricter; sessions invalidated on logout and password change.
- [H] Login, signup and reset endpoints rate-limited; email verification in place if email identity matters.
- [M] MFA available for admin accounts at least.

### Authorisation
- [B] Every API route and server action checks that the caller may access that specific record (no IDOR). Verify: pick three endpoints, request another user's resource ID with a test account.
- [B] Database row-level security enabled where the client talks to the database directly (for example Supabase RLS on every exposed table), with policies reviewed.
- [B] Admin routes and dashboards not reachable by normal users; no default admin credentials.

### Input and output
- [B] Server-side validation on every input (schema validation such as zod, pydantic); never trust client checks alone.
- [B] Parameterised queries or ORM; no string-built SQL with user input.
- [H] Output encoded; no unsanitised HTML rendering of user content (`dangerouslySetInnerHTML`, `v-html`, `|safe`).
- [H] File uploads: type and size limits, stored outside the web root or in object storage, never executed.
- [H] Server-side fetches of user-supplied URLs protected against SSRF.
- [M] Security headers: Content-Security-Policy, Strict-Transport-Security, X-Content-Type-Options, frame-ancestors / X-Frame-Options, Referrer-Policy. Verify with a header check on the live URL.
- [M] CORS allows only known origins for credentialed requests.

### Dependencies and supply chain
- [H] No known critical or high vulnerabilities with available fixes. Verify: `npm audit`, `pnpm audit`, `pip-audit`, `osv-scanner` or the host's dependency alerts.
- [M] Lockfile committed; CI installs from it.
- [M] Third-party scripts on the page are inventoried and loaded from trusted sources.
- [M] Third-party AI skills, plugins and MCP servers used in the build or ops were reviewed (see the `skill-security-review` skill in keel-foundation).

### Infrastructure
- [B] HTTPS everywhere with HTTP redirect; certificate auto-renews.
- [H] Production database not publicly reachable except through intended paths; least-privilege service accounts.
- [M] Debug modes, verbose error pages, source maps with secrets, and test endpoints disabled in production.

## 2. Payments (if applicable)
- [B] Webhook signatures verified; webhook handler idempotent (same event twice does not double-provision or double-refund).
- [B] Access granted from the confirmed payment event (webhook or server-side check), not from the client redirect.
- [B] Live keys only in production; test keys only in staging; restricted keys where the provider supports them.
- [H] Full lifecycle tested in test mode: trial, upgrade, downgrade, failed payment and retry, cancellation, refund, card expiry, 3-D Secure / SCA challenge.
- [H] Prices, currencies, taxes (VAT/GST/sales tax) and invoices correct for the regions served; tax registration questions referred to an accountant.
- [M] Customer can see invoices and manage or cancel their subscription themselves.
- [M] Dunning emails and failed-payment states designed.

## 3. Error monitoring and alerting
- [H] Error tracking installed on frontend and backend (for example Sentry, or the host's equivalent) with releases and source maps uploaded privately.
- [H] Alerts route to a person who will see them during launch (email, Slack, pager), with thresholds set.
- [H] Uptime check on the homepage, login and a health endpoint, from outside the host.
- [M] Structured logs retained long enough to investigate; no secrets or full card data in logs; personal data minimised.
- [M] Status page or a plan for communicating incidents.

## 4. Analytics
- [M] Analytics installed and verified to receive events in production (page views plus the key funnel: signup, activation event, purchase).
- [H] Analytics and marketing tags respect consent where required (no non-essential cookies before consent in the EU/UK).
- [M] Conversion events defined in the analytics tool with named owners; a launch dashboard exists.
- [L] UTM conventions agreed for launch links.

## 5. Performance
- [H] Core Web Vitals on key pages, mobile profile: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (Google's "good" thresholds). Verify with Lighthouse, PageSpeed Insights or a performance connector.
- [M] Images optimised and sized; fonts subset or limited; no render-blocking third-party scripts above the fold.
- [M] Database queries for main pages indexed; no N+1 on list pages.
- [M] Load expectation for launch day estimated (for example a launch-post spike) and the plan's limits checked: host function limits, database connections, email sending quotas, API rate limits.
- [L] Caching headers and CDN configured for static assets.

## 6. SEO basics
- [M] Unique `<title>` and meta description on each public page.
- [M] One `<h1>` per page; logical heading order.
- [M] `robots.txt` allows public pages and blocks app/admin; staging is `noindex` and not linked.
- [M] `sitemap.xml` generated and submitted in the search engine's webmaster console.
- [M] Canonical URLs set; one host (www or apex) redirects to the other.
- [L] Open Graph and social card tags with images on the home and launch pages.
- [L] Structured data where useful (Organization, Product, SoftwareApplication, FAQ).
- [M] Custom 404 page; no broken internal links.

## 7. Legal pages and consent
These are common baseline expectations, not legal advice. Have a qualified lawyer review for the jurisdictions served.
- [B] Privacy policy published and linked in footer and signup, describing what personal data is collected, why, the legal basis (for EU/UK), processors and sub-processors, retention, user rights and contact.
- [H] Terms of service published and accepted at signup (checkbox or clear notice, recorded with version and timestamp).
- [H] Cookie banner with real choice where non-essential cookies are used for EU/UK users (reject as easy as accept; no pre-ticked boxes); cookie policy lists cookies.
- [H] Marketing emails: opt-in where required, unsubscribe link, physical postal address (CAN-SPAM), and transactional versus marketing separated.
- [M] Data processing agreements in place with key processors (hosting, email, analytics, payments).
- [M] Account deletion and data export path exists and works.
- [M] Refund and cancellation policy published if selling to consumers.
- [M] Accessibility statement, if the market or customer base expects one.
- [L] Company legal name, registration details and contact on the site where the jurisdiction requires it.

## 8. Data, backups and recovery
- [B] Automated database backups enabled, with retention known; point-in-time recovery if the plan supports it.
- [B] A restore has been tested to a separate environment within the last 30 days, with time-to-restore recorded.
- [H] File and object storage backed up or versioned.
- [H] Destructive migrations reversible or preceded by a backup; migration run on a production-like copy first.
- [M] Recovery point and recovery time objectives stated (even informally: "lose at most 24 h of data, back within 4 h").

## 9. Release process and rollback
- [B] Rollback plan written: trigger conditions, who decides, exact steps (for example promote the previous deployment, toggle the feature flag off, run the down-migration), and expected time.
- [B] Rollback rehearsed at least once on staging or with a previous deploy.
- [H] CI runs tests, typecheck and build on the release commit; release commit tagged.
- [H] Feature flags or staged rollout for risky features; kill switch for new payment or email flows.
- [H] Launch-day owner and on-call person named; contact list for host, payments and email provider support.
- [M] Transactional email domain authenticated (SPF, DKIM, DMARC) and test emails land in the inbox at major providers.
- [M] Support channel ready: help address or chat, canned replies for likely questions, known-issues list.
- [L] Changelog or release notes drafted.
