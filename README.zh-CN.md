# PixelView

<p align="center">
  <a href="./README.md"><img alt="English" src="https://img.shields.io/badge/Language-English-15151a?style=for-the-badge"></a>
  <a href="./README.zh-CN.md"><img alt="中文" src="https://img.shields.io/badge/语言-中文-ff4f9a?style=for-the-badge"></a>
</p>

![PixelView 头图](assets/pixelview-hero.png)

> 将任意网站转换为清晰、现代、可用的像素风网站。

[![License: MIT](https://img.shields.io/badge/License-MIT-15151a.svg)](LICENSE)
[![Icons](https://img.shields.io/badge/Pixel%20Icons-160-39b2ff.svg)](assets/pixel-icons/wiki/icon-wiki.tsv)
[![Agent Ready](https://img.shields.io/badge/Agent%20Ready-Codex%20%7C%20Cursor%20%7C%20Claude%20Code-ffd23f.svg)](docs/agent-integration.md)

PixelView 是一个可移植的 Agent Skill 与像素风资产库，用于把现有网站、Web App、落地页、仪表盘或原型改造成现代像素风。它内置 160 枚透明 PNG 图标、可复用设计提示词、CSS 设计变量，以及 Codex、Cursor、Claude Code 和通用 AI Coding Agent 的接入方式。

它的目标很直接：让任何 Agent 都能读取这套规则，理解目标网站的结构，保留产品逻辑和内容层级，然后把界面改造成清晰、硬朗、可用的现代像素风。

## 它能做什么

- 保留原网站的信息架构、内容层级、转化目标和核心交互。
- 注入像素风视觉系统：硬边界面、深色描边、阶梯阴影、8px 网格节奏和高饱和街机点缀。
- 从内置 `pixel-icons` Wiki 中按语义选择图标。
- 将图标复制到目标项目自己的静态资源目录，最终网站不依赖本仓库路径。
- 为 Codex、Cursor、Claude Code 和通用 Agent 提供开箱即用的接入说明。
- 避免模糊伪像素、正文不可读、扫描线遮挡、霓虹过载和破坏真实产品流程的游戏皮肤化。

## 仓库结构

```text
pixelview/
├── assets/
│   ├── pixelview-hero.png
│   └── pixel-icons/
│       ├── icons/                 # 160 枚透明 PNG 图标
│       ├── sheets/                # 原始 4x4 绿幕精灵图
│       ├── wiki/icon-wiki.tsv     # 图标 Wiki 源数据
│       └── wiki/icon-manifest.json
├── skills/pixel-website/          # 完整 Codex Skill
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

## 快速开始

### 1. 检索图标

```bash
python scripts/select_icons.py --query "login privacy security" --limit 8
python scripts/select_icons.py --query "空状态 收件 消息" --limit 8
python scripts/select_icons.py --query "数据 看板 图表" --format json
```

### 2. 将图标复制到你的网站项目

```bash
python scripts/copy_icons.py \
  --slugs lock shield-check terminal \
  --out ./public/pixel-icons \
  --manifest
```

### 3. 给 Agent 使用这段改造提示词

```text
保留网站的信息架构、内容优先级、转化目标和核心交互。将视觉系统改造成清晰的现代像素风：硬边界面、深色像素描边、阶梯阴影、8px 网格节奏、高饱和街机点缀、可读排版，并从 PixelView 内置像素图标库中选择语义匹配的本地图标。
```

## Agent 接入

PixelView 特意做成纯文件方案。任何 Coding Agent 都可以读取 Markdown 指令、复制 PNG 图标、使用 TSV/JSON 元数据。

| Agent | 接入方式 |
| --- | --- |
| Codex | 将 `skills/pixel-website/` 安装到 `${CODEX_HOME:-$HOME/.codex}/skills/`。 |
| Cursor | 将 `adapters/cursor/pixelview.mdc` 复制到 `.cursor/rules/pixelview.mdc`。 |
| Claude Code | 将 `adapters/claude-code/CLAUDE.md` 复制或合并到项目的 `CLAUDE.md`。 |
| 通用 Agent | 使用 `adapters/generic-agent.md` 或 `examples/agent-prompt.zh.md`。 |

完整说明见 [Agent Integration](docs/agent-integration.md)。

## Codex 安装

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/pixel-website "${CODEX_HOME:-$HOME/.codex}/skills/"
```

然后这样调用：

```text
Use $pixel-website to restyle this site as a crisp modern pixel-art website.
```

## 设计系统

PixelView 不是把老游戏装饰贴到网页上，而是一套产品级像素视觉语言。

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

核心原则：

- 用实色界面、强描边和硬阴影建立像素质感。
- 正文、表格、表单和按钮文字保持现代可读。
- 图标按语义使用，不当作背景壁纸铺满页面。
- 让间距贴近 8px 网格。
- 像素图标和精灵图使用 `image-rendering: pixelated`。
- 仪表盘保持安静高效，重像素氛围留给更轻松的页面。

避免：

- 模糊伪像素素材。
- 在正文、表单、表格、导航中使用难读的点阵字体。
- 把扫描线、CRT 滤镜覆盖到内容上。
- 让运营工具变成霓虹游戏厅。
- 用装饰精灵遮挡真实工作流。

## 图标库

图标库包含 160 枚 512px 透明 PNG，覆盖 10 个语义分组：

![PixelView 白底抠像图标预览](assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png)

- 核心状态
- 导航控件
- 方向动作
- 内容文件
- 媒体创作
- 沟通社交
- 商业数据
- 时间地点
- 科技安全
- 生活装饰

你可以查看完整 Wiki：[assets/pixel-icons/wiki/icon-wiki.tsv](assets/pixel-icons/wiki/icon-wiki.tsv)，读取 JSON manifest：[assets/pixel-icons/wiki/icon-manifest.json](assets/pixel-icons/wiki/icon-manifest.json)，或者打开白底抠像预览图：[assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png](assets/pixel-icons/preview/pixel-icon-160-library-preview-white.png)。

## 推荐 Agent 工作流

1. 检查目标网站的框架、路由、组件和资源管线。
2. 保留网站功能、内容优先级和可访问性。
3. 先全局接入 PixelView 设计变量，再改具体组件。
4. 根据页面语义检索图标 Wiki。
5. 将选中的图标复制到目标项目自己的资源目录。
6. 只在能提升语义或氛围的位置替换或添加图标。
7. 检查移动端和桌面端布局、文字对比度、焦点状态、图标路径。

## License

MIT. See [LICENSE](LICENSE).
