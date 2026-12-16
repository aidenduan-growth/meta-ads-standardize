"""Offline audit and plan generator. No SDK, network, credentials or writes."""
import argparse
import json
from pathlib import Path
from collections import Counter
import audit_campaign
import audit_adset
import audit_ad
from audit_utm import audit_utm

DEFAULT = Path(__file__).resolve().parents[1] / "templates/default-settings.json"
NORMALIZE = {"campaign": audit_campaign.normalize, "adset": audit_adset.normalize,
             "ad": audit_ad.normalize}
GUARDED = set("name_ok objective budget_level budget_type budget_minor currency bid_strategy cost_cap roas_goal value_optimization ab_test special_ad_categories pixel_id event destination_type optimization_goal click_days view_days engaged_view_days attribution_model conversion_count start_time end_time page_id instagram_id partnership format standard_enhancements cv_transformation related_media_count".split())


def load(path):
    return json.loads(Path(path).read_text(encoding="utf8"))


def equal(a, b):
    if isinstance(a, list) and isinstance(b, list):
        return sorted(json.dumps(x, sort_keys=True) for x in a) == sorted(
            json.dumps(x, sort_keys=True) for x in b)
    return type(a) is type(b) and a == b


def index(snapshot):
    rows = {}
    for level, normalize in NORMALIZE.items():
        for obj in snapshot[level]:
            key = (level, obj["alias"])
            if not isinstance(key[1], str) or not key[1] or key in rows:
                raise ValueError("Missing or duplicate alias")
            rows[key] = normalize(obj)
    return rows


def active(rows, key):
    level, alias = key
    row = rows.get(key, {})
    if row.get("status") != "ACTIVE" or row.get("effective_status") != "ACTIVE":
        return False
    if level == "campaign":
        return row.get("objective") == "OUTCOME_SALES"
    if level == "adset" and row.get("in_schedule") is not True:
        return False
    return active(rows, ("campaign" if level == "adset" else "adset", row.get("parent")))


def audit(rows, policy):
    for key, row in rows.items():
        level, alias = key
        if not active(rows, key):
            if level == "campaign" and row.get("objective") != "OUTCOME_SALES":
                yield [level, alias, "objective", "review" if row.get("objective") else "unknown"]
            yield [level, alias, "*", "excluded"]
            continue
        for field, target in policy[level].items():
            val = row.get(field)
            if field in row.get("unsupported", []):
                state = "unsupported"
            elif field == "translate_voiceover" and row.get("has_voice") is not True:
                state = "not_applicable" if row.get("has_voice") is False else "unknown"
            elif field == "url_tags" and target:
                state = audit_utm(row, target)["status"]
            elif val is None:
                state = "unknown"
            elif target is None:
                state = "preserve"
            elif equal(val, target):
                state = "matched"
            else:
                state = "review" if field in GUARDED else "mismatch"
            yield [level, alias, field, state]


def plan(rows, policy, fields):
    result = []
    for level, alias, field, state in audit(rows, policy):
        if level + "." + field not in fields:
            continue
        if state not in ("mismatch", "missing"):
            continue
        row = rows[level, alias]
        adset = rows.get(("adset", row.get("parent")), {}) if level == "ad" else row
        if level != "campaign" and (adset.get("event") != "PURCHASE" or
                                    adset.get("destination_type") != "WEBSITE"):
            continue
        target = policy[level][field]
        if field == "url_tags":
            if not row.get("landing_urls") or row.get("links_complete") is not True:
                continue
            keys = {pair.split("=")[0] for pair in target.split("&")}
            from urllib.parse import unquote_plus
            extra = [pair for pair in row[field].split("&") if pair and
                     unquote_plus(pair.split("=")[0]) not in keys]
            target = "&".join([target] + extra)
        result.append(dict(level=level, alias=alias, field=field, before=row[field], after=target))
    return result


def reconcile(rows, changes, undo):
    for change in changes:
        k = (change["level"], change["alias"])
        val = rows.get(k, {}).get(change["field"])
        state = "conflict"
        if not active(rows, k):
            state = "inactive_or_missing"
        elif equal(val, change["after"]):
            state = "restore_candidate" if undo else "verified"
        elif equal(val, change["before"]):
            state = "already_restored" if undo else "unchanged"
        yield dict(change, result=state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["audit", "compare", "standardize", "verify", "rollback"])
    parser.add_argument("snapshot")
    parser.add_argument("--policy", default=DEFAULT)
    parser.add_argument("--other")
    parser.add_argument("--fields")
    parser.add_argument("--plan")
    args = parser.parse_args()
    rows = index(load(args.snapshot))
    policy = load(args.policy)
    base = load(DEFAULT)
    if set(policy) != set(base) or any(set(policy[k]) != set(base[k]) for k in base):
        parser.error("Copy the full policy and edit values only")
    if args.mode == "audit":
        items = list(audit(rows, policy))
        out = {"counts": Counter(i[-1] for i in items),
               "columns": ["level", "alias", "field", "status"], "items": items}
    elif args.mode == "compare":
        if not args.other:
            parser.error("--other is required")
        other = index(load(args.other))
        out = []
        for k in sorted(set(rows) | set(other)):
            if k not in rows or k not in other:
                out.append([*k, "left_only" if k in rows else "right_only"])
                continue
            if not active(rows, k) or not active(other, k):
                out.append([*k, "excluded"])
                continue
            for f in list(policy[k[0]]) + ["parent"]:
                if not equal(rows[k].get(f), other[k].get(f)):
                    out.append([*k, f])
    elif args.mode == "standardize":
        fields = set((args.fields or "").split(","))
        if not fields <= {k+"."+f for k in policy for f in policy[k]}:
            parser.error("Specify --fields level.field,level.field")
        out = list(plan(rows, policy, fields))
    else:
        if not args.plan:
            parser.error("--plan is required")
        out = list(reconcile(rows, load(args.plan), args.mode == "rollback"))
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
