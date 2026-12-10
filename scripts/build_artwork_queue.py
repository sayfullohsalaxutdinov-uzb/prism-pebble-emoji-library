from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
style = (
    "Original premium 3D emoji artwork in a coherent Black & Gold family, "
    "informed by the supplied technology icon-pack reference without copying it. "
    "Friendly rounded form, graphite/charcoal main material with restrained champagne-gold accents, "
    "soft upper-left studio key light, subtle lower-right contact shadow, polished restrained highlights. "
    "Centered isolated subject, square 1200x1200 composition, transparent background, PNG RGBA. "
    "No tile, card, text, logo, watermark, or scene. Preserve recognizable emoji identity and any colors "
    "essential to its meaning. Original design only; do not imitate a vendor's existing emoji artwork."
)

def subject_notes(asset: dict) -> str:
    cps = asset["codepoints"]
    name = asset["name"]
    category = asset["category"]
    notes = f"Depict exactly this Unicode emoji concept: {name} ({asset['emoji']}); category: {category}; code points: {' '.join(cps)}."
    if category == "Flags":
        notes += " Reproduce the named national flag's real colors, layout, and proportions accurately; do not recolor the flag black and gold. Render it as a clean, softly dimensional fabric or enamel flag, with gold limited to subtle trim/highlights."
    elif "skin tone" in name:
        notes += " Keep the specified skin tone clearly accurate and respectful; do not substitute another tone."
    elif "family" in name or "couple" in name or "kiss" in name or "people holding hands" in name:
        notes += " Preserve the exact people count, adult/child roles, sequence, and any specified skin tones; keep every figure readable."
    elif category == "Symbols":
        notes += " Preserve the exact symbol silhouette and conventional meaning; gold may define the symbol while the dark material adds depth."
    else:
        notes += " Keep defining color cues and silhouette faithful enough to identify instantly at small icon size; use charcoal/gold materials as coordinated accents, not at the expense of meaning."
    return notes

queue = {
    "schemaVersion": 1,
    "sourceManifest": "manifest.json",
    "artDirection": "ART-DIRECTION.md",
    "count": len(manifest["assets"]),
    "sharedStylePrompt": style,
    "statusSummary": {"not-generated": len(manifest["assets"]), "generated": 0, "reviewed": 0},
    "assets": [
        {
            "id": asset["id"],
            "filename": f"png/{asset['filename']}",
            "emoji": asset["emoji"],
            "name": asset["name"],
            "category": asset["category"],
            "codepoints": asset["codepoints"],
            "status": "not-generated",
            "revision": 0,
            "designBrief": subject_notes(asset),
        }
        for asset in manifest["assets"]
    ],
}
(ROOT / "artwork-queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Prepared subject-specific art direction for {queue['count']} entries; no PNG artwork was generated.")

