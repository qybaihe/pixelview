# PixelView Generic Agent Instructions

Transform the target website into a crisp modern pixel-art interface while preserving information architecture, content priority, conversion goals, and core interactions.

Use these resources:

- `docs/design-system.md` for visual rules.
- `assets/pixel-icons/wiki/icon-wiki.tsv` for semantic icon selection.
- `scripts/select_icons.py` to search icons.
- `scripts/copy_icons.py` to copy selected icons into the target project.

Implementation rules:

- Apply pixel styling as a design system, not as a content rewrite.
- Use solid fills, dark outlines, stepped shadows, and 8px grid rhythm.
- Keep body text, forms, tables, and navigation readable.
- Use `image-rendering: pixelated` for PixelView icons.
- Avoid blurry pseudo-pixel art, unreadable bitmap fonts, scanline overlays on text, and excessive game HUD decoration.

Verification:

- Confirm copied icon paths work.
- Confirm mobile and desktop layouts.
- Confirm focus, hover, active, disabled, loading, error, and empty states remain legible.
