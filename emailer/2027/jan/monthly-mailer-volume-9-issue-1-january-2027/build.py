"""Government Policy and Engagement Monthly Mailer.
Reads content.md, compresses source/ images and writes index.html (staging image
URLs) plus live/ (nasscom.in URLs, ready for FTP). Run: python3 build.py

content.md: '# ' section banner, '## Tag | Title' story, '### ' sub-heading,
'- ' bullet, '![alt](file)' image from source/, **bold**, [text](url).
Text before the first '# ' is the intro line and the inbox preview text."""
import html, os, re, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = os.path.basename(HERE)
MONTH, ISSUE = "January 2027", "Volume 9, Issue 1"
TITLE = "Government Policy and Engagement Monthly Mailer"
STAGING = "https://nasscom-assets.demoserver.co.in/emailer/2027/jan/%s/" % NAME
LIVE = "https://nasscom.in/sites/default/files/uploads/mailers/2027/%s/" % NAME
RED = "#c33531"
WIDTH, INNER = 600, 560
BANNERS = {  # section heading: (image, alt)
    "In Focus": ("In-focus-main.jpg", "In Focus"),
    "Policy Submissions and Representations": ("Submissions-representations.jpg", "Submissions &amp; Representations"),
    "Dialogue and Discussion": ("Dialogue-discussion.jpg", "Dialogue and Discussion"),
    "Call for Inputs": ("Call-for-inputs.jpg", "Call for Inputs"),
}
SOCIAL = [
    ("https://www.youtube.com/NasscomVideos", "mdi_youtube.png", "YouTube"),
    ("https://www.instagram.com/nasscom_in/", "ri_instagram-fill.png", "Instagram"),
    ("https://www.linkedin.com/company/nasscom-india/", "mdi_linkedin.png", "LinkedIn"),
    ("https://www.facebook.com/nasscomOfficial/", "fe_facebook.png", "Facebook"),
]
FONT = "font-family:Lexend,Arial,Helvetica,sans-serif;"
BODY = FONT + "font-size:14px;line-height:21px;color:#000000;"
HEAD = FONT + "font-size:18px;line-height:27px;font-weight:500;color:#000000;"


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
               r'<a href="\2" target="_blank" style="color:#000000;text-decoration:underline;">\1</a>', t)
    return t.encode("ascii", "xmlcharrefreplace").decode()


def row(style, inner, attrs=""):
    return '<tr><td %sstyle="%s">%s</td></tr>' % (attrs, style, inner)


def image(name, alt):
    # No height attribute: the Outlook iPhone app keeps it and stretches the image.
    return ('<img src="{BASE}images/%s" width="%d" alt="%s" border="0" style="display:block;width:100%%;'
            'max-width:%dpx;height:auto;border:0;%s">' % (name, INNER, alt, INNER, BODY))


def compress():
    out = os.path.join(HERE, "images")
    for f in sorted(os.listdir(os.path.join(HERE, "source"))):
        im = Image.open(os.path.join(HERE, "source", f)).convert("RGB")
        w = min(im.width, INNER * 2)
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, f), "JPEG", quality=80, optimize=True, progressive=True)


def bullets(items):
    # Table rows, because classic Outlook ignores list indents.
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + "".join(
        '<tr><td width="20" valign="top" align="center" style="%s">&bull;</td><td valign="top" '
        'style="%spadding:0 0 6px 4px;">%s</td></tr>' % (BODY, BODY, inline(i)) for i in items) + "</table>")


def content():
    intro, body = open(os.path.join(HERE, "content.md"), encoding="utf-8").read().split("\n# ", 1)
    rows, items, first, after_banner = [], [], True, False

    def flush():
        if items:
            rows.append(row("padding:4px 20px;", bullets(items)))
            items.clear()

    rows.append(row(BODY + "padding:24px 20px 0 20px;", inline(intro.strip())))
    for block in [b.strip() for b in ("# " + body).split("\n\n") if b.strip()]:
        if block.startswith("- "):
            items.append(block[2:])
            continue
        flush()
        if block.startswith("# "):
            img, alt = BANNERS[block[2:]]
            if not first:
                rows.append(row("padding:30px 20px 10px 20px;", '<table role="presentation" width="100%" '
                    'cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #999999;'
                    'font-size:0;line-height:0;">&nbsp;</td></tr></table>'))
            rows.append(row("padding:20px;", image(img, alt)))
            first, after_banner = False, True
            continue
        if block.startswith("## "):
            tag, title = block[3:].split(" | ", 1)
            rows.append(row(HEAD + "padding:%dpx 20px 10px 20px;" % (10 if after_banner else 30),
                '<span style="font-weight:700;color:%s;">%s |</span> %s' % (RED, inline(tag), inline(title))))
        elif block.startswith("### "):
            rows.append(row(BODY + "font-weight:700;padding:10px 20px 6px 20px;", inline(block[4:])))
        elif block.startswith("!["):
            alt, f = re.fullmatch(r"!\[(.*)\]\((.*)\)", block).groups()
            rows.append(row("padding:10px 20px;", image(f, html.escape(alt))))
        else:
            rows.append(row(BODY + "padding:10px 20px;", inline(block)))
        after_banner = False
    flush()
    return intro.strip(), "\n".join(rows)


