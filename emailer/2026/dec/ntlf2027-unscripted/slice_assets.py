"""Cuts the hero, session photos, buttons and footer icons out of the 2x PNG export of the Figma frame.

Only needed when one of those changes in Figma. Export frame 19985-3040 as PNG at 2x, then:
    python3 slice_assets.py <export.png> && python3 build.py
(and bump VERSION in build.py)
"""
import os
import sys

from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
PHOTOS = {  # name: (left, top) in Figma px, each 295 x 200
    "debates": (20.5, 1297), "tech-in-action": (335.5, 1297),
    "masterclasses": (20.5, 1662), "ask-me-anything": (335.5, 1662),
}
BUTTONS = {  # name: (left, top, width) in Figma px, each 75 high
    "btn-register-for-ntlf": (163.5, 2032, 324),
    "btn-register-now": (163.5, 4030.5, 324),
}
VISIT = (172, 4935, 307, 75)  # outline button; the pink inside is made transparent
FOOTER = {  # name: (left, top, width, height, colour) in Figma px, on the red footer
    "nasscom-logo-cream": (195, 5419.6, 260, 38, (239, 235, 226)),
    "prime_twitter": (211.5, 5534, 29, 29, (255, 255, 255)),
    "mdi_linkedin": (252.5, 5529, 39, 39, (232, 232, 232)),
    "fe_facebook": (303.5, 5531, 35, 35, (232, 232, 232)),
    "ri_instagram-fill": (350.5, 5530.5, 36, 36, (232, 232, 232)),
    "mdi_youtube": (398.5, 5528.5, 40, 40, (232, 232, 232)),
}
RED = (195, 53, 49)


def crop(im, x, y, w, h):
    return im.crop((round(x * 2), round(y * 2), round((x + w) * 2), round((y + h) * 2)))


def save(im, name, **kw):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, optimize=True, **kw)
    print(name, im.size, os.path.getsize(path) // 1024, "KB")


def main():
    im = Image.open(sys.argv[1]).convert("RGB")
    assert im.size == (1300, 11178), im.size
    im.paste(im.crop((0, 1, 1300, 2)), (0, 0))  # the export has a pale hairline on its first row
    save(crop(im, 0, 0, 650, 838), "hero-full.jpg", quality=66, progressive=True)
    for name, (x, y) in PHOTOS.items():
        save(crop(im, x, y, 295, 200), f"sessions/{name}.jpg", quality=72, progressive=True)
    for name, (x, y, w) in BUTTONS.items():
        b = crop(im, x, y, w, 75).convert("RGBA")
        # Transparent outside the pill, so dark-mode backgrounds don't show a box around it.
        k = 4
        mask = Image.new("L", (b.width * k, b.height * k), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, b.width * k - 1, b.height * k - 1], radius=75 * k, fill=255)
        b.putalpha(mask.resize(b.size, Image.LANCZOS))
        save(b, f"{name}.png")
    g = crop(im, *VISIT).getchannel("G")  # red outline (53) on pink (221)
    out = Image.new("RGBA", g.size, RED)
    out.putalpha(g.point([max(0, min(255, round((221 - v) * 255 / (221 - RED[1])))) for v in range(256)]))
    save(out, "btn-visit.png")
    for name, (x, y, w, h, color) in FOOTER.items():
        # Green runs from the red background to the icon colour, so it gives the transparency.
        g = crop(im, x, y, w, h).getchannel("G")
        lo, hi = RED[1], color[1]
        alpha = g.point([max(0, min(255, round((v - lo) * 255 / (hi - lo)))) for v in range(256)])
        out = Image.new("RGBA", g.size, color)
        out.putalpha(alpha)
        save(out, f"{name}.png")


if __name__ == "__main__":
    main()
