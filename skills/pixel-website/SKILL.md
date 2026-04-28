---
name: pixel-website
description: "Transform existing or new websites, web apps, landing pages, dashboards, and UI prototypes into a crisp modern pixel-art visual style. Use when Codex is asked to make a site pixel, pixel art, 8-bit, 16-bit, arcade, retro game UI, gameboy-like, low-res, blocky, sprite-based, or to apply the bundled pixel-icons library to web UI."
---

# Pixel Website

Use this skill to restyle a website into a modern pixel-art experience while preserving the product logic, information architecture, accessibility, and content priority.

## Core Workflow

1. Inspect the target website structure, framework, asset pipeline, static asset folder, existing icon system, and responsive breakpoints.
2. Read `references/visual-system.md` before making visual decisions.
3. Read `references/transformation-prompt.md` when planning the redesign direction or writing implementation notes.
4. Read `references/icon-usage.md` before selecting or copying bundled icons.
5. Choose semantically matched icons from `assets/pixel-icons/wiki/icon-wiki.tsv` or use `scripts/select_icons.py`.
6. Copy only the icons needed by the target website into its normal static asset folder with `scripts/copy_icons.py`.
7. Implement the visual system in the site's existing styling stack. Prefer CSS variables, design tokens, reusable components, and project-local assets over page-local one-off styling.
8. Verify desktop and mobile layouts, text contrast, focus states, icon loading paths, and that the result feels like a usable product rather than a novelty game skin.

## Bundled Icon Library

The skill includes `assets/pixel-icons/`, a 160-icon transparent PNG library with a Wiki lookup table and preview:

- `assets/pixel-icons/icons/`: transparent 512px PNG icons.
- `assets/pixel-icons/wiki/icon-wiki.tsv`: source-of-truth icon metadata.
- `assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png`: white-background cutout preview for presentation.
- `assets/pixel-icons/preview/pixel-icon-160-library-preview.png`: original green-screen source preview.
- `assets/pixel-icons/sheets/`: pure-green 4x4 source sheets.
- `assets/pixel-icons/prompts/sheet-prompts.md`: generation prompts for the 10-sheet icon set.

Use icons as UI-supporting assets: feature cards, empty states, section headers, tool buttons, onboarding steps, help panels, status illustrations, and restrained decorative anchors. Do not replace every functional icon mechanically; preserve clarity and platform expectations.

## Helper Scripts

Run scripts from the skill directory or pass explicit paths.

Find icon candidates:

```bash
python scripts/select_icons.py --query "login privacy security" --limit 8
python scripts/select_icons.py --query "empty inbox message" --category "沟通社交" --format json
```

Copy selected icons into a project:

```bash
python scripts/copy_icons.py \
  --slugs mail empty-box sparkle-star \
  --out /path/to/site/public/pixel-icons
```

## Implementation Rules

- Preserve the user's requested product and UX. Apply pixel styling as a design system, not as a content rewrite.
- Keep text readable. Pixel styling belongs in borders, icons, surfaces, shadows, dividers, and large display headings; body copy and dense UI labels should use readable fonts.
- Favor crisp hard edges, black or dark outlines, stepped shadows, tile/grid rhythm, saturated arcade accents, and 8px-aligned spacing.
- Use `image-rendering: pixelated` for pixel icons and sprite-like imagery.
- Use pixel motifs sparingly for operational dashboards or dense apps: compact controls, clear tables, and readable filters matter more than decorative nostalgia.
- Keep border radii small or zero unless the existing product system requires otherwise.
- Avoid blurry assets, antialiased pseudo-pixel art, neon overload, full-screen game HUDs on serious products, unreadable bitmap fonts, scanline overlays on text, and animations that slow repeated workflows.
- Use local bundled assets after copying them into the project. Do not reference the skill folder directly from runtime code.
- If the website already has a strong brand, blend pixel-art materials with the brand instead of replacing all identity.

## Verification

Before finishing:

- Confirm every copied icon path is referenced correctly.
- Confirm pages work at mobile and desktop widths.
- Confirm text does not overlap pixel borders, sprites, badges, or decorative tiles.
- Confirm focus, hover, active, disabled, loading, error, and empty states remain legible.
- Confirm icons remain crisp at their rendered size and are not scaled with smoothing.
- If a dev server is appropriate, run it and inspect the result in a browser or screenshot workflow.
