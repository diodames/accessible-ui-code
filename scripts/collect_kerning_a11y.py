#!/usr/bin/env python3
"""Collect accessibility candidates from Kerning's public digest, pool, and days.

Discovery only. This script never edits skill rules. Classification and skill
edits belong to the updating-accessible-ui-code skill and a human-reviewed PR.

    python3 scripts/collect_kerning_a11y.py --since 2026-12-18
    python3 scripts/collect_kerning_a11y.py --since-days 21 --mark-pending
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

ROOT = Path(__file__).resolve().parent.parent
UPDATES = ROOT / "updates"
LEDGER_PATH = UPDATES / "seen.json"
CANDIDATES_PATH = UPDATES / "candidates.json"

DIGEST_URLS = (
    "https://www.kerningdigest.com/api/digest",
    "https://raw.githubusercontent.com/diodames/Kerning/data/digest.json",
)
POOL_URL = "https://raw.githubusercontent.com/diodames/Kerning/data/pool.json"
DAYS_URL = "https://raw.githubusercontent.com/diodames/Kerning/data/days/index.json"

UA = "accessible-ui-code-kerning-collector/1.0 (+https://github.com/diodames/accessible-ui-code)"

# Title, URL, or source. Keep this tighter than bare "focus" / "keyboard".
# Use word boundaries around a11y so handles like a11yartificer do not match.
INCLUDE = re.compile(
    r"\ba11y\b|accessib|wcag|wai-aria|\baria\b|screen[ -]?readers?|"
    r"voiceover|\bnvda\b|talkback|assistive|en 301.?549|section 508|"
    r"\bcaptions?\b|craptions|audio description|"
    r"focus-visible|focus ring|focus trap|:focus-visible|"
    r"lang(?:</code>)?\s+attribute|text-scale|accessible name|accname|"
    r"24a11y\.com|webaim\.org|adrianroselli\.com|tpgi\.com|"
    r"tetralogical\.com|a11yproject\.com",
    re.I,
)

# Extra terms that are useful only with another a11y hint, or on known a11y hosts.
WEAK = re.compile(r"\bkeyboard\b|\bcontrast\b|\bcaption", re.I)

FALSE_POSITIVES = (
    re.compile(r"non-contrast", re.I),
    re.compile(r"inaccessibility of the", re.I),
    re.compile(r"schwarzschild", re.I),
    re.compile(r"accessibility sensors", re.I),
    re.compile(r"sees color through its screen", re.I),
    re.compile(r"\bnvidia\b|\bnvda auditor\b|\bnvda\b.*\b(stock|shares|auditor|earnings)\b", re.I),
)

TRACKING_KEYS = {
    "ref",
    "source",
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
}

AGGREGATOR_HOSTS = {"sidebar.io"}


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def canonical_url(url: str | None) -> str:
    if not url:
        return ""
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    query = [
        (key, val)
        for key, val in parse_qsl(parsed.query, keep_blank_values=True)
        if key.lower() not in TRACKING_KEYS and not key.lower().startswith("utm_")
    ]
    path = parsed.path.rstrip("/")
    scheme = parsed.scheme or "https"
    netloc = host
    if parsed.port:
        netloc = f"{host}:{parsed.port}"
    return urlunparse((scheme, netloc, path, "", urlencode(query), ""))


def strip_tags(value: str) -> str:
    return re.sub(r"<[^>]+>", "", value)


def haystack(item: dict) -> str:
    # Do not include discussion/hn URLs: Bluesky handles can contain "a11y"
    # without the story itself being about accessibility.
    parts = [
        strip_tags(str(item.get("title") or "")),
        str(item.get("url") or ""),
        str(item.get("source") or ""),
    ]
    sources = item.get("sources") or []
    if isinstance(sources, list):
        parts.extend(str(source) for source in sources)
    return " ".join(parts)


def is_false_positive(text: str) -> bool:
    return any(pattern.search(text) for pattern in FALSE_POSITIVES)


def is_a11y_candidate(item: dict) -> bool:
    text = haystack(item)
    if is_false_positive(text):
        return False
    if INCLUDE.search(text):
        return True
    url = (item.get("url") or "").lower()
    if "htmhell.dev" in url and WEAK.search(text):
        return True
    return False


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"{url} did not return a JSON object")
    return payload


def fetch_digest() -> tuple[dict, str]:
    errors = []
    for url in DIGEST_URLS:
        try:
            return fetch_json(url), url
        except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"{url}: {exc}")
    raise RuntimeError("Could not fetch Kerning digest:\n" + "\n".join(errors))


def load_ledger(path: Path) -> dict:
    if not path.exists():
        return {"updated_at": None, "items": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    data.setdefault("items", {})
    return data


def source_label(item: dict) -> str:
    sources = item.get("sources")
    if isinstance(sources, list) and sources:
        return ", ".join(str(source) for source in sources)
    if item.get("source"):
        return str(item["source"])
    return ""


def first_seen_for(item: dict, fallback: str | None) -> str | None:
    if item.get("first_seen"):
        return str(item["first_seen"])
    created = item.get("created_at_i")
    if isinstance(created, (int, float)) and created > 0:
        return datetime.fromtimestamp(created, tz=timezone.utc).isoformat()
    return fallback


def add_item(bucket: dict, item: dict, *, origin: str, ranked: bool, first_seen: str | None) -> None:
    url = item.get("url") or ""
    key = canonical_url(url)
    if not key:
        return
    existing = bucket.get(key)
    record = {
        "title": item.get("title") or "",
        "url": url,
        "canonical_url": key,
        "source": source_label(item),
        "first_seen": first_seen,
        "in_ranked_edition": ranked,
        "origins": [origin],
    }
    if existing is None:
        bucket[key] = record
        return
    existing["in_ranked_edition"] = existing["in_ranked_edition"] or ranked
    if origin not in existing["origins"]:
        existing["origins"].append(origin)
    if not existing.get("first_seen") and first_seen:
        existing["first_seen"] = first_seen
    if (not existing.get("title")) and record["title"]:
        existing["title"] = record["title"]
    # Prefer the original article over an aggregator wrapper with the same title.
    existing_host = urlparse(existing["canonical_url"]).hostname or ""
    new_host = urlparse(key).hostname or ""
    if existing_host in AGGREGATOR_HOSTS and new_host not in AGGREGATOR_HOSTS:
        record["in_ranked_edition"] = existing["in_ranked_edition"]
        record["origins"] = existing["origins"]
        record["first_seen"] = existing.get("first_seen") or first_seen
        bucket[key] = record
        del bucket[existing["canonical_url"]]


def collect_digest(digest: dict, bucket: dict) -> None:
    generated = digest.get("generated_at")
    for cadence, block in (digest.get("cadences") or {}).items():
        if not isinstance(block, dict):
            continue
        for item in block.get("items") or []:
            if is_a11y_candidate(item):
                add_item(
                    bucket,
                    item,
                    origin=f"digest:{cadence}:items",
                    ranked=True,
                    first_seen=first_seen_for(item, generated),
                )
        for item in block.get("candidates") or []:
            if is_a11y_candidate(item):
                add_item(
                    bucket,
                    item,
                    origin=f"digest:{cadence}:candidates",
                    ranked=False,
                    first_seen=first_seen_for(item, generated),
                )
    for item in digest.get("items") or []:
        if is_a11y_candidate(item):
            add_item(
                bucket,
                item,
                origin="digest:items",
                ranked=True,
                first_seen=first_seen_for(item, generated),
            )


def collect_pool(pool: dict, bucket: dict, since: datetime | None) -> None:
    for item in (pool.get("items") or {}).values():
        if not isinstance(item, dict) or not is_a11y_candidate(item):
            continue
        seen = parse_iso(item.get("first_seen"))
        if since and seen and seen < since:
            continue
        add_item(
            bucket,
            item,
            origin="pool",
            ranked=False,
            first_seen=item.get("first_seen"),
        )


def collect_days(days: dict, bucket: dict, since: datetime | None) -> None:
    since_day = since.date().isoformat() if since else None
    for day, block in (days.get("days") or {}).items():
        if since_day and day < since_day:
            continue
        for item in (block or {}).get("items") or []:
            if is_a11y_candidate(item):
                add_item(
                    bucket,
                    item,
                    origin=f"days:{day}",
                    ranked=True,
                    first_seen=first_seen_for(item, f"{day}T00:00:00+00:00"),
                )


def drop_aggregators(bucket: dict) -> None:
    titles = {}
    for record in bucket.values():
        title = (record.get("title") or "").strip().lower()
        host = urlparse(record["canonical_url"]).hostname or ""
        titles.setdefault(title, []).append(host)
    drop = []
    for key, record in bucket.items():
        host = urlparse(key).hostname or ""
        title = (record.get("title") or "").strip().lower()
        if host in AGGREGATOR_HOSTS and any(other not in AGGREGATOR_HOSTS for other in titles.get(title, [])):
            drop.append(key)
    for key in drop:
        del bucket[key]


def parse_since(args: argparse.Namespace) -> datetime | None:
    if args.since:
        parsed = parse_iso(args.since if "T" in args.since else f"{args.since}T00:00:00+00:00")
        if parsed is None:
            raise SystemExit(f"Invalid --since date: {args.since}")
        return parsed
    if args.since_days is not None:
        return utc_now() - timedelta(days=args.since_days)
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", help="ISO date; pool/days items older than this are skipped")
    parser.add_argument("--since-days", type=int, help="Look back this many days for pool/days")
    parser.add_argument(
        "--mark-pending",
        action="store_true",
        help="Add unseen candidates to the ledger as pending",
    )
    parser.add_argument(
        "--include-seen",
        action="store_true",
        help="Keep candidates already present in the ledger",
    )
    parser.add_argument("--ledger", default=str(LEDGER_PATH))
    parser.add_argument("--out", default=str(CANDIDATES_PATH))
    args = parser.parse_args()

    since = parse_since(args)
    digest, digest_url = fetch_digest()
    pool = fetch_json(POOL_URL)
    days = fetch_json(DAYS_URL)

    bucket: dict[str, dict] = {}
    collect_digest(digest, bucket)
    collect_pool(pool, bucket, since)
    collect_days(days, bucket, since)
    drop_aggregators(bucket)

    ledger_path = Path(args.ledger)
    ledger = load_ledger(ledger_path)
    seen = ledger.get("items") or {}

    candidates = []
    for record in bucket.values():
        key = record["canonical_url"]
        if not args.include_seen and key in seen:
            continue
        candidates.append(record)
    candidates.sort(key=lambda row: (row.get("first_seen") or "", row.get("title") or ""))

    UPDATES.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": utc_now().isoformat(),
        "since": since.isoformat() if since else None,
        "sources": {
            "digest": digest_url,
            "digest_generated_at": digest.get("generated_at"),
            "pool": POOL_URL,
            "pool_updated_at": pool.get("updated_at"),
            "days": DAYS_URL,
            "days_updated_at": days.get("updated_at"),
        },
        "count": len(candidates),
        "items": candidates,
    }
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if args.mark_pending:
        now = utc_now().isoformat()
        items = ledger.setdefault("items", {})
        added = 0
        for record in candidates:
            key = record["canonical_url"]
            if key in items:
                continue
            items[key] = {
                "url": record["url"],
                "title": record["title"],
                "first_seen": record.get("first_seen") or now,
                "decision": "pending",
                "reason": "Collected from Kerning; awaiting classification",
            }
            added += 1
        if added:
            ledger["updated_at"] = now
            ledger_path.parent.mkdir(parents=True, exist_ok=True)
            ledger_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Wrote {len(candidates)} candidates to {out_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
