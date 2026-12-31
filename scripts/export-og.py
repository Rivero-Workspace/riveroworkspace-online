#!/usr/bin/env python3
"""Export assets/og-hny-2027.svg to assets/og-hny-2027.jpg (exact 1200x630 px, < 300 KB).

Supported SVG rasterizers (checked automatically in order):
  1. Google Chrome / Chromium headless (--headless=new --screenshot)
  2. rsvg-convert (librsvg)
  3. inkscape
  4. cairosvg (Python package)

Requires Pillow (`pip install pillow`) to convert PNG -> optimized JPEG.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "og-hny-2027.svg"
JPG_PATH = ROOT / "assets" / "og-hny-2027.jpg"
TARGET_WIDTH = 1200
TARGET_HEIGHT = 630
MAX_BYTES = 300 * 1024


def find_chrome() -> str | None:
    for name in (
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
    ):
        found = shutil.which(name)
        if found:
            return found
    mac_chrome = Path(
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    )
    if mac_chrome.exists():
        return str(mac_chrome)
    return None


def render_with_chrome(chrome_bin: str, svg_path: Path, png_path: Path) -> None:
    svg_markup = svg_path.read_text(encoding="utf-8")
    # Wrap SVG inside a zero-margin HTML document so Chrome renders exact pixel dimensions
    # and can load Google Fonts if network access is available.
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Plus+Jakarta+Sans:wght@300;400;500&display=swap" rel="stylesheet" />
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    html, body {{
      width: {TARGET_WIDTH}px;
      height: {TARGET_HEIGHT}px;
      overflow: hidden;
      background: #070A11;
    }}
    svg {{
      display: block;
      width: {TARGET_WIDTH}px;
      height: {TARGET_HEIGHT}px;
    }}
  </style>
</head>
<body>
{svg_markup}
</body>
</html>
"""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", delete=False, encoding="utf-8"
    ) as tmp:
        tmp.write(html)
        html_path = Path(tmp.name)

    try:
        cmd = [
            chrome_bin,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--force-device-scale-factor=2",
            f"--window-size={TARGET_WIDTH},{TARGET_HEIGHT}",
            "--virtual-time-budget=6000",
            f"--screenshot={png_path}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    finally:
        if html_path.exists():
            html_path.unlink()


def render_with_rsvg(rsvg_bin: str, svg_path: Path, png_path: Path) -> None:
    subprocess.run(
        [
            rsvg_bin,
            "--width",
            str(TARGET_WIDTH * 2),
            "--height",
            str(TARGET_HEIGHT * 2),
            "--output",
            str(png_path),
            str(svg_path),
        ],
        check=True,
    )


def render_with_inkscape(inkscape_bin: str, svg_path: Path, png_path: Path) -> None:
    subprocess.run(
        [
            inkscape_bin,
            str(svg_path),
            "--export-type=png",
            f"--export-filename={png_path}",
            f"--export-width={TARGET_WIDTH * 2}",
            f"--export-height={TARGET_HEIGHT * 2}",
        ],
        check=True,
    )


def render_with_cairosvg(svg_path: Path, png_path: Path) -> None:
    import cairosvg  # type: ignore

    cairosvg.svg2png(
        url=str(svg_path),
        write_to=str(png_path),
        output_width=TARGET_WIDTH * 2,
        output_height=TARGET_HEIGHT * 2,
    )


def rasterize_svg(svg_path: Path, png_path: Path) -> str:
    chrome = find_chrome()
    if chrome:
        render_with_chrome(chrome, svg_path, png_path)
        return f"Chrome ({chrome})"

    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        render_with_rsvg(rsvg, svg_path, png_path)
        return "rsvg-convert"

    inkscape = shutil.which("inkscape")
    if inkscape:
        render_with_inkscape(inkscape, svg_path, png_path)
        return "inkscape"

    try:
        render_with_cairosvg(svg_path, png_path)
        return "cairosvg"
    except ImportError as exc:
        raise RuntimeError(
            "Tidak ditemukan rasterizer SVG. Instal Google Chrome/Chromium, "
            "librsvg (rsvg-convert), Inkscape, atau cairosvg."
        ) from exc


def save_optimized_jpeg(png_path: Path, jpg_path: Path) -> tuple[int, int]:
    with Image.open(png_path) as raw:
        rgb = raw.convert("RGB")
        if rgb.size != (TARGET_WIDTH, TARGET_HEIGHT):
            # Crop defensively if browser added chrome/height mismatch, otherwise downsample cleanly
            if rgb.width >= TARGET_WIDTH and rgb.height >= TARGET_HEIGHT:
                expected_ratio = TARGET_WIDTH / TARGET_HEIGHT
                actual_ratio = rgb.width / rgb.height
                if abs(actual_ratio - expected_ratio) > 0.01:
                    target_h = int(round(rgb.width / expected_ratio))
                    rgb = rgb.crop((0, 0, rgb.width, min(target_h, rgb.height)))
            rgb = rgb.resize((TARGET_WIDTH, TARGET_HEIGHT), Image.Resampling.LANCZOS)

        for quality in (92, 88, 84, 80, 76, 72):
            rgb.save(
                jpg_path,
                format="JPEG",
                quality=quality,
                optimize=True,
                progressive=True,
                subsampling=0 if quality >= 88 else 2,
            )
            size = jpg_path.stat().st_size
            if size <= MAX_BYTES:
                return size, quality

        return jpg_path.stat().st_size, 72


def main() -> int:
    if not SVG_PATH.exists():
        print(f"Error: {SVG_PATH} tidak ditemukan.", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmpdir:
        png_path = Path(tmpdir) / "og-hny-2027.png"
        renderer = rasterize_svg(SVG_PATH, png_path)
        size_bytes, quality = save_optimized_jpeg(png_path, JPG_PATH)

    with Image.open(JPG_PATH) as check:
        width, height = check.size

    print(f"Renderer : {renderer}")
    print(f"Output   : {os.path.relpath(JPG_PATH, ROOT)}")
    print(f"Dimensi  : {width}x{height} px")
    print(f"Ukuran   : {size_bytes / 1024:.1f} KB (JPEG quality={quality})")
    if (width, height) != (TARGET_WIDTH, TARGET_HEIGHT):
        print("Peringatan: dimensi tidak sesuai 1200x630!", file=sys.stderr)
        return 1
    if size_bytes > MAX_BYTES:
        print("Peringatan: ukuran melebihi 300 KB!", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
