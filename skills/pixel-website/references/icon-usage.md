# Icon Usage

## Selection

Start from the Wiki:

```text
assets/pixel-icons/wiki/icon-wiki.tsv
```

Fields:

- `slug`: stable filename stem.
- `name`: Chinese display name.
- `category`: semantic group.
- `description`: visual description.
- `use_when`: usage keywords.
- `icon_path`: path relative to `assets/pixel-icons/`.

Use `scripts/select_icons.py` for quick matching. It searches slug, name, category, description, and use_when.

## Copying

Copy icons into the target project; do not reference `~/.codex/skills/...` from runtime code.

Common destinations:

- Vite/React/Next static files: `public/pixel-icons/`
- Bundled React assets: `src/assets/pixel-icons/`
- Plain HTML: `assets/pixel-icons/`

Prefer keeping filenames as `<slug>.png`.

## Usage Patterns

Use icons for:

- Feature cards: one icon per card.
- Empty states: one larger icon plus short text.
- Page section markers: one icon beside a heading.
- Tool buttons: 20px-32px icons with labels or tooltips.
- Onboarding steps: 48px-96px icons.
- Status surfaces: success, warning, loading, offline, locked, uploaded.
- Decorative anchors: low-density sprite cluster only when it does not obscure text.

Avoid:

- Replacing every small platform icon.
- Using icons as wallpaper.
- Scaling 512px PNGs with smoothing; set `image-rendering: pixelated`.
- Putting icons behind form labels, table data, or dense text.
- Using pixel art to compensate for weak layout hierarchy.

## Category Hints

- 核心状态: success, warning, error, loading, empty, visibility.
- 导航控件: home, menu, search, settings, user, bell, grid, list, sliders.
- 方向动作: arrows, share, refresh, undo, redo, send, swap, sort.
- 内容文件: document, folder, note, calendar, clipboard, tag, trash, archive.
- 媒体创作: image, play, camera, microphone, palette, wand, brush, layers.
- 沟通社交: chat, mail, phone, team, handshake, link, support, community.
- 商业数据: cart, card, gift, ticket, chart, target, wallet, package, store.
- 时间地点: clock, map, pin, route, building, car, train, signpost.
- 科技安全: terminal, code, database, cloud, wifi, lock, shield, chip, robot.
- 生活装饰: coffee, bowl, apple, pill, plant, mountain, wave, flower, confetti.

## CSS Reminder

```css
img[src*="pixel-icons"],
.pixel-icon {
  image-rendering: pixelated;
}
```
