# Black & Gold Emoji Art Direction

## Visual target

Create an original, friendly premium 3D emoji family informed by the supplied BlackGold technology-pack reference. The reference is a style guide only; do not trace or reuse its icons.

- **Render:** one centered subject, square 1200 × 1200 canvas, transparent RGBA PNG.
- **Materials:** graphite and soft charcoal forms, warm champagne-gold accents, polished but restrained reflections, smooth rounded edges.
- **Light:** large soft key from upper left; gentle contact shadow toward lower right; clear silhouette at 32 px.
- **Palette:** charcoal `#242222`, graphite `#474545`, gold `#D7B45A`, warm ivory `#F4F0E7`; use other hues only when needed to preserve an emoji's identity (for example, flag fields, food, or skin tone), with gold as a consistent accent.
- **Consistency:** same camera angle, scale, grounding, highlight width, and shadow softness across the set. No card, caption, border, lettering, watermark, or background.
- **Unicode fidelity:** preserve each item's recognizable meaning, including flags, skin tones, family/group sequences, professions, animals, foods, and symbols. Do not collapse distinct sequences into one generic icon.
- **Originality:** create new artwork. Do not copy Microsoft, Apple, Google, Icons8, or other vendor emoji/icon artwork.

## Production status

The Unicode manifest contains 3,963 fully-qualified entries. The artwork queue assigns each entry its stable ID, destination filename, subject-specific brief, and `not-generated` status. Queue records are production instructions, not image files. Mark an entry `reviewed` only after its PNG exists and has been checked for silhouette, transparency, style consistency, and Unicode meaning.

## Per-asset review

1. Check the subject reads correctly without its label at 32 px.
2. Check transparent pixels around the object and no clipped edges.
3. Check the upper-left light and lower-right shadow match the family.
4. Keep meaningful identity colors; use gold as an accent rather than recoloring every emoji into an unrecognizable object.
5. Verify the stable filename and Unicode code points against `manifest.json`.

