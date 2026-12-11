#!/usr/bin/env python3
"""
Build a nasscom anniversary emailer from a plain-text content file.

    python build.py content.txt

Writes  emailer/<year>/<mon>/<folder>/index.html  (staging URLs), a live/
copy of it with the client's nasscom.in URLs for FTP upload, and the header image
(images/header.jpg: background, title, round photo, name and years drawn in one
picture, so it looks identical in every client, including classic Outlook).
Needs Python 3.8+ and Pillow (python -m pip install pillow).
See README.md in this folder for the content file format.
"""
import datetime
import html
import re
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    sys.exit("ERROR: this script needs Pillow to draw the header image.\n"
             "Install it once with:  python -m pip install pillow")

HERE = Path(__file__).resolve().parent
EMAILER_ROOT = HERE.parent.parent            # .../emailer
STAGING = "https://nasscom-assets.demoserver.co.in"  # where the repo is served
ASSETS_URL = STAGING + "/emailer/assets/anniversary"
# Client's server (files are uploaded there by FTP after approval)
LIVE_BASE = "https://nasscom.in/sites/default/files/uploads/mailers"
LIVE_ASSETS_URL = LIVE_BASE + "/assets/anniversary"
ASSETS_DIR = EMAILER_ROOT / "assets" / "anniversary"
FONT_REGULAR = HERE / "fonts" / "Lexend-Regular.ttf"
FONT_BOLD = HERE / "fonts" / "Lexend-Bold.ttf"

# Dominant colour of each header image, shown while images load or if blocked.
HEADER_COLORS = {1: "#7b3420", 2: "#3b3e3c", 3: "#433633", 4: "#482c26"}
MARKER = re.compile(r"<!-- anniversary-template header:(\d) built:([\d\-T:]+) -->")

DEFAULT_TAGLINE = "A heartfelt thank you for all you do"


def fail(msg):
    sys.exit("ERROR: " + msg)


def tidy(text, notes):
    """Fix the spacing slips that keep showing up in pasted copy."""
    before = text
    text = text.replace(" ", " ")
    text = re.sub(r"[ \t]+", " ", text).strip()
    text = re.sub(r" +([,.;:!?])", r"\1", text)          # "years , Over" -> "years, Over"
    text = re.sub(r",(?=[A-Za-z])", ", ", text)          # "a,b" -> "a, b"
    if text != before.strip():
        notes.append(f'  tidied: "{before.strip()[:60]}..."')
    return text


def esc(text):
    return html.escape(text, quote=True).encode("ascii", "xmlcharrefreplace").decode()


