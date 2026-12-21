"""Season's greeting emailer: slices source/design.png (1120px, shown at 560px)
into compressed JPGs and writes index.html (staging URLs) and live/index.html
(nasscom.in URLs). Re-run after changing the design or the cut points."""
import os, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "seasons-greeting"
STAGING = "https://nasscom-assets.demoserver.co.in/emailer/2026/dec/%s/images/" % NAME
LIVE = "https://nasscom.in/sites/default/files/uploads/mailers/2026/%s/images/" % NAME
WIDTH = 560
LINK = "https://nasscom.in/"
# Cut rows (source px), chosen in the gaps between text lines.
CUTS = [0, 580, 1355, 1545, 1860, 2160]
ALTS = [
    "Season's Greetings 2027",
    "As 2026 draws to a close, we want to thank you for being an essential part of our journey this year. "
    "Your trust, collaboration, and dedication have made all the difference. We hope this holiday season "
    "provides you with a well-deserved opportunity to rest, recharge, and enjoy time with family and friends.",
    "Wishing you a joyful holiday season and a prosperous 2027.",
    "Warm regards, Rajesh Nambiar, President",
    "Nasscom",
]

src = Image.open(os.path.join(HERE, "source", "design.png")).convert("RGBA")
flat = Image.new("RGBA", src.size, (255, 255, 255, 255))
flat.alpha_composite(src)  # rounded corners onto the white page
flat = flat.convert("RGB")
img_dir = os.path.join(HERE, "images")
os.makedirs(img_dir, exist_ok=True)

rows = []
for i, (top, bottom) in enumerate(zip(CUTS, CUTS[1:]), 1):
    fn = "slice-%d.jpg" % i
    flat.crop((0, top, src.width, bottom)).save(
        os.path.join(img_dir, fn), "JPEG", quality=80, optimize=True, progressive=True, subsampling=0)
    h = round((bottom - top) * WIDTH / src.width)
    rows.append((fn, h, ALTS[i - 1], i == len(CUTS) - 1))

def html(base):
    cells = []
    # No height attribute: Outlook iOS keeps it while width shrinks, stretching slices.
    for fn, h, alt, link in rows:
        img = ('<img src="%s%s" width="%d" alt="%s" border="0" '
               'style="display:block;width:100%%;max-width:%dpx;height:auto;border:0;outline:none;'
               'text-decoration:none;font-family:Arial,sans-serif;font-size:16px;color:#7a0a1c;">'
               % (base, fn, WIDTH, alt.replace('"', "&quot;"), WIDTH))
        if link:
            img = '<a href="%s" target="_blank" style="display:block;">%s</a>' % (LINK, img)
        cells.append('<tr><td align="center" style="padding:0;font-size:0;line-height:0;">%s</td></tr>' % img)
    return """<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<title>Season's Greetings from Nasscom</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>body{margin:0;padding:0;}img{-ms-interpolation-mode:bicubic;}</style>
</head>
<body style="margin:0;padding:0;background-color:#ffffff;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;">Wishing you a joyful holiday season and a prosperous 2027.</div>
<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="background-color:#ffffff;">
<tr><td align="center" style="padding:20px 10px;">
<!--[if mso]><table role="presentation" width="%d" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" style="max-width:%dpx;">
%s
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
""" % (WIDTH, WIDTH, "\n".join(cells))

open(os.path.join(HERE, "index.html"), "w").write(html(STAGING))
live = os.path.join(HERE, "live")
shutil.rmtree(live, ignore_errors=True)
shutil.copytree(img_dir, os.path.join(live, "images"))
open(os.path.join(live, "index.html"), "w").write(html(LIVE))
for fn, *_ in rows:
    print(fn, os.path.getsize(os.path.join(img_dir, fn)) // 1024, "KB")
