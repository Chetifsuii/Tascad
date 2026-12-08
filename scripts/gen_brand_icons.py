"""Rasterise the Tascad mark, drawn from the same geometry as assets/logo.svg.

Pillow cannot read SVG, and no SVG rasteriser is installed, so the shapes are
reproduced here at 4x and downsampled. Keep the numbers in step with
assets/logo.svg: it is the source the application embeds at compile time.
"""
from __future__ import annotations

import pathlib

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]

BG = (28, 36, 48, 255)        # #1C2430 -> theme page
ACCENT = (50, 125, 232, 255)  # #327DE8 -> theme primary
WHITE = (255, 255, 255, 255)  # -> theme text

S = 920
SS = 4
RADIUS = 196


def render(edge: int, *, square: bool = False) -> Image.Image:
    n = edge * SS
    k = n / S
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    if square:
        d.rectangle((0, 0, n, n), fill=BG)
    else:
        d.rounded_rectangle((0, 0, n - 1, n - 1), radius=round(RADIUS * k), fill=BG)

    def box(x0, y0, x1, y1):
        return (round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k))

    d.rectangle(box(352, 628, 568, 728), fill=ACCENT)
    d.rectangle(box(176, 196, 744, 320), fill=WHITE)
    d.rectangle(box(398, 196, 522, 628), fill=WHITE)

    return im.resize((edge, edge), Image.LANCZOS)


SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="920" height="920" viewBox="0 0 920 920">
<rect width="920" height="920" rx="196" fill="#1C2430"/>
<path d="M352 628 H568 V728 H352 Z" fill="#327DE8"/>
<path d="M176 196 H744 V320 H176 Z" fill="white"/>
<path d="M398 196 H522 V628 H398 Z" fill="white"/>
</svg>
"""

ICO_SIZES = (16, 32, 48, 64, 128, 256)


def write_ico(path: pathlib.Path) -> None:
    frames = [render(e) for e in ICO_SIZES]
    path.parent.mkdir(parents=True, exist_ok=True)
    frames[-1].save(
        path, format="ICO", sizes=[(e, e) for e in ICO_SIZES], append_images=frames[:-1]
    )


def main() -> None:
    (ROOT / "site" / "favicon.svg").write_text(SVG, encoding="utf-8")

    write_ico(ROOT / "packaging" / "windows" / "AppIcon.ico")
    write_ico(ROOT / "site" / "favicon.ico")

    render(96).save(ROOT / "site" / "favicon.png", optimize=True)
    render(192).save(ROOT / "site" / "icon-192.png", optimize=True)
    render(512).save(ROOT / "site" / "icon-512.png", optimize=True)
    # iOS masks the tile itself; a pre-rounded corner would show as a dark rim.
    render(180, square=True).convert("RGB").save(
        ROOT / "site" / "apple-touch-icon.png", optimize=True
    )

    for name, edge in (
        ("packaging/windows/AppIcon.ico", 256),
        ("site/favicon.ico", 256),
        ("site/favicon.png", 96),
        ("site/icon-192.png", 192),
        ("site/icon-512.png", 512),
        ("site/apple-touch-icon.png", 180),
    ):
        print(f"  {name:<32} {edge}x{edge}")


if __name__ == "__main__":
    main()
