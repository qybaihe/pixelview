# Pixel Icon Library

PixelView includes 160 transparent 512px PNG icons plus 10 original 4x4 green-screen sprite sheets.

## Files

- `assets/pixel-icons/icons/`: transparent PNG exports.
- `assets/pixel-icons/sheets/`: original green-screen 4x4 sprite sheets.
- `assets/pixel-icons/wiki/icon-wiki.tsv`: source metadata.
- `assets/pixel-icons/wiki/icon-manifest.json`: JSON manifest generated from the Wiki.
- `assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png`: white-background cutout preview for presentation.
- `assets/pixel-icons/preview/pixel-icon-160-library-preview.png`: original green-screen source preview.

## Semantic Groups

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

## Search

```bash
python scripts/select_icons.py --query "empty inbox message" --limit 8
python scripts/select_icons.py --query "dashboard analytics chart" --format json
```

## Copy

```bash
python scripts/copy_icons.py \
  --slugs empty-box mail chat \
  --out ./public/pixel-icons \
  --manifest
```

## Runtime Use

```css
.pixel-icon,
img[src*="pixel-icons"] {
  image-rendering: pixelated;
}
```

Copy assets into the target project. Do not reference files from the PixelView repository at runtime unless the target project is PixelView itself.
