# AdsSpy Setup — Getting Your Meta Ad Library API Token

AdsSpy works offline with sample data. To collect **real** ads you need a free access token from Meta. Meta's requirements can change — always check the official Ad Library API documentation before you start.

## What the API covers (important)

- **Ads of any type delivered in the EU/UK** during the past year
- **Political and social-issue ads worldwide** (kept for years)
- Commercial ads outside EU/UK are generally **not** returned by the API

If your market is outside EU/UK and not political/social, the public Ad Library **website** can still be browsed manually — but the API will not return those commercial ads. Plan your niche accordingly.

## Steps

1. **Confirm your identity.** Go to Facebook's identity confirmation page (`facebook.com/ID`) with a personal Facebook account. You will upload a government ID and confirm your country. Meta typically approves in **1–3 business days**. Until this is done, API calls return an identity error even with a valid token. Business accounts cannot call this API — use a personal account.

2. **Create a Meta for Developers account.** Register at `developers.facebook.com` with the same Facebook login and accept the Platform Policy.

3. **Create an app.** My Apps → Create App. A basic app type is enough for read-only Ad Library queries.

4. **Generate a token.** Open the Graph API Explorer, select your app, and generate a user access token. The default token is short-lived (about 1–2 hours); exchange it for a **long-lived token** (about 60 days) for anything that runs more than once.

5. **Store the token safely.** Never paste it into code or commit it to Git:

   ```bash
   export META_ACCESS_TOKEN="your-long-lived-token"
   ```

6. **Make a first call.**

   ```bash
   python -c "from adsspy import AdLibraryClient; ads = AdLibraryClient().search_ads('headphones', ['FR'], max_pages=1); print(len(ads), 'ads')"
   ```

## Rate limits & politeness

Meta does not publish an exact limit for this endpoint; guides commonly report roughly **200 calls/hour** for standard access. Keep `max_pages` small, cache results with `adsspy.store.save_ads`, and never hammer the API. AdsSpy sends the token in the `Authorization` header, never in URLs or logs.

## Terms

Use of the Ad Library API is governed by Meta's Platform Terms and the Ad Library API terms. AdsSpy is built for transparency research and competitor analysis of **public** ads. Do not use collected data to build targeting lists of individuals, and do not resell raw API data where Meta's terms prohibit it. When in doubt, read the terms — they are the contract.
