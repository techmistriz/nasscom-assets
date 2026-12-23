#!/usr/bin/env python3
"""Builds the NTLF 2027 "Unscripted" emailer (index.html for staging, live/index.html for nasscom.in).

Figma: "Nasscom Website Design_Client" > Emailer > "NTLF Emailer 3-Updated_22Dec26" (node 19985-3040), 650 x 5589.
The hero, the session photos and the three buttons are cut from the 2x Figma export by slice_assets.py.
Speakers are the ones used in emailer/2026/dec/ntlf2027; sponsors are from Shivam's list (Figma has placeholders there).

Edit the data below and run:  python3 emailer/2026/dec/ntlf2027-unscripted/build.py
Don't edit index.html by hand.
"""
import html
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
STAGING_URL = "https://nasscom-assets.demoserver.co.in/emailer/2026/dec/ntlf2027-unscripted"
LIVE_URL = "https://nasscom.in/sites/default/files/uploads/mailers/2026/ntlf2027-unscripted"
VERSION = "2026122301"  # bump when an image changes, so mail clients don't show a cached copy

REGISTER_URL = "https://www.explara.com/e/ntlf2027"
SITE_URL = "https://nasscom.in/ntlf/"

# ---- Figma tokens -------------------------------------------------------
PURPLE = "#2C0851"      # dark sections, headings
PINK = "#FADDE3"        # frame background
MAGENTA = "#AC1CB5"     # topic titles
BLUE = "#192F78"        # "Join 1600+" section
RED = "#C33531"         # Nasscom Red: buttons, footer
CREAM = "#EFEBE2"       # footer text and logo
BLACK = "#000000"
WHITE = "#FFFFFF"
# No quotes in font stacks or url(): some Outlook versions drop a whole declaration that has them.
FONT = "Arial, Helvetica, sans-serif"        # inline: what classic Windows Outlook uses
WEB_FONT = "Objektiv Mk1, Lexend, Arial, Helvetica, sans-serif"   # applied from <style> for clients that support it
LABEL_FONT = "Arial, Helvetica, sans-serif"   # inline; Lexend comes from <style> (.lbl)
WEB_LABEL_FONT = "Lexend, Arial, Helvetica, sans-serif"   # sponsor labels are Lexend in Figma

SESSIONS = [  # (heading, padding under it, [(image, caption), ...])
    ("Inside NTLF Unscripted", 20, [
        ("debates.jpg", "Debates That Make You Pick a Side"),
        ("tech-in-action.jpg", "Tech-in-Action"),
    ]),
    ("Focused Conversations", 40, [
        ("masterclasses.jpg", "Masterclasses with Experts"),
        ("ask-me-anything.jpg", "Ask Me Anything"),
    ]),
]

SPEAKERS = [
    ("Gail Horwood", "Novartis US"),
    ("Avantika Daing", "Plum Alley Ventures"),
    ("Manish Choksi", "Asian Paints"),
    ("Mohit Joshi", "Tech Mahindra"),
    ("Dheeraj Pandey", "DevRev"),
    ("Richard Jardim", "CIBC"),
    ("Guy Peri", "McCormick &amp; Co."),
    ("Dr. Florian Schattenmann", "Cargill"),
    ("Tom Corridon", "Bridgestone Americas"),
    ("Brian Hopkins", "Forrester"),
    ("Urbasi Sinha", "Raman Research Institute"),
    ("Prof. Pranam Chatterjee", "University of Pennsylvania"),
    ("Robert Grigg", "Idox"),
    ("Mine Dedekoca", "Happy Work Studio"),
    ("Prof. Mohanbir Sawhney", "Kellogg School of Management"),
]
# Shown alphabetically by first name; titles (Dr., Prof.) are ignored when sorting.
SPEAKERS.sort(key=lambda s: s[0].replace("Dr. ", "").replace("Prof. ", "").lower())

# Sponsors, from emailer/ntlf-emailer-6. ("heading", title, [logos]) puts one title over rows of
# three logos; ("labels", [(label, logo), ...]) puts its own label over each logo in one row.
def L(img, name, url):
    return (img, name, url)

