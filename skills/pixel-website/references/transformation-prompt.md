# Transformation Prompt

Use this as the redesign brief when planning or implementing a website conversion:

```text
Preserve the website's information architecture, content priority, conversion goals, and core interactions. Redesign the visual system into a crisp modern pixel-art style: hard-edged surfaces, dark pixel outlines, stepped shadows, 8px grid rhythm, saturated arcade accents, readable typography, and semantically matched local icons from the bundled pixel-icons library. The result should feel playful, tactile, and product-grade, not like a novelty game skin.

Replace generic decorative icons only where the bundled pixel icons improve meaning. Use pixel motifs as hierarchy and atmosphere, never as clutter. Avoid blurry pseudo-pixel assets, unreadable bitmap body fonts, scanline overlays on text, neon overload, excessive animation, and decorative elements that interfere with scanning, forms, tables, or calls to action.
```

## Practical Conversion Steps

1. Define design tokens: background, surface, text, muted, line, shadow, yellow, pink, blue, cyan, purple, orange, red.
2. Convert global background, panel surfaces, borders, and shadows before touching individual components.
3. Restyle navigation, buttons, cards, forms, tables, tabs, chips, and section dividers.
4. Add `image-rendering: pixelated` to copied pixel icons and sprite-like images.
5. Replace or add icons only after layout and hierarchy are stable.
6. Add one or two pixel motifs per page: checker divider, item badge, sparkle cluster, tile rail, cartridge chip, or icon-led empty state.
7. Check mobile layout. Hard borders and shadows often need smaller offsets on narrow screens.

## Tone Calibration

Subtle product pixel:

- Light surfaces, dark outlines, restrained accents, sparse icon usage.
- Best for SaaS, dashboards, docs, productivity tools, and serious products.

Playful arcade product:

- Stronger colors, chunkier buttons, more icons, visible tile rhythm.
- Best for games, creative tools, learning apps, personal sites, and community products.

Retro editorial:

- Large display headings, hero sprites, checker dividers, bold section cards.
- Best for portfolios, campaign pages, launch posts, and storytelling pages.

## CSS Starter Tokens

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
}

.pixel-panel {
  background: var(--pixel-surface);
  border: 3px solid var(--pixel-line);
  box-shadow: 5px 5px 0 var(--pixel-shadow);
}

.pixel-button {
  border: 3px solid var(--pixel-line);
  background: var(--pixel-yellow);
  color: var(--pixel-text);
  box-shadow: 3px 3px 0 var(--pixel-shadow);
  border-radius: 0;
}

.pixel-icon {
  image-rendering: pixelated;
}
```
