# PixelView

Use PixelView when the user asks to make a website pixel, pixel-art, 8-bit, 16-bit, arcade, retro game UI, low-res, blocky, or sprite-based.

Workflow:

1. Inspect the target framework, routes, components, asset pipeline, and responsive breakpoints.
2. Preserve product logic, content priority, conversion goals, and accessibility.
3. Read `docs/design-system.md` and apply the visual tokens globally.
4. Search `assets/pixel-icons/wiki/icon-wiki.tsv` with `scripts/select_icons.py`.
5. Copy selected icons into the target project's own asset folder with `scripts/copy_icons.py`.
6. Restyle navigation, buttons, cards, forms, tables, chips, empty states, and section dividers.
7. Add `image-rendering: pixelated` to copied icons.
8. Verify mobile and desktop layouts, focus states, contrast, and icon paths.

Style:

- Hard-edged surfaces.
- Dark pixel outlines.
- Stepped shadows.
- Saturated arcade accents.
- 8px spacing rhythm.
- Readable modern typography.

Avoid:

- Blurry pseudo-pixel art.
- Bitmap fonts for body text, forms, tables, or dense navigation.
- Full-page scanlines or CRT filters over readable content.
- Excessive game HUD decoration on serious products.
- Runtime references to PixelView repository paths.
