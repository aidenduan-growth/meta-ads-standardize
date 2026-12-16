def normalize(obj):
    row = dict(obj)
    promoted = obj.get("promoted_object") or {}
    for key, dst in (("pixel_id", "pixel_id"), ("custom_event_type", "event")):
        if key in promoted:
            row[dst] = promoted[key]
    t = obj.get("targeting") or {}
    geo = t.get("geo_locations") or {}
    for key in ("countries", "regions", "cities"):
        if key in geo:
            row[key] = geo[key]
    for key in ("age_min", "age_max", "locales", "genders", "custom_audiences"):
        if key in t:
            row[key] = t[key]
    if "excluded_geo_locations" in t:
        row["excluded_geo"] = t["excluded_geo_locations"]
    auto = t.get("targeting_automation") or {}
    for src, key, dst in ((auto, "advantage_audience", "advantage_audience"),
                          (auto.get("individual_setting") or {}, "geo", "geo_expansion")):
        if key in src:
            row[dst] = {1: True, 0: False}.get(src[key])
    if "device_platforms" in t:
        row["devices"] = t["device_platforms"]
    if any(t[k] for k in t if k.endswith(("_positions", "_platforms"))):
        row["automatic_placements"] = False
    elif obj.get("targeting_complete") is True and t:
        row["automatic_placements"] = True
    keys = {"CLICK_THROUGH": "click_days", "VIEW_THROUGH": "view_days",
            "ENGAGED_VIDEO_VIEW": "engaged_view_days"}
    for spec in obj.get("attribution_spec") or []:
        if spec.get("event_type") in keys:
            row[keys[spec["event_type"]]] = spec.get("window_days")
    return row
