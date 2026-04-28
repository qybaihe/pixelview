# PixelView Design System

PixelView turns pixel art into a usable product interface language. It should make a site feel crisp, tactile, and distinctive without damaging readability.

## Tokens

```css
:root {
  --pixel-bg: #f6f7fb;
  --pixel-surface: #fff4cf;
  --pixel-surface-cool: #d8f7ff;
  --pixel-text: #15151a;
  --pixel-muted: #5f6472;
  --pixel-line: #15151a;
  --pixel-shadow: #2b2b31;
  --pixel-yellow: #ffd23f;
  --pixel-pink: #ff4f9a;
  --pixel-blue: #39b2ff;
  --pixel-cyan: #3fe1e8;
  --pixel-purple: #895bff;
  --pixel-orange: #ff7436;
  --pixel-red: #e73037;
}
```

## Surfaces

- Use solid fills and visible outlines.
- Use hard offset shadows instead of blur.
- Keep border radii at `0-4px`.
- Make dense app panels quiet and readable.

## Type

- Use system fonts for body copy and compact controls.
- Use pixel or monospace display fonts only for headings, badges, counters, and decorative labels.
- Never sacrifice form, table, or navigation readability for retro flavor.

## Components

- Buttons: dark outline, solid fill, hard shadow, clear hover/pressed states.
- Cards: solid panel, dark border, stepped shadow, compact spacing.
- Forms: readable inputs with focus outlines; avoid bitmap fonts.
- Tables: crisp row separators and subtle status chips.
- Empty states: one large semantic pixel icon plus short copy.

## Motion

Use tiny stepped transitions if the site already has animation. Avoid jitter, flicker, scanlines, or CRT effects on content-heavy pages.
