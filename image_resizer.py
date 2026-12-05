#!/usr/bin/env python3
"""Resize images by width, height, box or percentage.

Project #30 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}


def target_size(
    width: int,
    height: int,
    target_width: int | None = None,
    target_height: int | None = None,
    percent: float | None = None,
) -> tuple[int, int]:
    """Work out the output size while preserving aspect ratio."""
    if percent is not None:
        if percent <= 0:
            raise ValueError("percent must be greater than 0")
        return max(1, round(width * percent / 100)), max(1, round(height * percent / 100))

    if target_width and target_height:
        ratio = min(target_width / width, target_height / height)
        return max(1, round(width * ratio)), max(1, round(height * ratio))

    if target_width:
        ratio = target_width / width
        return target_width, max(1, round(height * ratio))

    if target_height:
        ratio = target_height / height
        return max(1, round(width * ratio)), target_height

    raise ValueError("Provide --width, --height or --percent")


def resize_image(
    source: str | Path,
    destination: str | Path,
    width: int | None = None,
    height: int | None = None,
    percent: float | None = None,
    quality: int = 85,
    format: str | None = None,
) -> Path:
    """Resize ``source`` and save it to ``destination``."""
    source = Path(source)
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(source) as image:
        image = image.convert("RGB") if image.mode in ("RGBA", "P") and (format or destination.suffix).lower() in (".jpg", ".jpeg") else image
        size = target_size(image.width, image.height, width, height, percent)
        resized = image.resize(size, Image.Resampling.LANCZOS)

        chosen = (format or destination.suffix.lstrip(".") or "PNG").upper()
        if chosen == "JPG":
            chosen = "JPEG"

        save_kwargs = {"format": chosen}
        if chosen in ("JPEG", "WEBP"):
            save_kwargs["quality"] = max(1, min(100, quality))
        resized.save(destination, **save_kwargs)

    return destination


def collect_images(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted(p for p in path.iterdir() if p.suffix.lower() in SUPPORTED and p.is_file())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Resize one image or a folder of images.")
    parser.add_argument("input", help="Image file or folder")
    parser.add_argument("-o", "--output", help="Output file for a single image")
    parser.add_argument("--output-dir", help="Output folder for batch mode")
    parser.add_argument("--width", type=int, help="Target width")
    parser.add_argument("--height", type=int, help="Target height")
    parser.add_argument("--percent", type=float, help="Scale by percentage")
    parser.add_argument("--quality", type=int, default=85, help="JPEG/WebP quality (default: 85)")
    parser.add_argument("--format", choices=["JPEG", "PNG", "WEBP"], help="Force output format")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.input)

    if not source.exists():
        print(f"Input not found: {source}", file=sys.stderr)
        return 2

    images = collect_images(source)
    if not images:
        print("No supported images found.", file=sys.stderr)
        return 2

    if len(images) > 1 or source.is_dir():
        if not args.output_dir:
            print("Batch mode needs --output-dir.", file=sys.stderr)
            return 2
        out_dir = Path(args.output_dir)
        for image in images:
            suffix = Path(image.name).suffix
            destination = out_dir / (image.stem + suffix)
            resize_image(image, destination, args.width, args.height, args.percent, args.quality, args.format)
            print(f"{image.name} -> {destination}")
    else:
        destination = args.output or source.with_name(source.stem + "-resized" + source.suffix)
        resize_image(images[0], destination, args.width, args.height, args.percent, args.quality, args.format)
        print(f"{images[0].name} -> {destination}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())