def parse(path):
    raw = Path(path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    parts = [p.strip() for p in re.split(r"^\s*---\s*$", raw, flags=re.M)]
    head, blocks = parts[0], [p for p in parts[1:] if p]
    meta = {}
    for line in head.splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            if ":" not in line:
                fail(f'header line needs "key: value": {line!r}')
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip()
    messages = []
    for b in blocks:
        lines = [l.rstrip() for l in b.splitlines()]
        sig_idx = max((i for i, l in enumerate(lines) if re.match(r"^\s*[-–—]\s+\S", l)), default=None)
        if sig_idx is None:
            fail("each message block must end with a signature line starting with '- '\n" + b[:200])
        signature = re.sub(r"^\s*[-–—]\s+", "", lines[sig_idx])
        body = "\n".join(lines[:sig_idx]).strip()
        paras = [re.sub(r"\s*\n\s*", " ", p) for p in re.split(r"\n\s*\n", body) if p.strip()]
        messages.append((paras, signature))
    return meta, messages


def square_photo(src):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = 0 if h > w else (h - side) // 2      # portrait: keep the top (the face)
    if side < 300:
        print(f"WARNING: photo is only {w}x{h}px, it may look soft. Use 600x600px or larger.")
    return im.crop((left, top, left + side, top + side))


# Colour tints from Figma, layered under the 30% black overlay.
# Header 4 (fireworks): rgba(201, 55, 51, 0.4), from frame "Milestone_Aug24", node 5163-5.
HEADER_TINTS = {4: ((201, 55, 51), 0.4)}


def render_header(header_no, photo_src, name, years, dest):
    """Draw the whole 650x625 header (at 2x) exactly as in Figma node 6366-553.

    Background (30% black overlay baked in), "Congratulations!" Lexend Bold 60/72
    -2% tracking, photo 274px + 11px #C33531 outer ring at top 136, name Lexend
    Bold 36/45, "for achieving N years / milestone at" Lexend Regular 36/45,
    white text with drop shadow 0 4 4 rgba(0,0,0,.25).
    """
    S = 2                                         # retina scale
    W, H = 650 * S, 625 * S
    bg = Image.open(ASSETS_DIR / f"header-{header_no}.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
    if header_no in HEADER_TINTS:
        # Figma stacks: image, then the tint, then 30% black. The asset already has
        # the 30% black baked in (asset = 0.7 * image), so
        # result = 0.7 * ((1 - a) * image + a * tint) = (1 - a) * asset + 0.7 * a * tint
        (r, g, b), a = HEADER_TINTS[header_no]
        tint = Image.new("RGB", (W, H), (round(0.7 * r), round(0.7 * g), round(0.7 * b)))
        bg = Image.blend(bg, tint, a)
    canvas = bg.convert("RGBA")

    # photo + ring, 296px overall
    D, ring = 296 * S, 11 * S
    ss = 4
    def disc(size, inset=0):
        m = Image.new("L", (size * ss, size * ss), 0)
        r = inset * ss
        ImageDraw.Draw(m).ellipse((r, r, size * ss - 1 - r, size * ss - 1 - r), fill=255)
        return m.resize((size, size), Image.LANCZOS)
    photo = square_photo(photo_src).resize((D, D), Image.LANCZOS).convert("RGBA")
    px, py = (W - D) // 2, 136 * S
    canvas.paste(Image.new("RGBA", (D, D), (0xC3, 0x35, 0x31, 255)), (px, py), disc(D))
    canvas.paste(photo, (px, py), disc(D, ring))

    bold = lambda size: ImageFont.truetype(str(FONT_BOLD), size * S)
    regular = lambda size: ImageFont.truetype(str(FONT_REGULAR), size * S)

    def fit(text, font_fn, size, max_w):
        while size > 20 and font_fn(size).getlength(text) > max_w * S:
            size -= 1
        return font_fn(size)

    # (text, font, centre-y of its 1x line box, tracking px)
    lines = [
        ("Congratulations!", bold(60), 50 + 36, -1.2),
        (name, fit(name, bold, 36, 600), 452 + 22.5, 0),
        (f"for achieving {years} years", regular(36), 515 + 22.5, 0),
        ("milestone at", regular(36), 515 + 45 + 22.5, 0),
    ]
    text_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td, sd = ImageDraw.Draw(text_layer), ImageDraw.Draw(shadow)
    for text, font, cy, track in lines:
        widths = [font.getlength(c) + track * S for c in text]
        x = (W - (sum(widths) - track * S)) / 2
        for c, w in zip(text, widths):
            td.text((x, cy * S), c, font=font, fill=(255, 255, 255, 255), anchor="lm")
            sd.text((x, cy * S + 4 * S), c, font=font, fill=(0, 0, 0, 64), anchor="lm")
            x += w
    shadow = shadow.filter(ImageFilter.GaussianBlur(2 * S))
    canvas = Image.alpha_composite(Image.alpha_composite(canvas, shadow), text_layer)
    canvas.convert("RGB").save(dest, quality=82, optimize=True, progressive=True)


def last_header_used(skip=None):
    found = []
    for f in EMAILER_ROOT.glob("[0-9][0-9][0-9][0-9]/*/*/index.html"):
        if skip is not None and f.resolve() == skip.resolve():
            continue
        m = MARKER.search(f.read_text(encoding="utf-8", errors="ignore"))
        if m:
            found.append((m.group(2), int(m.group(1))))
    return max(found)[1] if found else 0


def message_rows(messages, notes):
    """Figma: text 16/24 Lexend 400 #000, signature 16/24 Lexend 700 #C33531,
    10px between text and signature, 40px between messages, 75px before footer.
    Paragraphs inside one message are separated by one blank line (24px), per Shivam 2026-11-23."""
    font = "font-family:'Lexend', Arial, Helvetica, sans-serif; font-size:16px; line-height:24px; mso-line-height-rule:exactly;"
    rows = []
    for paras, sig in messages:
        text = "<br><br>".join(esc(tidy(p, notes)) for p in paras)
        rows.append(
            "          <tr>\n"
            f'            <td style="padding:0 20px 10px 20px; {font} font-weight:400; color:#000000;">{text}</td>\n'
            "          </tr>\n"
            "          <tr>\n"
            f'            <td style="padding:0 20px 40px 20px; {font} font-weight:700; color:#c33531;">{esc(tidy(sig, notes))}</td>\n'
            "          </tr>"
        )
    spacer = '          <tr><td height="35" style="height:35px; font-size:0; line-height:0;">&nbsp;</td></tr>\n'
    return "\n".join(rows) + "\n" + spacer


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if len(sys.argv) != 2:
        fail("usage: python build.py path/to/content.txt")
    content = Path(sys.argv[1]).resolve()
    meta, messages = parse(content)
    for key in ("name", "years", "photo"):
        if not meta.get(key):
            fail(f'"{key}:" is missing from the top of {content.name}')
    if not messages:
        fail("no message blocks found (separate them with a line containing only ---)")

    today = datetime.date.today()
    date = datetime.date.fromisoformat(meta["date"]) if meta.get("date") else today
    slug = meta.get("folder") or f'{meta["years"]}year-milestone-' + re.sub(r"[^a-z0-9]+", "-", meta["name"].lower()).strip("-")
    if not re.fullmatch(r"[a-z0-9][a-z0-9\-]*", slug):
        fail(f'folder "{slug}" must be lowercase letters, numbers and dashes only (no spaces)')
    months = "jan feb mar apr may jun jul aug sep oct nov dec".split()
    rel = f"{date.year}/{months[date.month - 1]}/{slug}"
    out_dir = EMAILER_ROOT / rel

    photo_src = (content.parent / meta["photo"]).resolve()
    if not photo_src.is_file():
        fail(f"photo not found: {photo_src}")

    hdr = meta.get("header", "auto").lower()
    existing = out_dir / "index.html"
    previous = MARKER.search(existing.read_text(encoding="utf-8")) if existing.is_file() else None
    if hdr in {"1", "2", "3", "4"}:
        header = int(hdr)
    elif previous:                      # rebuilding the same emailer keeps its header
        header = int(previous.group(1))
    else:                               # next one in the rotation
        header = (last_header_used(skip=existing) % 4) + 1

    notes = []
    page_url = f"{STAGING}/emailer/{rel}"
    live_url = f"{LIVE_BASE}/{rel}"   # same <year>/<mon>/<folder> path as the repo
    tokens = {
        "{{NAME}}": esc(meta["name"]),
        "{{YEARS}}": esc(meta["years"]),
        "{{TAGLINE}}": esc(meta.get("tagline") or DEFAULT_TAGLINE),
        "{{PREHEADER}}": esc(meta.get("preheader") or f'Celebrating {meta["name"]}’s {meta["years"]} years at Nasscom'),
        "{{HEADER_IMG}}": f"{page_url}/images/header.jpg?v={datetime.datetime.now():%Y%m%d%H%M}",
        "{{HEADER_COLOR}}": HEADER_COLORS[header],
        "{{ASSETS}}": ASSETS_URL,
        "{{MESSAGES}}": message_rows(messages, notes),
    }
    page = (HERE / "template.html").read_text(encoding="utf-8")
    for k, v in tokens.items():
        page = page.replace(k, v)
    if "{{" in page:
        fail("template still has an unfilled {{TOKEN}}")
    stamp = datetime.datetime.now().replace(microsecond=0).isoformat()
    page = page.replace("<body", f"<!-- anniversary-template header:{header} built:{stamp} -->\n<body", 1)

    # Live copy for the client's server: same HTML, nasscom.in URLs.
    live_page = re.sub(r"header\.jpg\?v=\d+", "header.jpg", page)
    live_page = live_page.replace(ASSETS_URL, LIVE_ASSETS_URL).replace(page_url, live_url)
    if STAGING in live_page:
        fail("a staging URL is left in the live version")

    (out_dir / "images").mkdir(parents=True, exist_ok=True)
    for old in (out_dir / "images").glob("*-circle.png"):   # from the older template
        old.unlink()
    render_header(header, photo_src, meta["name"], meta["years"], out_dir / "images" / "header.jpg")
    (out_dir / "index.html").write_text(page, encoding="utf-8", newline="\n")
    live_dir = out_dir / "live"
    (live_dir / "images").mkdir(parents=True, exist_ok=True)
    (live_dir / "images" / "header.jpg").write_bytes((out_dir / "images" / "header.jpg").read_bytes())
    (live_dir / "index.html").write_text(live_page, encoding="utf-8", newline="\n")

    size_kb = len(page.encode()) / 1024
    print(f"Built   emailer/{rel}/index.html  ({size_kb:.0f} KB, header-{header}, {len(messages)} messages)")
    print(f"Staging {page_url}/index.html  (live after you push)")
    print(f"Live    emailer/{rel}/live/  -> upload by FTP to  {live_url}/")
    if size_kb > 95:
        print("WARNING: over ~100 KB, Gmail will clip the email. Shorten the messages.")
    if notes:
        print("Spacing fixed in the copy:")
        print("\n".join(notes))


if __name__ == "__main__":
    main()
