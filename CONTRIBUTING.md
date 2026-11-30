# Contributing to AdsSpy

Thank you for helping advertisers research smarter. All contributions are welcome — especially analyzers and exporters.

## Good first contributions

- **New analyzers** in `adsspy/analyzer.py`: platform breakdowns, launch-frequency charts, copy-length stats, CTA detection.
- **Exporters:** CSV, Google Sheets, or Markdown niche reports from collected ads.
- **Sample datasets:** invented, realistic ad collections in `samples/` for other niches (fitness, beauty, SaaS...). Never commit real API tokens or personal data.
- **Client improvements:** retry/backoff, better pagination, new API fields — keep requests polite and documented.
- **Docs & translations:** clearer setup guides, translated READMEs.

## Rules

- **Official API only.** No scraping Facebook/Instagram pages, no evading access controls, no unofficial endpoints. AdsSpy uses Meta's Ad Library API and public transparency data.
- **No secrets, ever.** Tokens come from environment variables. Never commit tokens, `.env` files, or real collected datasets tied to identifiable individuals.
- **Respect Meta's terms.** Features must stay within the Platform Terms and Ad Library API terms — research and analysis of public ads, never targeting lists of people.
- **Core stays dependency-free.** The client uses `urllib`; heavier integrations belong in optional extras.
- **Every change needs a test.** Tests run offline on sample data: `python tests/test_adsspy.py` and `python demo.py` must pass.

## Pull Request checklist

1. Tests pass: `python tests/test_adsspy.py`
2. Demo runs: `python demo.py`
3. README updated if the API changed
4. PR title: `Add/Fix/Improve: short description`

## Questions?

Open a GitHub Issue labeled `question`. We reply in English.
