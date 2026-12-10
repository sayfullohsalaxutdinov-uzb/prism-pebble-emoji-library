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

def flag_svg(code: str, x: int, y: int, label: str) -> str:
    """Draw a compact, renderer-independent flag for the README preview."""
    x0, y0, w, h = x - 25, y - 15, 50, 32
    clip = f"flag-{code}"
    shapes = [f'<clipPath id="{clip}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="3"/></clipPath>', f'<g clip-path="url(#{clip})">']
    if code == "US":
        for i in range(13):
            shapes.append(f'<rect x="{x0}" y="{y0+i*h/13:.2f}" width="{w}" height="{h/13+0.2:.2f}" fill="{"#b22234" if i%2==0 else "#ffffff"}"/>')
        shapes.append(f'<rect x="{x0}" y="{y0}" width="22" height="17" fill="#3c3b6e"/>')
        for sy in range(3):
            for sx in range(4):
                shapes.append(f'<circle cx="{x0+3+sx*5}" cy="{y0+3+sy*5}" r="0.8" fill="#ffffff"/>')
    elif code == "GB":
        shapes += [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#012169"/>', f'<path d="M{x0} {y0} L{x0+6} {y0} L{x0+w} {y0+h-6} L{x0+w} {y0+h} L{x0+w-6} {y0+h} L{x0} {y0+6}Z M{x0+w} {y0} L{x0+w-6} {y0} L{x0} {y0+h-6} L{x0} {y0+h} L{x0+6} {y0+h} L{x0+w} {y0+6}Z" fill="#ffffff"/>', f'<path d="M{x0} {y0} L{x0+3} {y0} L{x0+w} {y0+h-3} L{x0+w} {y0+h} L{x0+w-3} {y0+h} L{x0} {y0+3}Z M{x0+w} {y0} L{x0+w-3} {y0} L{x0} {y0+h-3} L{x0} {y0+h} L{x0+3} {y0+h} L{x0+w} {y0+3}Z" fill="#c8102e"/>', f'<path d="M{x0+20} {y0} H{x0+30} V{y0+32} H{x0+20}Z M{x0} {y0+11} H{x0+50} V{y0+21} H{x0}Z" fill="#ffffff"/>', f'<path d="M{x0+22} {y0} H{x0+28} V{y0+32} H{x0+22}Z M{x0} {y0+13} H{x0+50} V{y0+19} H{x0}Z" fill="#c8102e"/>']
    elif code == "UZ":
        shapes += [f'<rect x="{x0}" y="{y0}" width="{w}" height="10" fill="#0099b5"/>', f'<rect x="{x0}" y="{y0+10}" width="{w}" height="2" fill="#ce1126"/>', f'<rect x="{x0}" y="{y0+12}" width="{w}" height="8" fill="#ffffff"/>', f'<rect x="{x0}" y="{y0+20}" width="{w}" height="2" fill="#ce1126"/>', f'<rect x="{x0}" y="{y0+22}" width="{w}" height="10" fill="#1eb53a"/>', f'<circle cx="{x0+9}" cy="{y0+5}" r="3" fill="#ffffff"/>', f'<circle cx="{x0+10.5}" cy="{y0+4}" r="2.7" fill="#0099b5"/>']
        for i in range(3): shapes.append(f'<circle cx="{x0+16+i*4}" cy="{y0+3+i%2*3}" r="0.7" fill="#ffffff"/>')
    elif code == "JP":
        shapes += [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffffff"/>', f'<circle cx="{x}" cy="{y}" r="8" fill="#bc002d"/>']
    elif code == "DE":
        for i,c in enumerate(("#000000","#dd0000","#ffce00")): shapes.append(f'<rect x="{x0}" y="{y0+i*h/3:.2f}" width="{w}" height="{h/3+0.2:.2f}" fill="{c}"/>')
    elif code == "FR":
        for i,c in enumerate(("#0055a4","#ffffff","#ef4135")): shapes.append(f'<rect x="{x0+i*w/3:.2f}" y="{y0}" width="{w/3+0.2:.2f}" height="{h}" fill="{c}"/>')
    elif code == "IN":
        for i,c in enumerate(("#ff9933","#ffffff","#138808")): shapes.append(f'<rect x="{x0}" y="{y0+i*h/3:.2f}" width="{w}" height="{h/3+0.2:.2f}" fill="{c}"/>')
        shapes.append(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="#000080" stroke-width="1.2"/>')
        for i in range(12): shapes.append(f'<path d="M{x} {y} L{x+5*__import__("math").cos(i*__import__("math").pi/6):.2f} {y+5*__import__("math").sin(i*__import__("math").pi/6):.2f}" stroke="#000080" stroke-width="0.35"/>')
    elif code == "BR":
        shapes += [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#009b3a"/>', f'<path d="M{x} {y0+4} L{x0+w-5} {y} L{x} {y0+h-4} L{x0+5} {y}Z" fill="#ffdf00"/>', f'<circle cx="{x}" cy="{y}" r="8" fill="#002776"/>']
    shapes += ['</g>', f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="3" fill="none" stroke="#d7dce5" stroke-width="1"/>']
    return f'<g role="img" aria-label="{html.escape(label)}">' + ''.join(shapes) + '</g>'

lines = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
    '<title id="title">Core Everyday Emoji Set — visual preview</title>',
    '<desc id="desc">A simple preview of 67 common emoji concepts grouped by category. Country flags are drawn as small vector flags so they display consistently; other emoji use the viewer’s system emoji font. Original PNG artwork is planned separately.</desc>',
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
        if category == "Flags":
            code = ''.join(chr(int(cp, 16) - 0x1F1E6 + 65) for cp in asset["codepoints"])
            lines.append(flag_svg(code, x, y, name))
        else:
            lines.append(f'<text x="{x}" y="{y+22}" text-anchor="middle" font-family="Apple Color Emoji, Segoe UI Emoji, Noto Color Emoji, sans-serif" font-size="46" aria-label="{name}">{glyph}</text>')
lines += [
    f'<line x1="64" y1="{top + row_h * len(by_category) - 24}" x2="1136" y2="{top + row_h * len(by_category) - 24}" stroke="#edf0f5"/>',
    f'<text x="64" y="{height-34}" font-family="Arial,sans-serif" font-size="13" fill="#7b8498">Flags are rendered as vector previews for consistent display. Other items use platform emoji glyphs; original PNG artwork is planned separately.</text>',
    '</svg>',
]
(ROOT / "preview.svg").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Built preview for {len(assets)} curated entries")
