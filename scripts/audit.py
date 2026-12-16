"""Read a JSON array from stdin. No network or persistent storage."""
import json
import sys
if __package__:
    from .audit_utm import audit_utm, TEMPLATE
else:
    from audit_utm import audit_utm, TEMPLATE


ON = "text_translation text_optimizations multi_photo_to_video".split()
OFF = ("image_background_gen image_animation image_uncrop image_brightness_and_contrast "
       "video_auto_crop video_filtering video_uncrop product_metadata_automation "
       "enhance_cta inline_comment hide_price site_extensions product_browsing").split()


def audit(item, index):
    goals = {
        "destination_spec.website.optimization.status": "OPT_OUT",
        "creative_sourcing_spec.destination_screenshot_spec.enroll_status": "OPT_OUT",
        "contextual_multi_ads.enroll_status": "OPT_OUT",
    }
    for key in ON + OFF:
        goals[f"degrees_of_freedom_spec.creative_features_spec.{key}.enroll_status"] = (
            "OPT_IN" if key in ON else "OPT_OUT")
    voice = item.get("has_voice")
    if voice is True:
        goals["degrees_of_freedom_spec.creative_features_spec.translate_voiceover.enroll_status"] = "OPT_IN"
    result = {"alias": item.get("alias", index), "utm": audit_utm(item), "matched": 0, "changes": [],
              "verify": ["Related media"]}
    if voice is None:
        result["verify"].append("has_voice")
    for path, target in goals.items():
        value = item
        for field in path.split("."):
            value = value.get(field) if isinstance(value, dict) else None
        if value == target:
            result["matched"] += 1
        elif value in ("OPT_IN", "OPT_OUT"):
            result["changes"].append({"path": path, "current": value, "target": target})
        else:
            result["verify"].append(path)
    return result


if __name__ == "__main__":
    rows = json.load(sys.stdin)
    if not isinstance(rows, list) or not all(isinstance(x, dict) for x in rows):
        sys.exit("Expected a JSON array of creative objects")
    print(json.dumps([audit(x, i) for i, x in enumerate(rows)], ensure_ascii=False, indent=2))
