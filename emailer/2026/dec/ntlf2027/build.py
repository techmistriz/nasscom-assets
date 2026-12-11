#!/usr/bin/env python3
"""Builds the NTLF 2027 emailer (index.html for staging, live/index.html for nasscom.in).

Figma: "Nasscom Website Design_Client" > Emailer > "NTLF Emailer 2_8Dec26" (node 19812-7313), 650 x 6120.
Sponsor list from nasscom.in/ntlf; layout follows emailer/ntlf-emailer-6 (logo boxes with a grey border).

Edit the data below and run:  python3 emailer/2026/dec/ntlf2027/build.py
Don't edit index.html by hand.
"""
import html
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = "ntlf2027"
STAGING_URL = "https://nasscom-assets.demoserver.co.in/emailer/2026/dec/ntlf2027"
LIVE_URL = "https://nasscom.in/sites/default/files/uploads/mailers/2026/ntlf2027"
VERSION = "2026121005"  # bump when an image changes, so mail clients don't show a cached copy

REGISTER_URL = "https://www.explara.com/e/ntlf2027"
SITE_URL = "https://nasscom.in/ntlf/"

# ---- Figma tokens -------------------------------------------------------
PURPLE = "#2C0851"      # dark sections, headings
PINK = "#FADDE3"        # frame background
MAGENTA = "#AC1CB5"     # topic titles
RED = "#C33531"         # Nasscom Red: buttons, footer
CREAM = "#EFEBE2"       # footer text and logo
BLACK = "#000000"
WHITE = "#FFFFFF"
# No quotes in font stacks or url(): some Outlook versions drop a whole declaration that has them.
FONT = "Arial, Helvetica, sans-serif"        # inline: what classic Windows Outlook uses
WEB_FONT = "Objektiv Mk1, Lexend, Arial, Helvetica, sans-serif"   # applied from <style> for clients that support it
LABEL_FONT = "Arial, Helvetica, sans-serif"   # inline; Lexend comes from <style> (.lbl)
WEB_LABEL_FONT = "Lexend, Arial, Helvetica, sans-serif"   # sponsor labels are Lexend in Figma

