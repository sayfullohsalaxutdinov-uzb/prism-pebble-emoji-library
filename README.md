# Emoji Asset Library — Unicode 18.0 Baseline

![Visual preview of the Unicode emoji catalogue](preview.svg)

A structured, extensible inventory for an original emoji asset library. The folder layout follows the presentation pattern of [icons8/3d-kit](https://github.com/icons8/3d-kit) (`png/`, root documentation, package metadata, ignore rules, and a visual preview); no Icons8 artwork is included or copied.

## What is included

- **3,963 fully-qualified emoji sequences** from the official Unicode Emoji 18.0 test data, with glyph, CLDR short name, group, subgroup, code points, stable ID, and proposed filename.
- JSON source of truth in `manifest.json` and an Excel-friendly `emoji-inventory.csv`.
- The original Unicode source data in `data/emoji-test-18.0.txt` and a script to regenerate the inventory.
- A proposed original visual language and a preview concept.

The linked Figma pack is described publicly as containing 1,700+ raster emojis in eight categories. Its published pages do not provide a named item manifest, and its MCP visual export was unavailable during preparation. This Unicode inventory is a complete, quality-controlled baseline from another authoritative source; it is **not claimed to be an exact item-for-item transcription of the Figma pack**. It also includes the Unicode `Activities` group as its own category. If the pack-specific scope is needed later, compare the Figma export against this inventory.

## Proposed visual system: Prism Pebble

- Original, friendly 3D forms with softly rounded silhouettes and restrained highlights.
- Consistent upper-left key light, gentle lower-right contact shadow, shared camera angle.
- Saturated but balanced colors, with details legible at 32 px.
- Canvas: 1200 × 1200 px, centered subject, transparent background, PNG RGBA.
- Review every asset at 32, 64, and 128 px.
- These rules define new artwork; they do not reproduce Unicode vendor artwork or the linked Figma pack.

## Layout

```text
png/                       Original transparent PNG assets (not generated yet)
data/emoji-test-18.0.txt   Pinned official Unicode source data
scripts/build_inventory.py Regenerates manifest.json and emoji-inventory.csv
manifest.json              Full structured inventory and asset lifecycle state
emoji-inventory.csv        Spreadsheet-friendly inventory
preview.svg                Palette and style concept, not an asset contact sheet
README.md                  Usage, design rules, provenance, and licensing notes
package.json
.gitignore
```

## Find and use an entry

Search `emoji-inventory.csv` by name/category or inspect `manifest.json`. IDs are derived from Unicode code points and remain stable across visual redesigns. Filenames use a readable name plus code points to prevent collisions.

```html
<img src="png/grinning-face--1f600.png" alt="Grinning face" width="64" height="64">
```

Inventory entries currently have `status: "planned"` and `assetAvailable: false`; they describe Unicode characters, not completed artwork. Create original designs before adding their files to `png/`, then set the corresponding item to `ready` and `assetAvailable: true`.

## Regenerate inventory

Requires Python 3, no third-party packages:

```bash
python scripts/build_inventory.py
```

## Versioning and redesign

- Patch: documentation or non-visual metadata correction.
- Minor: add new entries or completed artwork without changing existing IDs.
- Major: break IDs, filenames, or package paths.
- Redesign: retain each ID and filename, replace its PNG, increment `revision`, and describe the change in release notes.

## Data and artwork licensing

The Unicode source file is © Unicode, Inc. and provided under the [Unicode License v3](https://www.unicode.org/license.txt). The inventory records standard character names and code points; it does not contain Unicode vendor artwork. No license has yet been assigned to the original artwork planned for this project. Confirm ownership and select an artwork license before public release. The project is independent of and unaffiliated with Icons8.


