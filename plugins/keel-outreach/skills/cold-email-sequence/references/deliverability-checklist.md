# Deliverability and compliance checklist

Run this before writing copy and again before loading a campaign. Mark each item **pass**, **fail** or **unknown**. Any **fail** in sections A to C blocks the launch until fixed. Rules change; re-check the linked primary sources before relying on a number.

## A. Domains and mailboxes

- [ ] Cold email does **not** go from the primary company domain. Use separate sending domains that look related (for example `getacme.com` or `acmehq.com` for `acme.com`) and redirect them to the main site.
- [ ] Each sending domain has its own mailboxes on a reputable provider (Google Workspace or Microsoft 365), with a real person's name.
- [ ] Domains are at least a few weeks old and have been warmed before full volume.
- [ ] No personal Gmail or Outlook accounts are used for cold outreach.
- [ ] A custom tracking domain is set if link or open tracking is on (shared tracking domains hurt reputation). Consider turning open tracking off: Apple Mail Privacy Protection makes open rates unreliable anyway.

## B. Authentication (check with a DNS lookup or the provider's admin console)

- [ ] **SPF** record exists for each sending domain and includes the mail provider and the sequencer if it sends directly. Only one SPF record per domain.
- [ ] **DKIM** signing is on for each domain, with the key published in DNS.
- [ ] **DMARC** record exists (`_dmarc.<domain>`), at least `p=none` with a reporting address, and the From domain aligns with SPF or DKIM.
- [ ] Reverse DNS and TLS are handled by the provider (true for Google Workspace and Microsoft 365).

Why: Google and Yahoo require SPF, DKIM and DMARC for bulk senders (over 5,000 messages a day to their users), and Microsoft has required the same for senders over 5,000 a day to Outlook.com addresses since 5 May 2025. Small senders fall under these thresholds, but meeting them anyway protects inbox placement.

- Google: <https://support.google.com/a/answer/81126>
- Yahoo: <https://senders.yahooinc.com/best-practices/>
- Microsoft: <https://techcommunity.microsoft.com/blog/exchange/strengthening-email-ecosystem-outlooks-new-requirements-for-high-volume-senders/4399730>

## C. Unsubscribe

- [ ] Every email has a visible, easy opt-out (a link, or a clear "reply 'no'" line plus a link).
- [ ] The sequencer sets `List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` headers (RFC 8058 one-click unsubscribe). Gmail and Yahoo require this of bulk senders and ask that unsubscribes are honoured within 2 days. Microsoft expects a visible unsubscribe link.
- [ ] Opt-outs sync to a single suppression list used by every sending tool and the CRM.
- [ ] Anyone who replies "stop", "remove me", "unsubscribe" or similar is suppressed immediately, even without clicking the link.

## D. Warmup and volume

- [ ] New domains start at about **5 to 10 emails a day** and ramp over **4 to 6 weeks** (Instantly 2026 benchmark guidance: <https://instantly.ai/cold-email-benchmark-report-2026>).
- [ ] Warmup keeps running in the background after launch if the sequencer offers it.
- [ ] Daily cap per mailbox is set. A common practitioner convention is **about 30 cold emails per mailbox per day** at most, spread across 2 to 3 mailboxes per domain. This is convention, not a published rule; lower is safer.
- [ ] Sending windows are business hours in the recipient's time zone, with random gaps between sends.
- [ ] Volume grows only while the metrics in section E stay healthy.

## E. Thresholds to monitor (pause if breached)

| Metric | Target | Pause and investigate if | Source |
|---|---|---|---|
| Bounce rate | under 2% | over 2% on any campaign | Instantly 2026 benchmark |
| Spam complaint rate (Gmail Postmaster Tools) | under 0.1% | approaching 0.3% | Google sender guidelines |
| Unsubscribe rate | low and stable | sudden jump after a copy change | Watch the trend |
| Reply rate | see benchmarks in SKILL.md | under 1% after 200+ sends | Rework list or angle |

- [ ] Google Postmaster Tools is set up for each sending domain.
- [ ] Emails are verified before upload; `invalid` and `unknown` addresses are removed and catch-all addresses are limited.

## F. Content hygiene

- [ ] Plain text, no attachments, at most one link (none in step 1 is better).
- [ ] No URL shorteners, no image-only emails, no misleading subject lines or fake "Re:" threads.
- [ ] Spintax or AI variation produces natural text; read every variant.
- [ ] Rendered tokens checked on real rows: nothing empty, wrong or oddly capitalised.

## G. Legal compliance

Not legal advice. When in doubt, especially for EU countries, ask a lawyer.

**United States: CAN-SPAM** (FTC guide: <https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business>)

- [ ] Accurate From, To, Reply-To and routing information.
- [ ] Subject line is not deceptive.
- [ ] The message is identifiable as a commercial message.
- [ ] A valid physical postal address of the sender is included.
- [ ] A clear opt-out that works for at least 30 days after sending, honoured within 10 business days (sooner is better and is what mailbox providers expect).
- [ ] You stay responsible even if an agency or tool sends for you. Penalties can reach $53,088 per violating email (FTC figure; it is adjusted for inflation, so check the current value).

**United Kingdom: PECR and UK GDPR** (ICO: <https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/>)

- [ ] Recipients are corporate subscribers (companies, LLPs, public bodies). PECR's marketing-email consent rule does not apply to them.
- [ ] Sole traders and some partnerships are excluded unless they gave consent.
- [ ] UK GDPR applies to named employees' data: a legitimate interests assessment is documented, data is limited to business contact details, and the privacy notice explains the processing.
- [ ] Every email identifies the sender and offers a simple opt-out.
- [ ] A "do not email" suppression list is kept and checked.

**European Union: GDPR and national e-privacy rules**

- [ ] Lawful basis recorded per contact (usually legitimate interests, with an assessment).
- [ ] Data source recorded and disclosed when asked; data subject requests (access, erasure) can be answered.
- [ ] Countries with stricter rules on unsolicited B2B email (notably Germany) reviewed with local advice before sending.

## H. Platform rules

- [ ] The sequencer's own acceptable-use policy allows the campaign.
- [ ] No LinkedIn automation is used alongside the sequence; LinkedIn's User Agreement prohibits it. LinkedIn touches are drafted by Claude and sent by a person (see `linkedin-outreach`).
