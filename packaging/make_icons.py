"""Generate the app icons (PNG, macOS .icns, Windows .ico) from code.

Run once whenever the design changes; the generated files are committed so the
release builds never need Pillow or macOS tools to recreate them:

    pip install pillow
    python packaging/make_icons.py
"""

import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "icons")
S = 1024  # master canvas size

BLUE = (91, 206, 250)
PINK = (245, 169, 184)
NAVY = (31, 42, 68)
WHITE = (255, 255, 255)


def _gradient(size, top, bottom):
    """Return a diagonal two-colour gradient image."""
    grad = Image.new("RGB", (size, size))
    px = grad.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom))
    return grad


def _card(draw, box, radius, header_h, cells):
    """Draw one calendar card with a navy header, binder rings and a day grid."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius, fill=WHITE)
    draw.rounded_rectangle((x0, y0, x1, y0 + header_h), radius, fill=NAVY)
    draw.rectangle((x0, y0 + header_h - radius, x1, y0 + header_h), fill=NAVY)
    ring_w, ring_h = 34, 90
    for cx in (x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.7):
        draw.rounded_rectangle(
            (cx - ring_w / 2, y0 - ring_h / 2, cx + ring_w / 2, y0 + ring_h / 2),
            ring_w / 2, fill=(225, 232, 240), outline=NAVY, width=8,
        )
    if not cells:
        return
    cols, rows = 4, 3
    pad = (x1 - x0) * 0.11
    gx0, gy0 = x0 + pad, y0 + header_h + pad * 0.9
    gx1, gy1 = x1 - pad, y1 - pad
    cw = (gx1 - gx0) / cols
    ch = (gy1 - gy0) / rows
    for r in range(rows):
        for c in range(cols):
            fill = PINK if (r, c) in cells else (214, 224, 236)
            m = cw * 0.14
            draw.rounded_rectangle(
                (gx0 + c * cw + m, gy0 + r * ch + m, gx0 + (c + 1) * cw - m, gy0 + (r + 1) * ch - m),
                14, fill=fill,
            )


def make_master():
    """Draw the 1024 px master icon on a transparent canvas."""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Rounded-square tile following Apple's icon grid (824 px body, 100 px margin).
    tile = _gradient(S, BLUE, PINK).convert("RGBA")
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((100, 100, 924, 924), 185, fill=255)
    img.paste(tile, (0, 0), mask)

    # Two faded back cards (the files being merged) behind the merged front card.
    for box, angle, alpha in (((250, 210, 690, 580), 9, 0.5), ((334, 270, 774, 640), -7, 0.75)):
        layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        _card(ImageDraw.Draw(layer), box, 48, 110, None)
        layer.putalpha(layer.getchannel("A").point(lambda a, k=alpha: round(a * k)))
        center = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        img.alpha_composite(layer.rotate(angle, resample=Image.BICUBIC, center=center))

    _card(ImageDraw.Draw(img), (262, 360, 762, 800), 52, 124, {(0, 1), (1, 3), (2, 0), (2, 2)})
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    master = make_master()
    master.save(os.path.join(OUT, "icon.png"))

    master.save(
        os.path.join(OUT, "icon.ico"),
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )

    if sys.platform == "darwin" and shutil.which("iconutil"):
        with tempfile.TemporaryDirectory() as tmp:
            iconset = os.path.join(tmp, "icon.iconset")
            os.makedirs(iconset)
            for base in (16, 32, 128, 256, 512):
                for scale in (1, 2):
                    px = base * scale
                    suffix = "" if scale == 1 else "@2x"
                    master.resize((px, px), Image.LANCZOS).save(
                        os.path.join(iconset, f"icon_{base}x{base}{suffix}.png")
                    )
            subprocess.run(
                ["iconutil", "-c", "icns", iconset, "-o", os.path.join(OUT, "icon.icns")],
                check=True,
            )
    else:
        print("Skipped icon.icns (needs macOS iconutil).")
    print(f"Icons written to {OUT}")


if __name__ == "__main__":
    main()
