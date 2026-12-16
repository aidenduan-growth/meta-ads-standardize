def normalize(obj):
    row = dict(obj)
    if obj.get("daily_budget") or obj.get("lifetime_budget"):
        key = "daily_budget" if obj.get("daily_budget") else "lifetime_budget"
        row.update(budget_level="campaign", budget_type=key.split("_")[0],
                   budget_minor=int(obj[key]))
    return row
