# PixelView Agent Notes

PixelView is a portable website restyling skill. Keep edits plain-file friendly so Codex, Cursor, Claude Code, and generic agents can all consume the same instructions and assets.

Do not remove:

- `skills/pixel-website/`
- `assets/pixel-icons/wiki/icon-wiki.tsv`
- `scripts/select_icons.py`
- `scripts/copy_icons.py`
- `docs/design-system.md`
- `docs/agent-integration.md`

When adding icons, update the Wiki and regenerate:

```bash
python scripts/build_icon_manifest.py
```
