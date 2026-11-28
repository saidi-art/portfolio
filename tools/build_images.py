#!/usr/bin/env python3
"""Build responsive image variants for the portfolio.

Drop a replacement render into images/src/ under the same file name and run:

    python3 tools/build_images.py

Each source is written to images/<name>-<width>.{avif,webp,jpg} at the 1x and
2x widths listed below. The HTML slots have a fixed aspect-ratio and
object-fit: cover, so a new render with a different crop still fits the
layout. If a source is narrower than a target width, it is not upscaled.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "images" / "src"
OUT = ROOT / "images"

# name -> (1x width, 2x width), sized to the slot each image fills at 1280px.
VARIANTS = {
    "alpha_water_curtain_hall": (900, 1800),  # full width, Fig. 01
    "alpha_ring_plunge": (900, 1800),         # full width, Fig. A.01
    "alpha_genius_loci_plan": (800, 1600),    # 7 columns, Fig. A.02
    "alpha_funnel_entry": (600, 900),         # 5 columns, Fig. A.03
    "portrait_yacine": (360, 720),            # 360px max, Fig. 03
}


def main() -> None:
    for name, widths in VARIANTS.items():
        src = SRC / f"{name}.jpg"
        im = Image.open(src).convert("RGB")
        for w in widths:
            w = min(w, im.width)
            h = round(im.height * w / im.width)
            r = im if w == im.width else im.resize((w, h), Image.LANCZOS)
            base = OUT / f"{name}-{w}"
            r.save(f"{base}.jpg", quality=82, optimize=True, progressive=True)
            r.save(f"{base}.webp", quality=78, method=6)
            r.save(f"{base}.avif", quality=55)
            print(f"{name}-{w}: {w}x{h}")


if __name__ == "__main__":
    main()
