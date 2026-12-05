import json
from pathlib import Path

badges_dir = Path(".github/badges")
badges_dir.mkdir(parents=True, exist_ok=True)

aws_badge = {
    "schemaVersion": 1,
    "label": "AWS Cloud Practitioner",
    "message": "Certified 2026 ✓",
    "color": "10B981",
}

with open(badges_dir / "aws.json", "w", encoding="utf-8") as f:
    json.dump(aws_badge, f, indent=2)

contrib_badge = {
    "schemaVersion": 1,
    "label": "Focus Track",
    "message": "Data Analytics • ML • Power BI",
    "color": "0EA5E9",
}

with open(badges_dir / "contributions.json", "w", encoding="utf-8") as f:
    json.dump(contrib_badge, f, indent=2)

print("Data Science & Certification Badges Updated Successfully")
