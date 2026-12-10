from __future__ import annotations
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
core = json.loads((ROOT / "core-set.json").read_text(encoding="utf-8"))
assets = core["assets"]
by_category: dict[str, list[dict]] = {item["name"]: [] for item in core["categories"]}
for asset in assets:
    by_category[asset["category"]].append(asset)

width, row_h, top = 1200, 82, 244
height = top + row_h * len(by_category) + 98
lines = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
    '<title id="title">Core Everyday Emoji Set — visual preview</title>',
    '<desc id="desc">A simple preview of 67 common emoji glyphs grouped by category. Glyphs use the viewer’s system emoji font; original PNG artwork is planned separately.</desc>',
    '<rect width="100%" height="100%" fill="#ffffff"/>',
    '<text x="64" y="68" font-family="Arial,sans-serif" font-size="14" font-weight="700" letter-spacing="2.2" fill="#71798b">PRISM PEBBLE · EMOJI LIBRARY</text>',
    '<text x="64" y="126" font-family="Arial,sans-serif" font-size="40" font-weight="700" fill="#17213a">Core everyday assortment</text>',
    f'<text x="64" y="164" font-family="Arial,sans-serif" font-size="18" fill="#586174">{core["count"]} familiar emoji concepts · {len(by_category)} useful categories</text>',
    '<rect x="64" y="190" width="1072" height="1" fill="#e7eaf0"/>',
]
for row, (category, items) in enumerate(by_category.items()):
    y = top + row * row_h
    if row:
        lines.append(f'<line x1="64" y1="{y-24}" x2="1136" y2="{y-24}" stroke="#edf0f5"/>')
    label = html.escape(category.upper())
    lines.append(f'<text x="68" y="{y+10}" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="1" fill="#747d91">{label}</text>')
    for col, asset in enumerate(items):
        glyph = html.escape(asset["emoji"])
        name = html.escape(asset["name"])
        x = 350 + col * 76
        lines.append(f'<text x="{x}" y="{y+22}" text-anchor="middle" font-family="Apple Color Emoji, Segoe UI Emoji, Noto Color Emoji, sans-serif" font-size="46" aria-label="{name}">{glyph}</text>')
lines += [
    f'<line x1="64" y1="{top + row_h * len(by_category) - 24}" x2="1136" y2="{top + row_h * len(by_category) - 24}" stroke="#edf0f5"/>',
    f'<text x="64" y="{height-34}" font-family="Arial,sans-serif" font-size="13" fill="#7b8498">Visual sample only: these are platform emoji glyphs, not the library’s original PNG artwork. The starter PNG assets are being designed.</text>',
    '</svg>',
]
(ROOT / "preview.svg").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Built preview for {len(assets)} curated entries")