SPONSORS = [  # Shivam's list of 23 Dec 2026: one ("labels", ...) entry is one row
    ("labels", [
        ("Enterprise AI Partner", L("exl.jpg", "EXL", "https://www.exlservice.com/")),
        ("Engineering Intelligence Partner", L("ltts.jpg", "LTTS", "https://www.ltts.com/")),
    ]),
    ("labels", [
        ("Exclusive Partner", L("capgemini.jpg", "Capgemini", "https://www.capgemini.com/in-en/")),
        ("Real Estate Partner", L("cbre.jpg", "CBRE", "https://www.cbre.co.in/")),
        ("Exclusive Partner", L("charles-schwab.jpg", "Charles Schwab", "https://www.schwab.com/")),
    ]),
    ("labels", [
        ("Exclusive Partner", L("cognizant.jpg", "Cognizant", "https://www.cognizant.com/in/en")),
    ]),
    ("heading", "Platinum Sponsor", [
        L("hcltech.jpg", "HCLTech", "https://www.hcltech.com/"),
    ]),
    ("heading", "Gold Sponsors", [
        L("accenture.jpg", "Accenture", "https://www.accenture.com/in-en"),
        L("arise.jpg", "Arise", "https://www.arise.com/"),
        L("ey.jpg", "EY", "https://www.ey.com/en_in"),
        L("hsbc.jpg", "HSBC", "https://www.hsbc.com/"),
        L("infosys.jpg", "Infosys", "https://www.infosys.com/"),
        L("ltm.jpg", "LTM", "https://www.ltm.com/"),
        L("netapp.jpg", "NetApp", "https://www.netapp.com/"),
    ]),
    ("heading", "Silver Sponsors", [
        L("c5i.jpg", "C5i", "https://www.c5i.ai/"),
        L("hgs.jpg", "HGS", "https://hgs.cx/"),
    ]),
    ("labels", [
        ("Badge &amp; Lanyard Sponsor", L("mindspace.jpg", "Mindspace REIT", "https://www.mindspaceindia.com/")),
        ("Day 0 Dinner Sponsor - 23rd Feb", L("coursera.jpg", "Udemy Business from Coursera", "https://www.coursera.org/")),
        ("Roundtable Sponsor", L("procomer.jpg", "PROCOMER", "https://procomer.com/")),
    ]),
]

SOCIAL = [  # Figma sizes, 12px apart
    ("prime_twitter.png", "X", "https://x.com/nasscom", 29),
    ("mdi_linkedin.png", "LinkedIn", "https://www.linkedin.com/company/nasscom-india/", 39),
    ("fe_facebook.png", "Facebook", "https://www.facebook.com/nasscomOfficial/", 35),
    ("ri_instagram-fill.png", "Instagram", "https://www.instagram.com/nasscom_in/", 36),
    ("mdi_youtube.png", "YouTube", "https://www.youtube.com/NasscomVideos", 40),
]


def slug(name):
    s = name.lower().replace("dr. ", "").replace("prof. ", "")
    return "".join(c if c.isalnum() else "-" for c in s).strip("-")


def img(src, base):
    return f"{base}/images/{src}?v={VERSION}"


def text_td(text, size, lh, weight, color, pad="0", align="center", extra="", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<td{c} align="{align}" style="padding:{pad}; font-family:{FONT}; font-size:{size}px; '
            f'line-height:{lh}px; mso-line-height-rule:exactly; font-weight:{weight}; color:{color};{extra}">'
            f'{text}</td>')


def button_img(src, label, url, width, color, h=75):
    """Buttons are images: classic Outlook draws neither CSS gradients nor rounded corners."""
    return (f'<a href="{url}" target="_blank" style="text-decoration:none;"><img border="0" src="{img(src, base_holder[0])}" width="{width}" alt="{label}" '
            f'style="display:block; width:{width}px; max-width:100%; height:auto; border:0; color:{color}; font-family:Arial, Helvetica, sans-serif; font-size:18px; font-weight:bold;"></a>')


base_holder = [""]


