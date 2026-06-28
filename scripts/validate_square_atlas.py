#!/usr/bin/env python3
"""Check a generated 4x4 sprite atlas and report the crop plan."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError as exc:  # pragma: no cover - environment guard
    raise SystemExit("Pillow is required: install pillow or use the imagegen chroma-key environment") from exc


def next_multiple(value: int, factor: int) -> int:
    remainder = value % factor
    return value if remainder == 0 else value + factor - remainder


def split_padding(total: int) -> tuple[int, int]:
    before = total // 2
    return before, total - before


def build_cells(cell_size: int) -> list[dict]:
    cells = []
    for index in range(16):
        row, col = divmod(index, 4)
        left = col * cell_size
        top = row * cell_size
        cells.append(
            {
                "cell": f"{index + 1:02d}",
                "row": row,
                "col": col,
                "left": left,
                "top": top,
                "right": left + cell_size,
                "bottom": top + cell_size,
            }
        )
    return cells


def build_report(path: Path, tolerance: float = 0.02) -> dict:
    with Image.open(path) as image:
        width, height = image.size

    aspect_ratio = width / height if height else 0
    is_square = width == height
    near_square = height > 0 and abs(aspect_ratio - 1.0) <= tolerance
    divisible = width % 4 == 0 and height % 4 == 0
    direct_crop = is_square and divisible
    accepted = is_square or near_square

    target_size = next_multiple(max(width, height), 4) if accepted else None
    cell_size = target_size // 4 if target_size else None
    pad_width = (target_size - width) if target_size else None
    pad_height = (target_size - height) if target_size else None
    pad_left, pad_right = split_padding(pad_width) if pad_width is not None else (None, None)
    pad_top, pad_bottom = split_padding(pad_height) if pad_height is not None else (None, None)

    warning = None
    if accepted and not direct_crop:
        warning = (
            "Atlas is accepted, but normalize to a square size divisible by 4 "
            "before cropping. Verify visually that the image is a true 4x4 grid."
        )

    return {
        "path": str(path),
        "width": width,
        "height": height,
        "aspectRatio": aspect_ratio,
        "requestedGrid": "4x4",
        "isSquare": is_square,
        "nearSquare": near_square,
        "aspectTolerance": tolerance,
        "divisibleBy4": divisible,
        "accepted": accepted,
        "acceptedForDirectCrop": direct_crop,
        "acceptedForNormalizeThenCrop": accepted and not direct_crop,
        "coordinatesFor": "original" if direct_crop else "normalized" if accepted else None,
        "targetWidth": target_size,
        "targetHeight": target_size,
        "cellSize": cell_size,
        "cells": build_cells(cell_size) if cell_size else [],
        "normalizationPlan": None
        if direct_crop or not accepted
        else {
            "method": "pad-or-resize-to-square-multiple-of-4",
            "targetWidth": target_size,
            "targetHeight": target_size,
            "padLeft": pad_left,
            "padRight": pad_right,
            "padTop": pad_top,
            "padBottom": pad_bottom,
        },
        "warning": warning,
        "error": None
        if accepted
        else "Atlas must be square or visually near-square before 4x4 atlas cropping.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a generated 4x4 sprite atlas.")
    parser.add_argument("atlas", type=Path, help="Path to the generated atlas image.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    parser.add_argument("--out", type=Path, help="Optional path to write the JSON report.")
    parser.add_argument(
        "--tolerance",
        type=float,
        default=0.02,
        help="Allowed aspect-ratio distance from 1.0 for near-square generated images.",
    )
    args = parser.parse_args()

    if not args.atlas.exists():
        print(f"Atlas not found: {args.atlas}", file=sys.stderr)
        return 2

    report = build_report(args.atlas, tolerance=args.tolerance)
    text = json.dumps(report, ensure_ascii=False, indent=2)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")

    if args.json:
        print(text)
    elif report["acceptedForDirectCrop"]:
        print(f"OK direct 4x4 atlas: {report['width']}x{report['height']} cell={report['cellSize']}")
    elif report["acceptedForNormalizeThenCrop"]:
        print(
            "OK normalize-then-crop atlas: "
            f"{report['width']}x{report['height']} -> "
            f"{report['targetWidth']}x{report['targetHeight']} cell={report['cellSize']}"
        )
    else:
        print(f"INVALID atlas: {report['width']}x{report['height']} is not square or near-square")

    return 0 if report["accepted"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
