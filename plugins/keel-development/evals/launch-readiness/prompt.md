---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill, Write]
---

Are we ready to launch? Brightlane (accounts-payable automation SaaS) opens self-serve signups for our paid **Brightlane Pro** plan on 15 December 2026, to companies in the US and UK. Stack: Next.js on Vercel, Supabase Postgres, Stripe for subscriptions, Sentry. I'm the decision owner (Jonas Reed, CTO). I need a go/no-go by tomorrow. Here's what I've gathered:

1. From `.env.production` (Vercel):
   ```
   NEXT_PUBLIC_SUPABASE_URL=https://abcd.supabase.example.com
   NEXT_PUBLIC_STRIPE_SECRET_KEY=sk_live_51FAKEexampleKEY9x2Lq
   STRIPE_WEBHOOK_SECRET=whsec_FAKEexample
   ```
2. `app/api/stripe/webhook/route.ts`:
   ```ts
   export async function POST(req: Request) {
     const event = JSON.parse(await req.text());
     if (event.type === "checkout.session.completed") await grantPro(event.data.object.customer);
     return new Response("ok");
   }
   ```
3. `app/billing/success/page.tsx` calls `grantPro(searchParams.customer)` on page load, "so users get access instantly even if the webhook is slow".
4. Supabase daily backups are on. We have never tried restoring one.
5. Sentry is installed on frontend and backend. Alerts go to alerts@brightlane.example.com, which nobody monitors yet.
6. Privacy policy: "Our lawyer approved it last year, trust me, it's fine." I don't have a link handy.
7. Google Analytics 4 loads on every page immediately; there is no cookie banner.
8. Rollback plan: "We'd just redeploy."
9. Lighthouse mobile on the pricing page: LCP 2.1 s, CLS 0.03.

Write the report.
