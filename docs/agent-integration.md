# Agent Integration

PixelView is plain-file based. Agents only need to read Markdown instructions and copy PNG assets.

## Codex

Install the full skill:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/pixel-website "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Invoke:

```text
Use $pixel-website to restyle this site as a crisp modern pixel-art website.
```

## Cursor

```bash
mkdir -p .cursor/rules
cp adapters/cursor/pixelview.mdc .cursor/rules/pixelview.mdc
```

Invoke:

```text
Apply PixelView to this website. Use the bundled assets and redesign it into a crisp modern pixel-art visual system.
```

## Claude Code

```bash
cat adapters/claude-code/CLAUDE.md >> CLAUDE.md
```

Invoke:

```text
Use the PixelView instructions in CLAUDE.md to transform this website into a modern pixel-art design.
```

## Generic Agents

Use `adapters/generic-agent.md` or `examples/agent-prompt.en.md`.

## Recommended Flow

1. Inspect the target framework, routes, components, and asset pipeline.
2. Preserve product logic, content priority, and accessibility.
3. Apply PixelView tokens globally.
4. Select icons from `assets/pixel-icons/wiki/icon-wiki.tsv`.
5. Copy only selected icons into the target project's asset folder.
6. Verify mobile, desktop, contrast, focus states, and icon paths.