TOPICS = [
    ("topic-1.jpg", "The World, the Economy and the Enterprise",
     "How geopolitics, shifting trade and India&#8217;s growth story are changing the choices businesses make."),
    ("topic-2.jpg", "The Reinvention of India&#8217;s Tech Industry",
     "What India&#8217;s technology industry, and the businesses it serves, need to become now that AI is changing how talent is built, how companies grow and how work gets delivered."),
    ("topic-3.jpg", "The Company After AI",
     "Where AI is paying off, and how operating models, costs and global capability centres change when AI agents do more of the work."),
    ("topic-4.jpg", "Securing the Unsecure",
     "How leaders protect the trust of their customers, employees and investors when deepfakes, synthetic identities and autonomous AI systems make it harder to tell what is real and who is in control."),
    ("topic-5.jpg", "Human and AI",
     "How roles, careers and the way we lead change when humans and AI work side by side, and what it takes for humans to stay in charge of the decisions that matter most."),
    ("topic-6.jpg", "The Next Tech Frontier",
     "The science and deep tech, from new kinds of chips to programmable biology, that could change how industries work next."),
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

SPONSORS = [  # NTLF 2027 sponsors, from https://nasscom.in/ntlf/#sponsors
    ("labels", [
        ("Enterprise AI Partner", L("exl.jpg", "EXL", "https://www.exlservice.com/")),
        ("Engineering Intelligence Partner", L("ltts.jpg", "LTTS", "https://www.ltts.com/")),
    ]),
    ("heading", "Exclusive Partner", [
        L("cbre.jpg", "CBRE", "https://www.cbre.co.in/"),
        L("charles-schwab.jpg", "Charles Schwab", "https://www.schwab.com/"),
        L("cognizant.jpg", "Cognizant", "https://www.cognizant.com/in/en"),
    ]),
    ("heading", "Gold Sponsor", [
        L("hsbc.jpg", "HSBC", "https://www.hsbc.com/"),
        L("infosys.jpg", "Infosys", "https://www.infosys.com/"),
        L("ltm.jpg", "LTM", "https://www.ltm.com/"),
        L("netapp.jpg", "NetApp", "https://www.netapp.com/"),
    ]),
    ("heading", "Badge &amp; Lanyard Sponsor", [
        L("mindspace.jpg", "Mindspace REIT", "https://www.mindspaceindia.com/"),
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


def button(label, url, width, filled):
    """Pill button. Outlook (Word engine) gets a VML roundrect, everyone else a padded link."""
    h = 75
    arc = "77%"  # 57.85px radius on a 75px pill
    if filled:
        fill, stroke, border = WHITE, 'stroked="f"', "0"
        vml = f'<v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{url}" style="height:{h}px;v-text-anchor:middle;width:{width}px;" arcsize="{arc}" {stroke} fillcolor="{fill}">'
        bg = f"background-color:{WHITE};"
    else:
        vml = f'<v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{url}" style="height:{h}px;v-text-anchor:middle;width:{width}px;" arcsize="{arc}" strokecolor="{RED}" strokeweight="2px" fillcolor="{WHITE}">'
        border = f"2px solid {RED}"
        bg = f"background-color:{WHITE};"
    pad_v = 24 if filled else 22  # 2px border on the outline button
    return f"""<!--[if mso]>
{vml}<w:anchorlock/><center style="color:{RED}; font-family:Arial, Helvetica, sans-serif; font-size:18px; font-weight:bold;">{label}</center></v:roundrect>
<![endif]--><!--[if !mso]><!-- --><a href="{url}" target="_blank" style="display:inline-block; {bg} border:{border}; border-radius:58px; width:{width - 2 * 46 - (0 if filled else 4)}px; padding:{pad_v}px 46px; font-family:{FONT}; font-size:18px; line-height:27px; font-weight:700; color:{RED}; text-align:center; text-decoration:none; -webkit-text-size-adjust:none; mso-hide:all;">{label}</a><!--<![endif]-->"""


def button_img(src, label, url, width, h=75):
    return (f'<a href="{url}" target="_blank" style="text-decoration:none;"><img border="0" src="{img(src, base_holder[0])}" width="{width}" height="{h}" alt="{label}" '
            f'style="display:block; width:{width}px; max-width:100%; height:auto; border:0; color:{RED}; font-family:Arial, Helvetica, sans-serif; font-size:18px; font-weight:bold;"></a>')


base_holder = [""]


def build(base, baked=True):
    """baked=True (the email): hero and VISIT button are images, so they survive classic Outlook,
    forwarding and copy-paste. baked=False renders them as live HTML; render_assets.py screenshots
    that version to make images/hero-full.jpg and images/btn-visit.png."""
    base_holder[0] = base
    o = []
    a = o.append

    # ===== HERO 650 x 838: background image with 30% #0A0A0A overlay (baked into hero.jpg) =====
    hero_bg = img("hero.jpg", base)
    if baked:
        a(f"""
          <!-- ===== HERO 650x838 (one linked image; source markup in build(baked=False)) ===== -->
          <tr>
            <td bgcolor="{PURPLE}" align="center" style="background-color:{PURPLE}; font-size:0; line-height:0;">
              <a href="{REGISTER_URL}" target="_blank" style="text-decoration:none;"><img border="0" src="{img('hero-full.jpg', base)}" width="650" height="838" alt="Nasscom Technology &amp; Leadership Forum 2027. 24&#8211;25 February, Fairmont, Mumbai. The AI Edge: Intelligence. Trust. Agency. Register now" style="display:block; width:100%; max-width:650px; height:auto; border:0; color:{WHITE}; font-family:Arial, Helvetica, sans-serif; font-size:24px; line-height:36px; font-weight:bold;"></a>
            </td>
          </tr>""")
    else:
        a(f"""
          <!-- ===== HERO 650x838 ===== -->
          <tr>
            <td background="{hero_bg}" bgcolor="{PURPLE}" valign="top" class="hero" style="background-color:{PURPLE}; background-image:url({hero_bg}); background-size:cover; background-position:center top; background-repeat:no-repeat;">
              <!--[if gte mso 9]>
              <v:rect xmlns:v="urn:schemas-microsoft-com:vml" fill="true" stroke="false" style="width:650px;height:838px;">
                <v:fill type="frame" src="{hero_bg}" color="{PURPLE}" />
                <v:textbox inset="0,0,0,0">
              <![endif]-->
              <div>
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td align="center" style="padding:95px 20px 0 20px; font-size:0; line-height:0;">
                    <a href="https://nasscom.in/" target="_blank" style="text-decoration:none;"><img border="0" src="{img('nasscom-logo-white.png', base)}" width="285" height="42" alt="Nasscom" style="display:block; width:285px; height:auto; border:0; color:{WHITE}; font-family:Arial, Helvetica, sans-serif; font-size:24px;"></a>
                  </td>
                </tr>
                <tr>
                  {text_td("Nasscom Technology &amp;<br class='dbr'> Leadership Forum 2027", 48, 67, 700, WHITE, "120px 20px 16px 20px", extra=" letter-spacing:-0.96px;", cls="h1")}
                </tr>
                <tr>
                  {text_td("24&#8211;25 February&nbsp;&nbsp;|&nbsp;&nbsp;Fairmont, Mumbai", 24, 36, 500, WHITE, "0 20px 32px 20px", cls="h3")}
                </tr>
                <tr>
                  {text_td("The AI Edge:<br>Intelligence. Trust. Agency.", 36, 45, 700, WHITE, "0 20px 64px 20px", cls="h2")}
                </tr>
                <tr>
                  <td align="center" style="padding:0 20px 134px 20px;">
                    {button("REGISTER NOW", REGISTER_URL, 324, True)}
                  </td>
                </tr>
              </table>
              </div>
              <!--[if gte mso 9]>
                </v:textbox>
              </v:rect>
              <![endif]-->
            </td>
          </tr>""")

    # ===== INTRO on #2C0851 =====
    a(f"""
          <!-- ===== INTRO 650x351, #2C0851 ===== -->
          <tr>
            <td bgcolor="{PURPLE}" style="background-color:{PURPLE}; padding:44px 34px 40px 33px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Every edition of the Nasscom Technology and Leadership Forum (NTLF) is built around the questions that matter most to the technology industry. For the 35th edition, those questions are shaped by one theme: <strong style='font-family:"+FONT+"; font-weight:700;'>The AI Edge: Intelligence. Trust. Agency.</strong><br><br>The flagship forum will bring 1600+ CEOs, CXOs, business leaders, policymakers, investors, entrepreneurs, and technology leaders from across industries.", 20, 30, 500, WHITE, "0", align="left", cls="body20")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== TOPICS on #FADDE3 =====
    a(f"""
          <!-- ===== A FIRST LOOK AT THE CONVERSATIONS, #FADDE3 ===== -->
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:20px 10px 34px 10px;" class="padh">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("A First Look at<br>the Conversations", 36, 45, 700, PURPLE, "0 10px 20px 10px", cls="h2")}
                </tr>""")
    # Plain 2-column table (works in every Outlook); phones that read media queries stack the cells.
    for i in range(0, len(TOPICS), 2):
        a("""
                <tr>
                  <td style="padding:0;">
                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                      <tr>""")
        pb = "20px" if i + 2 >= len(TOPICS) else "40px"   # 40px between rows, 20px above the closing line
        for src, title, desc in TOPICS[i:i + 2]:
            a(f"""
                        <td width="50%" valign="top" class="col2" style="width:50%; padding:0 10px {pb} 10px;">
                          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                            <tr>
                              <td style="padding:0 0 16px 0; font-size:0; line-height:0;"><img border="0" class="fluid" src="{img('topics/' + src, base)}" width="295" height="200" alt="" style="display:block; width:100%; max-width:295px; height:auto; border:0;"></td>
                            </tr>
                            <tr>
                              {text_td(title, 16, 24, 700, MAGENTA, "0 0 8px 0", align="left")}
                            </tr>
                            <tr>
                              {text_td(desc, 16, 24, 400, BLACK, "0", align="left")}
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
                  {text_td("Across the main stage, parallel stages, CXO roundtables, live debates and demos, and masterclasses.", 20, 30, 700, PURPLE, "0 10px", cls="body20")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPEAKERS on #2C0851 =====
    a(f"""
          <!-- ===== MEET THE LEADERS, #2C0851 ===== -->
          <tr>
            <td bgcolor="{PURPLE}" style="background-color:{PURPLE}; padding:35px 20px 40px 20px;" class="pad">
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
                          <img border="0" src="{img('speakers/' + slug(name) + '.jpg', base)}" width="190" height="190" alt="{html.escape(name)}" style="display:block; width:100%; max-width:190px; height:auto; border:0; border-radius:10px; background-color:#CBD2E0;">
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

    # ===== EARLY BIRD on #FADDE3 =====
    a(f"""
          <!-- ===== EARLY BIRD, #FADDE3 ===== -->
          <tr>
            <td bgcolor="{PINK}" align="center" style="background-color:{PINK}; padding:20px 0 0 0; font-size:0; line-height:0;">
              <a href="{REGISTER_URL}" target="_blank" style="text-decoration:none;"><img border="0" class="fluid" src="{img('early-bird.png', base)}" width="647" height="240" alt="Early Bird Offer. Open to all forward-thinking leaders. Register now" style="display:block; width:100%; max-width:647px; height:auto; border:0; color:{PURPLE}; font-family:Arial, Helvetica, sans-serif; font-size:24px; font-weight:bold;"></a>
            </td>
          </tr>
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:20px 44px 40px 45px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Register now to secure our best available rates and join the<br class='dbr'> leaders shaping the future of AI, business, and innovation.", 18, 27, 700, BLACK, "0 0 20px 0")}
                </tr>
                <tr>
                  {text_td("Early Bird Offer ends on 1&zwnj;5 Dec&zwnj;ember", 24, 36, 700, RED, "0 10px 20px 10px", cls="h3")}
                </tr>
                <tr>
                  {text_td(f'Coming as a team, or looking for special pricing for SMEs, startups, women leaders or foreign delegations? <span style="color:{RED}; font-family:{FONT};">Write to us at <a href="mailto:events@nasscom.in" style="color:{RED}; font-family:{FONT}; text-decoration:none;"><span style="color:{RED}; font-family:{FONT}; text-decoration:underline;">events@nasscom.in</span></a></span>', 20, 32, 400, BLACK, "0 10px", cls="body20")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPONSORS on white =====
    a(f"""
          <!-- ===== SPONSORS, white (layout from ntlf-emailer-6) ===== -->
          <tr>
            <td bgcolor="{WHITE}" style="background-color:{WHITE}; padding:40px 20px 0 20px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Shoutout to Our Sponsors", 36, 45, 700, PURPLE, "0 0 10px 0", cls="h2")}
                </tr>""")

    def label_td(text, width):
        return (f'<td width="{width}" align="center" valign="bottom" class="lbl" style="width:{width}; padding:30px 0 10px 0; '
                f'font-family:{LABEL_FONT}; font-size:20px; line-height:30px; mso-line-height-rule:exactly; font-weight:500; color:{BLACK};">{text}</td>')

    def logo_td(logo, width):
        # The 1px #BDB8B8 frame is drawn into each logo image, since some Outlook versions drop CSS borders on images.
        src, name, url = logo
        return (f'<td width="{width}" align="center" valign="top" style="width:{width}; padding:0 0 15px 0;">'
                f'<a href="{url}" target="_blank" style="text-decoration:none;"><img border="0" src="{img("sponsors/" + src, base)}" width="178" height="119" alt="{name}" '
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
                  <td align="center" style="padding:35px 0 50px 0;">
                    {button_img("btn-visit.png", "VISIT NTLF 2027", SITE_URL, 307) if baked else button("VISIT NTLF 2027", SITE_URL, 307, False)}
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
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:40px 25px 40px 25px;" class="pad">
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
                  <td align="center" style="padding:0 0 30px 0; font-size:0; line-height:0;">
                    <a href="https://nasscom.in/" target="_blank" style="text-decoration:none;"><img border="0" src="{img('nasscom-logo-cream.png', base)}" width="260" height="38" alt="Nasscom" style="display:block; width:260px; height:auto; border:0; color:{CREAM}; font-family:Arial, Helvetica, sans-serif; font-size:24px;"></a>
                  </td>
                </tr>
                <tr>
                  {text_td("Connect with us on socials for the latest details and offers!", 20, 30, 700, CREAM, "0 0 20px 0", cls="body20")}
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
<title>Nasscom Technology &amp; Leadership Forum 2027</title>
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
    .hero {{ background-size: cover !important; }}
    .dbr {{ display: none !important; }}
    .h1 {{ font-size: 34px !important; line-height: 44px !important; padding-top: 70px !important; }}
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
<!-- Built by build.py from Figma "Nasscom Website Design_Client" > Emailer > "NTLF Emailer 2_8Dec26" (node 19812-7313), 650px frame. -->
<body id="body" style="margin:0; padding:0; background-color:#f4f4f4;">
  <div style="display:none; font-size:1px; line-height:1px; max-height:0; max-width:0; opacity:0; overflow:hidden; mso-hide:all;">The AI Edge: Intelligence. Trust. Agency. 24&#8211;25 February, Fairmont, Mumbai. Early Bird Offer ends on 15 December.&#8202;&#847;&zwnj;&nbsp;&#8202;&#847;&zwnj;&nbsp;&#8202;&#847;&zwnj;&nbsp;</div>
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
    for t in TOPICS:
        if not os.path.exists(os.path.join(HERE, "images", "topics", t[0])):
            missing.append("topics/" + t[0])
    for f_ in ("hero.jpg", "early-bird.png"):
        if not os.path.exists(os.path.join(HERE, "images", f_)):
            missing.append(f_)
    leftover = re.findall(r"\{[A-Z_]+\}", build(STAGING_URL))
    assert not leftover, f"unformatted placeholders in the HTML: {leftover}"
    print("Staging:", STAGING_URL + "/index.html")
    print("Live:   ", LIVE_URL + "/index.html")
    if missing:
        print("Missing images:", ", ".join(missing))


if __name__ == "__main__":
    main()
