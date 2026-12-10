from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "emoji-test-18.0.txt"
OUT_JSON = ROOT / "manifest.json"
OUT_CSV = ROOT / "emoji-inventory.csv"
GROUP_MAP = {
    "Smileys & Emotion": "Smileys",
    "People & Body": "People",
    "Animals & Nature": "Animals & Nature",
    "Food & Drink": "Food & Drink",
    "Travel & Places": "Travel & Places",
    "Activities": "Activities",
    "Objects": "Objects",
    "Symbols": "Symbols",
    "Flags": "Flags",
}

def slug(text: str) -> str:
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "emoji"

assets = []
group = subgroup = ""
for line in SOURCE.read_text(encoding="utf-8").splitlines():
    if line.startswith("# group: "):
        group = line.removeprefix("# group: ").strip()
        continue
    if line.startswith("# subgroup: "):
        subgroup = line.removeprefix("# subgroup: ").strip()
        continue
    if not line or line.startswith("#") or ";" not in line:
        continue
    code_text, rhs = line.split(";", 1)
    status, _, detail = rhs.partition("#")
    if status.strip() != "fully-qualified":
        continue
    fields = detail.strip().split(maxsplit=2)
    if len(fields) < 3:
        continue
    glyph, emoji_version, name = fields
    cps = [f"{int(cp, 16):X}" for cp in code_text.split()]
    cp_key = "-".join(cp.lower() for cp in cps)
    assets.append({
        "id": f"u18-{cp_key}", "emoji": glyph, "name": name,
        "category": GROUP_MAP.get(group, group), "unicodeGroup": group,
        "subgroup": subgroup, "unicodeVersion": emoji_version,
        "codepoints": cps, "filename": f"{slug(name)}--{cp_key}.png",
        "status": "planned", "assetAvailable": False, "revision": 0,
    })

inventory = {
    "schemaVersion": 1,
    "dataset": "Unicode Emoji 18.0 fully-qualified repertoire",
    "source": "https://www.unicode.org/Public/18.0.0/emoji/emoji-test.txt",
    "sourceFile": "data/emoji-test-18.0.txt",
    "sourceLicense": "Unicode License v3",
    "generatedBy": "scripts/build_inventory.py",
    "assetNote": "This is a character and name inventory. It does not include emoji artwork. Create and review original PNGs before setting assetAvailable to true.",
    "count": len(assets),
    "categories": [{"id": slug(name), "name": name} for name in GROUP_MAP.values()],
    "assets": assets,
}
OUT_JSON.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "emoji", "name", "category", "unicodeGroup", "subgroup", "unicodeVersion", "codepoints", "filename", "status", "assetAvailable", "revision"])
    writer.writeheader()
    for asset in assets:
        row = asset.copy()
        row["codepoints"] = " ".join(row["codepoints"])
        writer.writerow(row)
print(f"Created {len(assets)} fully-qualified emoji entries")

