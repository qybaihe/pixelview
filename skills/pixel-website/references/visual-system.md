# Visual System

## Design Intent

Create a modern pixel-art interface: crisp, tactile, playful, and readable. The site should feel like a contemporary product shaped by sprites, tiled surfaces, hard-edged shadows, and arcade color accents, not like a screenshot from an old game pasted over a website.

## Palette

Use these as starting tokens, adapting to the target brand when needed:

- `--pixel-bg: #f6f7fb`
- `--pixel-surface: #fff4cf`
- `--pixel-surface-cool: #d8f7ff`
- `--pixel-text: #15151a`
- `--pixel-muted: #5f6472`
- `--pixel-line: #15151a`
- `--pixel-shadow: #2b2b31`
- `--pixel-yellow: #ffd23f`
- `--pixel-pink: #ff4f9a`
- `--pixel-blue: #39b2ff`
- `--pixel-cyan: #3fe1e8`
- `--pixel-purple: #895bff`
- `--pixel-orange: #ff7436`
- `--pixel-red: #e73037`

Use saturated colors as accents and status anchors. Avoid covering the whole page in one color family.

## Surfaces

- Use solid fills, no gradients.
- Use crisp 1px-4px dark borders and hard offset shadows.
- Use stepped shadows: `4px 4px 0 var(--pixel-shadow)` for strong cards, `2px 2px 0` for compact controls.
- Use tiled or checker motifs only in low-density spaces such as hero backdrops, empty states, and section separators.
- Keep dense app surfaces quiet: light fills, strong borders, predictable spacing.

## Typography

- Use readable system fonts for body text, forms, tables, and buttons.
- Use pixel or monospace display fonts only for large headings, counters, badges, or decorative labels.
- Avoid bitmap fonts for paragraph text and dense navigation.
- Do not use negative letter spacing or viewport-scaled type.

## Layout

- Align spacing to an 8px grid.
- Use rectangular panels, compact toolbars, tile clusters, sprite-like icons, and clear scan patterns.
- For dashboards, prioritize compact controls, tables, filters, and visual hierarchy over immersive game scenery.
- For landing pages, make the pixel style visible in the first viewport through icons, borders, button treatment, and a strong hero object, not through a fake game HUD overlay.

## Motifs

Good motifs:

- Pixel icons as semantic visual anchors.
- Hard stepped shadows.
- Checker or tile dividers.
- Small sparkles, arrows, badges, and item sprites.
- Low-resolution hero art or sprite clusters when the product context is playful.
- Status chips shaped like small cartridges or badges.

Avoid:

- Blurry or antialiased "fake pixel" assets.
- Full-page scanline overlays, CRT distortion, or flicker on readable text.
- Neon arcade overload on operational tools.
- Game UI chrome that hides navigation, forms, or calls to action.
- Replacing real product information with decorative sprites.
