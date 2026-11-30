# AdsSpy Business Plan (Open-Core)

> Honest note: this is a plan, not a promise. Most open-source projects never earn significant money. AdsSpy's advantage is a proven market — advertisers already pay for ad-intelligence tools — and an official, free data source. Its constraint is equally clear: API coverage is EU/UK (all ads) + political/social ads worldwide. Treat every number below as a hypothesis to test.

## The problem (who pays, and why)

Media buyers guess what competitors run. Guessing wastes budget on untested angles while rivals quietly scale winners for months. Meta's Ad Library makes competitor ads public, but browsing it by hand does not scale. AdsSpy automates collection and surfaces the signals that matter: who advertises most, which ads run longest, which messages trend.

## Target customers (in order)

1. **Media buyers & performance marketers** in EU/UK markets researching niches before spending.
2. **Agencies** running competitor research for many clients (saved niches, shared reports).
3. **E-commerce / dropshipping sellers** validating products by watching rival ads.
4. **Political campaigns, parties & researchers** — the API's global political/social coverage fits them perfectly.
5. **Brands** monitoring how competitors position against them.

## What is free vs. paid

**Free forever (MIT, this repo):**
- Ad Library API client (official endpoint, token via environment)
- Analyzer: top advertisers, longest-running ads, keyword trends
- JSON storage, demo, samples, setup guide

**Paid (future, hosted):**
- **Hosted collection:** scheduled searches with growing history (history is the moat)
- **New-ad alerts:** "Competitor X launched 4 new ads this week"
- **Dashboards:** niche reports, advertiser timelines, creative galleries
- **AI summaries:** winning angles explained in plain language
- **Team features:** shared niches, exports, API access

## Pricing ideas to test

- **Solo:** $19/month — hosted collection for a few niches, alerts
- **Pro:** $49/month — more niches, dashboards, AI summaries
- **Agency:** $149+/month — many clients, shared reports, API

Anchor: one avoided failed campaign test can cost more than a year of AdsSpy.

## Go-to-market (first 90 days)

1. Publish on GitHub with the offline demo: 10 sample ads → instant niche report. Zero setup to see value.
2. Publish honest niche teardowns (EU markets): "30 days of ads in [niche]: who ran longest, what angles repeated." Data people can verify in the public Ad Library.
3. Offer free competitor reports to 10 media buyers/agencies; convert those who ask for weekly updates.
4. Build new-ad alerts before dashboards — alerts create habit; dashboards get checked once.
5. Partner with marketing freelancers who resell research to clients.

## Risks (honest)

- **Coverage limits:** commercial ads outside EU/UK are not in the API. Mitigation: focus EU/UK + political/social markets first; be transparent in marketing; never promise worldwide commercial coverage.
- **Identity verification friction:** every API user must confirm identity with Meta (1–3 business days). Mitigation: hosted tier uses compliant, properly authorized access per Meta's terms; guide users through setup.
- **Meta can change the API:** fields, limits, and terms evolve. Mitigation: thin client, versioned endpoint, fast updates; history already collected stays valuable.
- **Terms compliance:** Meta's terms restrict certain uses (e.g., targeting individuals, reselling raw data). Mitigation: design features around research/analysis, review terms before launching paid features, get legal advice before scaling.
- **Competition:** established ad-spy tools exist. Mitigation: open-source core, transparent pricing, EU/UK + political depth, history and alerts as the differentiator.

## Success metrics

- Niches tracked and ads collected per week (hosted tier)
- Alerts sent and opened (the headline metric)
- Reports generated per customer per month
- Pilot → paid conversion and retention
- GitHub stars (signal, not revenue)
