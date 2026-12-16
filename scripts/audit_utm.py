"""Audit only. Never echo tracking values."""
from urllib.parse import parse_qs, urlsplit
import re

TEMPLATE = "utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_term={{adset.id}}&utm_content={{ad.id}}"


def audit_utm(item, template=TEMPLATE):
    if item.get("has_website") is False:
        return {"status": "not_applicable"}
    raw = item.get("url_tags")
    if item.get("has_website") is not True or not isinstance(raw, str):
        return {"status": "unknown"}
    expected = parse_qs(template, keep_blank_values=True)
    for url in item.get("landing_urls") or []:
        keys = parse_qs(urlsplit(url).query, keep_blank_values=True)
        overlap = sorted(set(keys) & set(expected))
        if overlap:
            return {"status": "link_conflict", "keys": overlap}
    if not raw.strip():
        return {"status": "missing", "missing": list(expected)}
    if (raw.startswith(("?", "http://", "https://")) or "#" in raw or
            re.search(r"\s|%(?![a-fA-F0-9]{2})", raw) or
            any("=" not in pair or pair.startswith("=") for pair in raw.split("&"))):
        return {"status": "invalid_format"}
    params = parse_qs(raw, keep_blank_values=True)
    missing = [k for k in expected if k not in params or params[k] == [""]]
    duplicates = [k for k in expected if len(params.get(k, [])) > 1]
    wrong = [k for k in expected if k not in missing + duplicates and params[k] != expected[k]]
    return {"status": "mismatch" if missing or duplicates or wrong else "matched",
            "missing": missing, "duplicates": duplicates, "wrong": wrong}
