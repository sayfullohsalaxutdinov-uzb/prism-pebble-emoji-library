# Emoji Asset Library — Core Everyday Set

![Visual preview of the core emoji assortment](preview.svg)

A small, visual starter assortment of **67 familiar emoji concepts** across 9 categories. The preview shows the actual emoji characters included in the core set, so visitors can quickly picture the range before using the library.

> Country flags in the preview are drawn as vector illustrations so they display consistently. Other emoji use the viewer’s system emoji font. Original transparent PNG artwork in the Prism Pebble visual style is planned separately and is not included yet.

## Black & Gold artwork production

The full Unicode 18.0 inventory has **3,963 entries**. `ART-DIRECTION.md` defines an original graphite, charcoal, and gold 3D style based on the supplied visual reference. Run `python scripts/build_artwork_queue.py` to create `artwork-queue.json` with an individual subject brief, stable filename, and production status for every entry. These briefs are a production queue; they are **not generated PNG artwork**. The `png/` directory will be populated as assets are created and reviewed.

## Browse the starter assortment

- `core-set.csv` — compact, spreadsheet-friendly list of the 67 selected items.
- `core-set.json` — structured core set with stable IDs, categories, code points, and planned filenames.
- `preview.svg` — the visual assortment shown above.

The core set is an editorial selection of everyday concepts, not a claim about measured usage frequency. It covers Smileys, People, Animals & Nature, Food & Drink, Travel & Places, Activities, Objects, Symbols, and Flags.

## Full reference catalogue

For users who need broader Unicode coverage, `emoji-inventory.csv` and `manifest.json` contain the complete 3,963-entry Unicode 18.0 fully-qualified reference inventory. The core set is the approachable starting point; the full reference catalogue is optional.

The full manifest includes country and territory flags. Some operating systems or code viewers may display a flag sequence as its two regional-indicator letters instead of a flag image; the `emoji` field and `codepoints` still contain the complete Unicode sequence.

The core set uses the official Unicode names and code points, but it is not an item-for-item transcription of the linked Figma pack. Its public pages do not provide a named item manifest. The repo layout follows the presentation pattern of [icons8/3d-kit](https://github.com/icons8/3d-kit); no Icons8 artwork is included or copied.

## Visual direction for the original assets

- Original Black & Gold 3D forms with rounded graphite bodies and restrained champagne-gold accents.
- Consistent soft upper-left key light and lower-right contact shadow.
- Keep essential identity colors, especially accurate national flags and specified skin tones.
- 1200 × 1200 px, centered subject, transparent background, PNG RGBA; no tiles, labels, or watermark.
- Review each design for recognizability at 32 px and against the exact Unicode sequence.

## Layout

```text
png/                       Original transparent PNG artwork (planned)
core-set.csv               Curated everyday starter assortment
core-set.json              Structured core assortment and asset lifecycle
preview.svg                Visual preview of the curated assortment
ART-DIRECTION.md           Black & Gold artwork and review standards
data/emoji-test-18.0.txt   Pinned Unicode source for full reference catalogue
manifest.json              Full Unicode reference manifest
emoji-inventory.csv        Full Unicode reference CSV
scripts/build_core_set.py  Regenerates core-set.json and core-set.csv
scripts/build_inventory.py Regenerates the full reference catalogue
scripts/build_preview.py   Regenerates preview.svg from core-set.json
scripts/build_artwork_queue.py  Regenerates artwork-queue.json from manifest.json
```

## Use an item

```html
<img src="png/grinning-face--1f600.png" alt="Grinning face" width="64" height="64">
```

Core-set entries have `status: "planned"` and `assetAvailable: false` until their original PNG artwork is created and reviewed. Stable IDs and filenames keep redesigns compatible.

## Rebuild the catalogues and preview

Requires Python 3. No third-party packages are needed.

```bash
python scripts/build_core_set.py
python scripts/build_inventory.py
python scripts/build_preview.py
python scripts/build_artwork_queue.py
```

## Licensing

The pinned Unicode source is © Unicode, Inc. and distributed under the [Unicode License v3](https://www.unicode.org/license.txt). The inventory contains standard names and code points, not Unicode vendor artwork. No license has yet been assigned to the original artwork planned for this project; confirm its ownership and choose an artwork license before public release. This project is independent of and unaffiliated with Icons8.

