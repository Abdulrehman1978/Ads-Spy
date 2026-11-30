"""AdsSpy analyzer: turn collected ads into competitor intelligence."""

import re
from collections import Counter
from datetime import date

STOPWORDS = {
    "the", "and", "for", "with", "your", "you", "our", "this", "that",
    "from", "are", "get", "now", "all", "can", "has", "have", "more",
    "just", "into", "over", "than", "then", "will", "shop", "buy",
    "click", "learn", "today", "new", "best", "free", "off", "out",
}


def _parse_date(value):
    """Parse 'YYYY-MM-DD' (or ISO datetime) into a date, or None."""
    if not value:
        return None
    try:
        return date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def ad_duration_days(ad, today=None):
    """How many days an ad ran (start -> stop, or start -> today). None if unknown."""
    start = _parse_date(ad.get("ad_delivery_start_time"))
    if start is None:
        return None
    end = _parse_date(ad.get("ad_delivery_stop_time")) or (today or date.today())
    return max(0, (end - start).days)


def is_active(ad):
    return not ad.get("ad_delivery_stop_time")


def top_advertisers(ads, n=10):
    """Pages ranked by number of ads collected."""
    counts = Counter(ad.get("page_name", "Unknown") for ad in ads)
    return [{"page_name": name, "ads": count}
            for name, count in counts.most_common(n)]


def longest_running(ads, today=None, n=10):
    """Ads ranked by days running — long-running usually means profitable."""
    ranked = []
    for ad in ads:
        days = ad_duration_days(ad, today=today)
        if days is not None:
            ranked.append({
                "id": ad.get("id", ""),
                "page_name": ad.get("page_name", "Unknown"),
                "days_running": days,
                "active": is_active(ad),
                "ad_snapshot_url": ad.get("ad_snapshot_url", ""),
            })
    ranked.sort(key=lambda item: item["days_running"], reverse=True)
    return ranked[:n]


def keyword_trends(ads, n=15):
    """Most common meaningful words across all ad copy."""
    counter = Counter()
    for ad in ads:
        bodies = ad.get("ad_creative_bodies") or []
        text = " ".join(bodies).lower()
        for word in re.findall(r"[a-z]{3,}", text):
            if word not in STOPWORDS:
                counter[word] += 1
    return [{"keyword": word, "count": count}
            for word, count in counter.most_common(n)]


def summarize(ads, today=None):
    """One-call report: totals, top advertisers, longest-running, keywords."""
    active = [ad for ad in ads if is_active(ad)]
    return {
        "total_ads": len(ads),
        "active_ads": len(active),
        "ended_ads": len(ads) - len(active),
        "advertisers": len({ad.get("page_name", "Unknown") for ad in ads}),
        "top_advertisers": top_advertisers(ads),
        "longest_running": longest_running(ads, today=today),
        "keyword_trends": keyword_trends(ads),
    }
