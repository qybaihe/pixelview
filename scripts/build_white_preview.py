#!/usr/bin/env python3
"""Build a white-background preview from transparent icon exports."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wiki", required=True, type=Path)
    parser.add_argument("--icons-dir", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--cols", type=int, default=16)
    parser.add_argument("--cell", type=int, default=160)
    parser.add_argument("--icon-size", type=int, default=112)
    parser.add_argument("--label-height", type=int, default=28)
    parser.add_argument("--no-labels", action="store_true")
    return parser.parse_args()


def load_rows(wiki: Path) -> list[dict[str, str]]:
    with wiki.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    rows.sort(key=lambda row: (row["sheet"], int(row["slot"])))
    return rows


def load_font(size: int) -> ImageFont.ImageFont:
    for path in (
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def main() -> None:
    args = parse_args()
    rows = load_rows(args.wiki)
    label_h = 0 if args.no_labels else args.label_height
    rows_count = (len(rows) + args.cols - 1) // args.cols
    width = args.cols * args.cell
    height = rows_count * (args.cell + label_h)
    canvas = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(canvas)
    font = load_font(18)

    for index, row in enumerate(rows):
        x = (index % args.cols) * args.cell
        y = (index // args.cols) * (args.cell + label_h)
        if (index // args.cols) % 2 == 1:
            draw.rectangle((x, y, x + args.cell, y + args.cell + label_h), fill=(250, 250, 250))

        icon_path = args.icons_dir / f"{row['slug']}.png"
        icon = Image.open(icon_path).convert("RGBA").resize(
            (args.icon_size, args.icon_size),
            Image.Resampling.NEAREST,
        )
        canvas.paste(
            icon,
            (x + (args.cell - args.icon_size) // 2, y + 12),
            icon,
        )
        if not args.no_labels:
            draw.text((x + 8, y + args.cell - 30), row["slug"][:18], fill=(35, 35, 40), font=font)
        draw.rectangle((x, y, x + args.cell - 1, y + args.cell + label_h - 1), outline=(230, 230, 235), width=1)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.out)
    print(f"wrote {args.out} ({len(rows)} icons)")


if __name__ == "__main__":
    main()
