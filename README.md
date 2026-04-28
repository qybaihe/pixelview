# PixelView

<p align="center">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-15151a?style=for-the-badge"></a>
  <a href="./README.zh-CN.md"><img alt="Chinese" src="https://img.shields.io/badge/语言-中文-ff4f9a?style=for-the-badge"></a>
</p>

![PixelView hero](assets/pixelview-hero.png)

> Turn any website into a crisp modern pixel-art product interface.

[![License: MIT](https://img.shields.io/badge/License-MIT-15151a.svg)](LICENSE)
[![Icons](https://img.shields.io/badge/Pixel%20Icons-160-39b2ff.svg)](assets/pixel-icons/wiki/icon-wiki.tsv)
[![Agent Ready](https://img.shields.io/badge/Agent%20Ready-Codex%20%7C%20Cursor%20%7C%20Claude%20Code-ffd23f.svg)](docs/agent-integration.md)

PixelView is a portable agent skill and asset library for redesigning websites into a crisp, readable pixel-art visual language. It bundles a 160-icon transparent PNG library, reusable design prompts, CSS tokens, and adapters for Codex, Cursor, Claude Code, and generic AI coding agents.

It is designed for one practical goal: let an agent take an existing website, preserve its product logic and content hierarchy, and restyle it into a modern pixel-art interface with local assets.

## What It Does

- Preserves the original website's information architecture, content hierarchy, conversion goals, and interactions.
- Applies a pixel-art system: hard-edged surfaces, dark outlines, stepped shadows, 8px grid rhythm, and saturated arcade accents.
- Selects semantic icons from the bundled `pixel-icons` wiki.
- Copies assets into the target project's own static folder so the final website is self-contained.
- Provides ready-to-use instructions for Codex, Cursor, Claude Code, and generic agents.
- Avoids blurry pseudo-pixel art, unreadable bitmap body text, scanline clutter, and novelty game skins that harm real product workflows.

## Repository Map

```text
pixelview/
├── assets/
│   ├── pixelview-hero.png
│   └── pixel-icons/
│       ├── icons/                 # 160 transparent PNG icons
│       ├── sheets/                # original 4x4 green-screen sprite sheets
│       ├── wiki/icon-wiki.tsv     # source-of-truth icon wiki
│       └── wiki/icon-manifest.json
├── skills/pixel-website/          # full Codex-compatible skill
├── adapters/
│   ├── cursor/pixelview.mdc
│   ├── claude-code/CLAUDE.md
│   └── generic-agent.md
├── docs/
│   ├── agent-integration.md
│   ├── design-system.md
│   └── icon-library.md
├── examples/
│   ├── agent-prompt.en.md
│   ├── agent-prompt.zh.md
│   └── css-tokens.css
└── scripts/
    ├── select_icons.py
    ├── copy_icons.py
    ├── build_icon_manifest.py
    └── build_white_preview.py
```

## Quick Start

### 1. Search for icons

```bash
python scripts/select_icons.py --query "login privacy security" --limit 8
python scripts/select_icons.py --query "empty inbox message" --limit 8
python scripts/select_icons.py --query "dashboard analytics chart" --format json
```

### 2. Copy icons into your website

```bash
python scripts/copy_icons.py \
  --slugs lock shield-check terminal \
  --out ./public/pixel-icons \
  --manifest
```

### 3. Give your agent the transformation brief

```text
Preserve the website's information architecture, content priority, conversion goals, and core interactions. Redesign the visual system into a crisp modern pixel-art style: hard-edged surfaces, dark pixel outlines, stepped shadows, 8px grid rhythm, saturated arcade accents, readable typography, and semantically matched local icons from the bundled PixelView icon library.
```

## Agent Integration

PixelView is intentionally plain-file based. Any coding agent can read Markdown instructions and copy PNG assets.

| Agent | Integration |
| --- | --- |
| Codex | Install `skills/pixel-website/` into `${CODEX_HOME:-$HOME/.codex}/skills/`. |
| Cursor | Copy `adapters/cursor/pixelview.mdc` into `.cursor/rules/pixelview.mdc`. |
| Claude Code | Copy or merge `adapters/claude-code/CLAUDE.md` into your project's `CLAUDE.md`. |
| Generic agents | Use `adapters/generic-agent.md` or `examples/agent-prompt.en.md`. |

See [Agent Integration](docs/agent-integration.md) for full instructions.

## Codex Install

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/pixel-website "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Then invoke:

```text
Use $pixel-website to restyle this site as a crisp modern pixel-art website.
```

## Design System

PixelView is not "old game decoration pasted on top." It is a product-grade visual language.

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
```

Core principles:

- Use solid surfaces, strong outlines, and hard offset shadows.
- Keep typography readable and modern.
- Use pixel icons semantically, not as wallpaper.
- Align spacing to an 8px grid.
- Use `image-rendering: pixelated` for icons and sprite-like images.
- Keep dashboards quiet and efficient; save heavier arcade cues for playful sites.

Avoid:

- Blurry pseudo-pixel assets.
- Bitmap fonts for body text, forms, tables, or dense navigation.
- Full-page scanlines or CRT effects over content.
- Neon overload on operational products.
- Decorative sprites that hide real workflows.

## Icon Library

The icon library contains 160 transparent 512px PNGs across 10 semantic groups:

![Pixel icons white-background preview](assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png)

- Core status
- Navigation controls
- Arrows actions
- Content files
- Media creative
- Communication social
- Commerce data
- Time place
- Tech security
- Life decor lively

Browse the full wiki at [assets/pixel-icons/wiki/icon-wiki.tsv](assets/pixel-icons/wiki/icon-wiki.tsv), inspect the JSON manifest at [assets/pixel-icons/wiki/icon-manifest.json](assets/pixel-icons/wiki/icon-manifest.json), or view the white-background cutout preview at [assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png](assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png).

## Recommended Workflow for Agents

1. Inspect the target website's framework, routes, components, and asset pipeline.
2. Preserve the site's functionality, content priority, and accessibility.
3. Apply PixelView tokens globally before restyling individual components.
4. Search the icon wiki for semantic matches.
5. Copy selected icons into the target project's own asset directory.
6. Replace or add icons only where they improve clarity or atmosphere.
7. Verify mobile and desktop layout, text contrast, focus states, and icon paths.

## License

MIT. See [LICENSE](LICENSE).
