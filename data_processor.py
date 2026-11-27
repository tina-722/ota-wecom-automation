from collections import defaultdict

def group_issues(payload):
    groups = defaultdict(list)
    for item in payload["items"]:
        if item["status"] == "open":
            groups[item["owner"]].append(item)
    return dict(groups)

def format_alert(groups):
    lines = [f"OTA quality alert: {sum(map(len, groups.values()))} open issues"]
    for owner, items in sorted(groups.items()):
        lines.append(f"{owner}: {len(items)}")
        for item in items:
            lines.append(f"- {item['product_id']} | {item['product_name']} | {item['issue']}")
    return "\n".join(lines)
