def normalize(obj):
    row = dict(obj)
    c = obj.get("creative") or {}
    for k in ("url_tags", "related_media_count"):
        if k in c:
            row[k] = c[k]
    story = c.get("object_story_spec") or {}
    for k, dst in (("page_id", "page_id"), ("instagram_user_id", "instagram_id")):
        if k in story:
            row[dst] = story[k]
    features = (c.get("degrees_of_freedom_spec") or {}).get("creative_features_spec") or {}
    status = {"OPT_IN": True, "OPT_OUT": False}
    for k, v in features.items():
        if isinstance(v, dict) and "enroll_status" in v and k not in row:
            row[k] = status.get(v["enroll_status"])
    for key, path in {
        "website_optimization": "destination_spec.website.optimization.status",
        "destination_screenshot": "creative_sourcing_spec.destination_screenshot_spec.enroll_status",
        "contextual_multi_ads": "contextual_multi_ads.enroll_status"
    }.items():
        value = c
        for part in path.split("."):
            value = value.get(part) if isinstance(value, dict) else None
        if value is not None:
            row[key] = status.get(value)
    return row
