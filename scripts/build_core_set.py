from __future__ import annotations
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "manifest.json"
OUT_JSON = ROOT / "core-set.json"
OUT_CSV = ROOT / "core-set.csv"
CORE_NAMES = [
    "grinning face", "face with tears of joy", "rolling on the floor laughing",
    "thinking face", "smiling face with heart-eyes", "winking face", "smiling face with sunglasses",
    "waving hand", "thumbs up", "clapping hands", "folded hands", "raising hands",
    "woman", "man", "person walking", "technologist",
    "dog face", "cat face", "sun", "deciduous tree", "cherry blossom", "butterfly", "honeybee", "red heart",
    "pizza", "hamburger", "french fries", "birthday cake", "hot beverage", "banana", "red apple", "strawberry",
    "automobile", "airplane", "rocket", "house", "globe showing Americas", "beach with umbrella", "train", "bicycle",
    "soccer ball", "basketball", "trophy", "musical note", "guitar", "party popper",
    "mobile phone", "laptop", "camera", "light bulb", "open book", "key", "wrapped gift", "alarm clock",
    "fire", "check mark", "warning", "plus", "recycling symbol",
    "flag: United States", "flag: United Kingdom", "flag: Uzbekistan", "flag: Japan",
    "flag: Germany", "flag: France", "flag: India", "flag: Brazil",
]

source = json.loads(SOURCE.read_text(encoding="utf-8"))
by_name = {item["name"]: item for item in source["assets"]}
missing = [name for name in CORE_NAMES if name not in by_name]
if missing:
    raise SystemExit("Missing Unicode names: " + ", ".join(missing))
assets = []
for item in (by_name[name] for name in CORE_NAMES):
    entry = {key: item[key] for key in ("id", "emoji", "name", "category", "unicodeGroup", "subgroup", "unicodeVersion", "codepoints", "filename", "status", "assetAvailable", "revision")}
    assets.append(entry)

categories = []
seen = set()
for item in assets:
    category = item["category"]
    if category not in seen:
        seen.add(category)
        categories.append({"name": category, "count": sum(x["category"] == category for x in assets)})
core = {
    "schemaVersion": 1,
    "title": "Core Everyday Emoji Set",
    "selectionNote": "A curated starter assortment of familiar everyday emoji concepts. This is an editorial starter selection, not a usage-frequency ranking.",
    "sourceManifest": "manifest.json",
    "count": len(assets),
    "categories": categories,
    "artworkStatus": "planned",
    "assets": assets,
}
OUT_JSON.write_text(json.dumps(core, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
    fields = ["id", "emoji", "name", "category", "unicodeGroup", "subgroup", "unicodeVersion", "codepoints", "filename", "status", "assetAvailable", "revision"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for asset in assets:
        row = asset.copy()
        row["codepoints"] = " ".join(row["codepoints"])
        writer.writerow(row)
print(f"Created {len(assets)} common core entries in {len(categories)} categories")
for category in categories:
    print(f"{category['name']}: {category['count']}")