def build(base):
    base_holder[0] = base
    o = []
    a = o.append

    # ===== HERO 650 x 838 =====
    a(f"""
          <!-- ===== HERO 650x838 (one linked image) ===== -->
          <tr>
            <td bgcolor="{PURPLE}" align="center" style="background-color:{PURPLE}; font-size:0; line-height:0;">
              <a href="{REGISTER_URL}" target="_blank" style="text-decoration:none;"><img border="0" src="{img('hero-full.jpg', base)}" width="650" alt="Nasscom Technology &amp; Leadership Forum 2027. 24&#8211;25 Feb, Fairmont, Mumbai. The AI Edge: Intelligence. Trust. Agency. Register now" style="display:block; width:100%; max-width:650px; height:auto; border:0; color:{WHITE}; font-family:Arial, Helvetica, sans-serif; font-size:24px; line-height:36px; font-weight:bold;"></a>
            </td>
          </tr>""")

    # ===== INTRO on #2C0851 =====
    a(f"""
          <!-- ===== INTRO 650x334, #2C0851 ===== -->
          <tr>
            <td bgcolor="{PURPLE}" style="background-color:{PURPLE}; padding:44px 33px 59px 34px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Expect ideas to be challenged in spirited debates, technology to come alive through live demos, and experts to share insights in exclusive masterclasses. Bring your questions to the Ask Me Anything sessions. There&#8217;s more than one way to experience NTLF.<br><br>Here is a first look at NTLF Unscripted.", 22, 33, 500, WHITE, "0", align="left", cls="body22")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SESSIONS on #FADDE3 =====
    a(f"""
          <!-- ===== INSIDE NTLF UNSCRIPTED, #FADDE3 ===== -->
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:60px 10px 67px 10px;" class="padh">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">""")
    for n, (title, gap, cells) in enumerate(SESSIONS):
        a(f"""
                <tr>
                  {text_td(title, 36, 45, 700, PURPLE, f"0 10px {gap}px 10px", cls="h2")}
                </tr>
                <tr>
                  <td style="padding:0;">
                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                      <tr>""")
        pb = 20 if n == len(SESSIONS) - 1 else 40
        # Plain 2-column table (works in every Outlook); phones that read media queries stack the cells.
        for src, caption in cells:
            a(f"""
                        <td width="50%" valign="top" class="col2" style="width:50%; padding:0 10px {pb}px 10px;">
                          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                            <tr>
                              <td style="padding:0 0 16px 0; font-size:0; line-height:0;"><img border="0" class="fluid" src="{img('sessions/' + src, base)}" width="295" alt="" style="display:block; width:100%; max-width:295px; height:auto; border:0;"></td>
                            </tr>
                            <tr>
                              {text_td(caption, 16, 24, 700, MAGENTA)}
                            </tr>
                          </table>
                        </td>""")
        a("""
                      </tr>
                    </table>
                  </td>
                </tr>""")
    a(f"""
                <tr>
                  {text_td("Debates, live demos and time with the experts are only the start. For more such off-beat sessions, register for NTLF and be in the room.", 20, 30, 700, PURPLE, "0 44px 20px 45px", cls="body20 tight")}
                </tr>
                <tr>
                  <td align="center">{button_img("btn-register-for-ntlf.png", "REGISTER FOR NTLF", REGISTER_URL, 324, RED)}</td>
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPEAKERS on #2C0851 =====
    a(f"""
          <!-- ===== MEET THE LEADERS, #2C0851 ===== -->
          <tr>
            <td bgcolor="{PURPLE}" style="background-color:{PURPLE}; padding:42px 20px 27px 20px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Meet the Leaders<br>Joining Us in Mumbai", 36, 45, 700, WHITE, "0 0 30px 0", cls="h2")}
                </tr>
                <tr>
                  <td>
                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">""")
    for i in range(0, len(SPEAKERS), 3):
        row = SPEAKERS[i:i + 3]
        a("""
                      <tr>""")
        for j, (name, org) in enumerate(row):
            if j:
                a(f"""
                        <td width="3.27%" bgcolor="{PURPLE}" style="width:3.27%; background-color:{PURPLE}; font-size:0; line-height:0;">&nbsp;</td>""")
            a(f"""
                        <td width="31.15%" valign="top" style="width:31.15%; padding:0 0 30px 0;">
                          <img border="0" src="{img('speakers/' + slug(name) + '.jpg', base)}" width="190" alt="{html.escape(name)}" style="display:block; width:100%; max-width:190px; height:auto; border:0; border-radius:10px; background-color:#CBD2E0;">
                          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                            <tr>{text_td(name, 12, 18, 700, WHITE, "16px 0 3px 0")}</tr>
                            <tr>{text_td(org, 12, 18, 400, WHITE, "0")}</tr>
                          </table>
                        </td>""")
        a("""
                      </tr>""")
    a(f"""
                    </table>
                  </td>
                </tr>
                <tr>
                  {text_td("And many more!<br>Watch this space for more updates.", 24, 36, 700, WHITE, "0", cls="h3")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== JOIN 1600+ on #192F78 =====
    a(f"""
          <!-- ===== JOIN 1600+, 650x481, #192F78 ===== -->
          <tr>
            <td bgcolor="{BLUE}" style="background-color:{BLUE}; padding:37px 54px 57px 55px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Join 1600+ CEOs, CXOs, business leaders, policymakers, investors, entrepreneurs and technology leaders from across industries.", 30, 38, 700, WHITE, "0 0 32px 0", cls="h30")}
                </tr>
                <tr>
                  <td align="center" style="padding:0 0 32px 0;">{button_img("btn-register-now.png", "REGISTER NOW", REGISTER_URL, 324, WHITE)}</td>
                </tr>
                <tr>
                  {text_td(f'Coming as a team, or looking for special pricing for SMEs, startups, women leaders or foreign delegations?<br>Write to us at <a href="mailto:events@nasscom.in" style="color:{WHITE}; font-family:{FONT}; text-decoration:none;"><span style="color:{WHITE}; font-family:{FONT}; text-decoration:underline;">events@nasscom.in</span></a>', 20, 32, 400, WHITE, "0", cls="body20")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPONSORS on white =====
    a(f"""
          <!-- ===== SPONSORS, white (Shivam: always white; Figma shows pink with a red divider below) ===== -->
          <tr>
            <td bgcolor="{WHITE}" style="background-color:{WHITE}; padding:40px 20px 0 20px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Our Sponsors", 36, 45, 700, PURPLE, "0", cls="h2")}
                </tr>""")

    def label_td(text, width):
        return (f'<td width="{width}" align="center" valign="bottom" class="lbl" style="width:{width}; padding:30px 0 10px 0; '
                f'font-family:{LABEL_FONT}; font-size:20px; line-height:30px; mso-line-height-rule:exactly; font-weight:500; color:{BLACK};">{text}</td>')

    def logo_td(logo, width):
        # The 1px #BDB8B8 frame is drawn into each logo image, since some Outlook versions drop CSS borders on images.
        src, name, url = logo
        return (f'<td width="{width}" align="center" valign="top" style="width:{width}; padding:0 0 15px 0;">'
                f'<a href="{url}" target="_blank" style="text-decoration:none;"><img border="0" src="{img("sponsors/" + src, base)}" width="178" alt="{name}" '
                f'style="display:block; width:100%; max-width:178px; height:auto; border:0;"></a></td>')


    def row_table(make, items):
        """1-3 cells laid out on the 3-column grid, centred; fluid so it fits phones without media queries."""
        n = len(items)
        c, g = "29.51%", "5.74%"   # 180px cells, 35px gaps of the 610px row
        gap = f'<td width="{g}" style="width:{g}; font-size:0; line-height:0;">&nbsp;</td>'
        inner = gap.join(make(x, c) for x in items)
        side = (100 - n * 29.51 - (n - 1) * 5.74) / 2
        pad = f'<td width="{side:.2f}%" style="width:{side:.2f}%; font-size:0; line-height:0;">&nbsp;</td>' if n < 3 else ""
        return (f'<table role="presentation" align="center" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;">'
                f'<tr>{pad}{inner}{pad}</tr></table>')

    for group in SPONSORS:
        if group[0] == "heading":
            _, title, logos = group
            a(f"""
                <tr>
                  <td align="center" class="lbl" style="padding:30px 0 10px 0; font-family:{LABEL_FONT}; font-size:20px; line-height:30px; mso-line-height-rule:exactly; font-weight:500; color:{BLACK};">{title}</td>
                </tr>""")
            for k in range(0, len(logos), 3):
                a(f"""
                <tr><td align="center">{row_table(logo_td, logos[k:k + 3])}</td></tr>""")
        else:
            _, pairs = group
            a(f"""
                <tr><td align="center">{row_table(label_td, [lbl for lbl, _ in pairs])}</td></tr>
                <tr><td align="center">{row_table(logo_td, [l for _, l in pairs])}</td></tr>""")
    a(f"""
                <tr>
                  <td align="center" style="padding:25px 0 50px 0;">
                    {button_img("btn-visit.png", "VISIT NTLF 2027", SITE_URL, 307, RED)}
                  </td>
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPOCs on #FADDE3 =====
    # Underline sits on an inner span in the text colour: Outlook draws its own blue underline on <a>.
    mail = lambda m: f'<a href="mailto:{m}" style="color:{BLACK}; font-family:{FONT}; text-decoration:none;"><span style="color:{BLACK}; font-family:{FONT}; text-decoration:underline;">{m}</span></a>'
    a(f"""
          <!-- ===== SPOCs, #FADDE3 ===== -->
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:50px 25px 49px 25px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Please reach out to the<br>respective SPOCs at", 36, 45, 700, BLACK, "0 0 13px 0", cls="h2")}
                </tr>
                <tr>
                  {text_td(f"{mail('speakers@nasscom.in')} (Speaker Nomination)<br>{mail('sponsor@nasscom.in')} (Sponsorship Opportunities)<br>{mail('events@nasscom.in')} (For participation related queries)", 20, 42, 700, BLACK, "0", cls="spoc")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== FOOTER 650x201, #C33531 =====
    icons = "".join(
        f'<td style="padding:0 {0 if k == len(SOCIAL) - 1 else 12}px 0 0;" valign="middle"><a href="{url}" target="_blank" style="text-decoration:none;">'
        f'<img border="0" src="{img(src, base)}" width="{size}" height="{size}" alt="{alt}" style="display:block; width:{size}px; height:{size}px; border:0;"></a></td>'
        for k, (src, alt, url, size) in enumerate(SOCIAL))
    a(f"""
          <!-- ===== FOOTER 650x201, #C33531 ===== -->
          <tr>
            <td bgcolor="{RED}" align="center" style="background-color:{RED}; padding:32px 22px 20px 22px;">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td align="center" style="padding:0 0 25px 0; font-size:0; line-height:0;">
                    <a href="https://nasscom.in/" target="_blank" style="text-decoration:none;"><img border="0" src="{img('nasscom-logo-cream.png', base)}" width="260" alt="Nasscom" style="display:block; width:260px; height:auto; border:0; color:{CREAM}; font-family:Arial, Helvetica, sans-serif; font-size:24px;"></a>
                  </td>
                </tr>
                <tr>
                  {text_td("Connect with us on socials for the latest details and offers!", 20, 30, 700, CREAM, "0 0 16px 0", cls="body20")}
                </tr>
                <tr>
                  <td align="center">
                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>{icons}</tr></table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>""")
    body = "".join(o)

    return f"""<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<title>Inside NTLF Unscripted | Nasscom Technology &amp; Leadership Forum 2027</title>
<!--[if mso]>
<noscript><xml><o:OfficeDocumentSettings><o:AllowPNG/><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>
<style>td, p, a, span, center {{ font-family: Arial, Helvetica, sans-serif !important; }}</style>
<![endif]-->
<!--[if !mso]><!-->
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  @font-face {{ font-family: Objektiv Mk1; font-weight: 400; font-style: normal; src: url('{base}/fonts/ObjektivMk1_Regular.ttf?v={VERSION}') format('truetype'); }}
  @font-face {{ font-family: Objektiv Mk1; font-weight: 500; font-style: normal; src: url('{base}/fonts/ObjektivMk1_Medium.ttf?v={VERSION}') format('truetype'); }}
  td, a, span, strong {{ font-family: {WEB_FONT} !important; }}
  .lbl {{ font-family: {WEB_LABEL_FONT} !important; }}
  @font-face {{ font-family: Objektiv Mk1; font-weight: 700; font-style: normal; src: url('{base}/fonts/ObjektivMk1_Bold.ttf?v={VERSION}') format('truetype'); }}
</style>
<!--<![endif]-->
<style>
  body {{ margin: 0; padding: 0; width: 100% !important; -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }}
  table {{ border-collapse: collapse; mso-table-lspace: 0pt; mso-table-rspace: 0pt; }}
  img {{ border: 0; outline: none; text-decoration: none; -ms-interpolation-mode: bicubic; }}
  a[x-apple-data-detectors] {{ color: inherit !important; text-decoration: none !important; }}
  u + #body a {{ color: inherit; text-decoration: none; }}
  @media only screen and (max-width: 649px) {{
    .container {{ width: 100% !important; }}
    .fluid {{ width: 100% !important; max-width: 100% !important; height: auto !important; }}
    .pad {{ padding-left: 20px !important; padding-right: 20px !important; }}
    .tight {{ padding-left: 10px !important; padding-right: 10px !important; }}
    .body22 {{ font-size: 18px !important; line-height: 27px !important; }}
    .h30 {{ font-size: 24px !important; line-height: 31px !important; }}
    .h2 {{ font-size: 28px !important; line-height: 35px !important; }}
    .h3 {{ font-size: 20px !important; line-height: 30px !important; }}
    .body20 {{ font-size: 17px !important; line-height: 26px !important; }}
    .spoc {{ font-size: 15px !important; line-height: 30px !important; }}
    .padh {{ padding-left: 10px !important; padding-right: 10px !important; }}
    .col2 {{ display: block !important; width: 100% !important; box-sizing: border-box; padding-bottom: 32px !important; }}
    .lbl {{ font-size: 16px !important; line-height: 22px !important; }}
  }}
</style>
</head>
<!-- Built by build.py from Figma "Nasscom Website Design_Client" > Emailer > "NTLF Emailer 3-Updated_22Dec26" (node 19985-3040), 650px frame. -->
<body id="body" style="margin:0; padding:0; background-color:#f4f4f4;">
  <div style="display:none; font-size:1px; line-height:1px; max-height:0; max-width:0; opacity:0; overflow:hidden; mso-hide:all;">Debates, live demos, masterclasses and Ask Me Anything sessions. 24&#8211;25 Feb, Fairmont, Mumbai.&#8202;&#847;&zwnj;&nbsp;&#8202;&#847;&zwnj;&nbsp;&#8202;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#f4f4f4" style="background-color:#f4f4f4;">
    <tr>
      <td align="center" style="padding:0;">
        <!--[if mso]><table role="presentation" width="650" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td><![endif]-->
        <table role="presentation" class="container" width="650" cellpadding="0" cellspacing="0" border="0" bgcolor="{PINK}" style="width:100%; max-width:650px; background-color:{PINK};">{body}
        </table>
        <!--[if mso]></td></tr></table><![endif]-->
      </td>
    </tr>
  </table>
</body>
</html>
"""


def main():
    with open(os.path.join(HERE, "index.html"), "w") as f:
        f.write(build(STAGING_URL))
    live = os.path.join(HERE, "live")
    if os.path.isdir(live):
        shutil.rmtree(live)
    shutil.copytree(os.path.join(HERE, "images"), os.path.join(live, "images"))
    shutil.copytree(os.path.join(HERE, "fonts"), os.path.join(live, "fonts"))
    with open(os.path.join(live, "index.html"), "w") as f:
        f.write(build(LIVE_URL))
    missing = []
    for _, n in [(None, s[0]) for s in SPEAKERS]:
        if not os.path.exists(os.path.join(HERE, "images", "speakers", slug(n) + ".jpg")):
            missing.append("speakers/" + slug(n) + ".jpg")
    for g in SPONSORS:
        logos = g[2] if g[0] == "heading" else [l for _, l in g[1]]
        for l in logos:
            if not os.path.exists(os.path.join(HERE, "images", "sponsors", l[0])):
                missing.append("sponsors/" + l[0])
    singles = ["sessions/" + c[0] for s in SESSIONS for c in s[2]]
    singles += ["hero-full.jpg", "btn-register-for-ntlf.png", "btn-register-now.png", "btn-visit.png"]
    missing += [n for n in singles if not os.path.exists(os.path.join(HERE, "images", n))]
    leftover = re.findall(r"\{[A-Z_]+\}", build(STAGING_URL))
    assert not leftover, f"unformatted placeholders in the HTML: {leftover}"
    print("Staging:", STAGING_URL + "/index.html")
    print("Live:   ", LIVE_URL + "/index.html")
    if missing:
        print("Missing images:", ", ".join(missing))


if __name__ == "__main__":
    main()
