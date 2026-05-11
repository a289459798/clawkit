#!/usr/bin/env python3
"""
Concatenate ordered screenshots into one image for README.

Usage (no venv needed):
  cd /path/to/clawkit
  uv run --with pillow scripts/stitch_screenshots.py

Place sources under assets/screenshots/raw/ as 01.png, 02.png, ... (any *.png/*.jpg/*.jpeg/*.webp).
Output: assets/screenshots/preview.png (overwritten).
"""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}


def collect_images(raw_dir: Path) -> list[Path]:
    files = [p for p in raw_dir.iterdir() if p.is_file() and p.suffix.lower() in SUFFIXES]
    files.sort(key=lambda p: (p.name.lower(), str(p)))
    return files


def resize_to_width(im: Image.Image, width: int) -> Image.Image:
    if im.width == width:
        return im
    ratio = width / im.width
    new_h = max(1, int(round(im.height * ratio)))
    return im.resize((width, new_h), Image.Resampling.LANCZOS)


def stitch_vertical(images: list[Image.Image], gap: int, bg: tuple[int, int, int]) -> Image.Image:
    max_w = max(im.width for im in images)
    normed = [resize_to_width(im, max_w) for im in images]
    total_h = sum(im.height for im in normed) + gap * (len(normed) - 1)
    out = Image.new("RGB", (max_w, total_h), bg)
    y = 0
    for i, im in enumerate(normed):
        if im.mode in ("RGBA", "P"):
            im = im.convert("RGB")
        x_off = (max_w - im.width) // 2
        out.paste(im, (x_off, y))
        y += im.height
        if i < len(normed) - 1:
            y += gap
    return out


def stitch_horizontal(images: list[Image.Image], gap: int, bg: tuple[int, int, int]) -> Image.Image:
    max_h = max(im.height for im in images)
    scaled: list[Image.Image] = []
    for im in images:
        if im.height != max_h:
            ratio = max_h / im.height
            new_w = max(1, int(round(im.width * ratio)))
            im = im.resize((new_w, max_h), Image.Resampling.LANCZOS)
        if im.mode in ("RGBA", "P"):
            im = im.convert("RGB")
        scaled.append(im)
    total_w = sum(im.width for im in scaled) + gap * (len(scaled) - 1)
    out = Image.new("RGB", (total_w, max_h), bg)
    x = 0
    for i, im in enumerate(scaled):
        y_off = (max_h - im.height) // 2
        out.paste(im, (x, y_off))
        x += im.width
        if i < len(scaled) - 1:
            x += gap
    return out


def parse_bg(s: str) -> tuple[int, int, int]:
    s = s.strip()
    if s.startswith("#"):
        s = s[1:]
    if len(s) == 6:
        r = int(s[0:2], 16)
        g = int(s[2:4], 16)
        b = int(s[4:6], 16)
        return (r, g, b)
    raise SystemExit(f"Invalid --bg {s!r}; use #RRGGBB")


def normalize_width_cap(images: list[Image.Image], max_width: int | None) -> list[Image.Image]:
    if not max_width:
        return images
    cap = min(max_width, max(im.width for im in images))
    return [resize_to_width(im, cap) for im in images]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description="Stitch screenshots for ClawKit README.")
    ap.add_argument(
        "--raw",
        type=Path,
        default=root / "assets" / "screenshots" / "raw",
        help="Directory containing source images",
    )
    ap.add_argument(
        "--out",
        type=Path,
        default=root / "assets" / "screenshots" / "preview.png",
        help="Output PNG path",
    )
    ap.add_argument(
        "--direction",
        choices=("vertical", "horizontal"),
        default="vertical",
    )
    ap.add_argument("--gap", type=int, default=16, help="Pixels between images")
    ap.add_argument("--bg", default="#1e1e1e", help="Gap/letter background #RRGGBB")
    ap.add_argument(
        "--max-width",
        type=int,
        default=None,
        help="If set, scale all images to this width (or smaller if already narrower)",
    )
    args = ap.parse_args()

    raw_dir = args.raw.resolve()
    if not raw_dir.is_dir():
        raise SystemExit(f"Missing raw directory: {raw_dir}")

    paths = collect_images(raw_dir)
    if not paths:
        raise SystemExit(f"No images found in {raw_dir} (use .png/.jpg/.jpeg/.webp)")

    images = [Image.open(p).copy() for p in paths]
    images = normalize_width_cap(images, args.max_width)
    bg = parse_bg(args.bg)
    if args.direction == "vertical":
        out = stitch_vertical(images, args.gap, bg)
    else:
        out = stitch_horizontal(images, args.gap, bg)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    out.save(args.out, format="PNG", optimize=True)
    print(f"Wrote {args.out} ({out.width}x{out.height}) from {len(paths)} file(s)")


if __name__ == "__main__":
    main()