def page(intro, rows):
    social = "".join('<td style="padding:0 7px;"><a href="%s" target="_blank"><img src="{BASE}images/%s" width="35" '
                     'alt="%s" border="0" style="display:block;width:35px;height:auto;border:0;color:#ffffff;"></a></td>'
                     % s for s in SOCIAL)
    return f"""<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>Nasscom {TITLE} | {MONTH}</title>
<!--[if mso]>
<xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml>
<style>td, a, span, b {{ font-family: Arial, Helvetica, sans-serif !important; }}</style>
<![endif]-->
<!--[if !mso]><!-->
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;700&display=swap" rel="stylesheet">
<!--<![endif]-->
<style>
body {{ margin:0; padding:0; -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
table {{ border-collapse:collapse; mso-table-lspace:0pt; mso-table-rspace:0pt; }}
td {{ mso-line-height-rule:exactly; }}
img {{ -ms-interpolation-mode:bicubic; }}
</style>
</head>
<body style="margin:0;padding:0;background-color:#f4f4f4;">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;overflow:hidden;mso-hide:all;">{inline(intro)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f4f4"><tr><td align="center">
<!--[if mso]><table role="presentation" width="{WIDTH}" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td><![endif]-->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%;max-width:{WIDTH}px;background-color:#ffffff;">
<tr><td align="center" style="{BODY}padding:6px 20px;"><a href="{{BASE}}index.html" target="_blank" style="color:{RED};text-decoration:underline;">Click here to view full email</a></td></tr>
<tr><td align="center" bgcolor="{RED}" style="padding:30px 20px 0 20px;"><img src="{{BASE}}images/Nasscom-Logo.png" width="300" alt="Nasscom" border="0" style="display:block;width:300px;max-width:100%;height:auto;border:0;{FONT}font-size:28px;color:#ffffff;"></td></tr>
<tr><td align="center" bgcolor="{RED}" style="{FONT}font-size:20px;line-height:30px;font-weight:700;color:#ffffff;padding:20px 20px 30px 20px;">{TITLE}</td></tr>
<tr><td bgcolor="#ebebeb" style="padding:10px 20px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td align="left" style="{HEAD}font-size:17px;color:{RED};">{MONTH}</td><td align="right" style="{HEAD}font-size:17px;color:{RED};">{ISSUE}</td></tr></table></td></tr>
{rows}
<tr><td style="font-size:0;line-height:30px;height:30px;">&nbsp;</td></tr>
<tr><td align="center" bgcolor="{RED}" style="padding:50px 20px 25px 20px;"><img src="{{BASE}}images/Nasscom-Logo.png" width="300" alt="Nasscom" border="0" style="display:block;width:300px;max-width:100%;height:auto;border:0;{FONT}font-size:28px;color:#ffffff;"></td></tr>
<tr><td align="center" bgcolor="{RED}" style="padding:0 20px 20px 20px;"><a href="https://nasscom.in/" target="_blank" style="{FONT}font-size:20px;line-height:30px;font-weight:700;color:#ffffff;text-decoration:none;">www.nasscom.in</a></td></tr>
<tr><td align="center" bgcolor="{RED}" style="padding:0 0 30px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>{social}</tr></table></td></tr>
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>
"""


if __name__ == "__main__":
    compress()
    doc = page(*content())
    live = os.path.join(HERE, "live")
    shutil.rmtree(live, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, "images"), os.path.join(live, "images"))
    for folder, base in ((HERE, STAGING), (live, LIVE)):
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(doc.replace("{BASE}", base))
    print("index.html %.1f KB (Gmail clips above 102 KB)" % (len(doc) / 1024))
