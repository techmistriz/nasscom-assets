#!/usr/bin/env python3
"""Builds the NTLF 2027 emailer (index.html for staging, live/index.html for nasscom.in).

Figma: "Nasscom Website Design_Client" > Emailer > "NTLF Emailer 2_8Dec26" (node 19812-7313), 650 x 6120.
Sponsor section follows the earlier emailer/ntlf-emailer-6 layout (logo boxes with a grey border).

Edit the data below and run:  python3 emailer/2026/dec/ntlf2027/build.py
Don't edit index.html by hand.
"""
import html
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = "ntlf2027"
STAGING_URL = "https://nasscom-assets.demoserver.co.in/emailer/2026/dec/ntlf2027"
LIVE_URL = "https://nasscom.in/sites/default/files/uploads/mailers/2026/ntlf2027"
VERSION = "20261210"  # bump when an image changes, so mail clients don't show a cached copy

REGISTER_URL = "https://www.nasscom.in/ntlf/"
SITE_URL = "https://www.nasscom.in/ntlf/"

# ---- Figma tokens -------------------------------------------------------
PURPLE = "#2C0851"      # dark sections, headings
PINK = "#FADDE3"        # frame background
MAGENTA = "#AC1CB5"     # topic titles
RED = "#C33531"         # Nasscom Red: buttons, footer
CREAM = "#EFEBE2"       # footer text and logo
BLACK = "#000000"
WHITE = "#FFFFFF"
FONT = "'Objektiv Mk1', 'Lexend', Arial, Helvetica, sans-serif"
LABEL_FONT = "'Lexend', Arial, Helvetica, sans-serif"   # sponsor labels are Lexend in Figma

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
    ("Guy Peri", "McCormick"),
    ("Dr. Florian Schattenmann", "Cargill"),
    ("Tom Corridon", "Bridgestone Americas"),
    ("Brian Hopkins", "Forrester"),
    ("Urbasi Sinha", "Raman Research Institute"),
    ("Prof. Pranam Chatterjee", "University of Pennsylvania"),
    ("Robert Grigg", "Idox"),
    ("Mine Dedekoca", "Happy Work Studio"),
    ("Prof. Mohanbir Sawhney", "Northwestern University"),
]

# Sponsors, from emailer/ntlf-emailer-6. ("heading", title, [logos]) puts one title over rows of
# three logos; ("labels", [(label, logo), ...]) puts its own label over each logo in one row.
def L(img, name, url):
    return (img, name, url)

SPONSORS = [
    ("heading", "State Partner", [L("maharashtra_logo_new.jpg", "Government of Maharashtra", "https://maharashtra.gov.in/")]),
    ("heading", "Global Engineering Partner", [L("Quest-Global.jpg", "Quest Global", "https://www.questglobal.com/")]),
    ("labels", [
        ("Technology Transformation Partner", L("Capgemini_Logo.jpg", "Capgemini", "https://www.capgemini.com/in-en/")),
        ("Enterprise AI Builder Partner", L("cognizant.jpg", "Cognizant", "https://www.cognizant.com/in/en")),
        ("Intelligence Partner", L("wipro_color_logo.jpg", "Wipro", "https://www.wipro.com/")),
    ]),
    ("heading", "Platinum Sponsors", [
        L("aws_logo.jpg", "AWS", "https://aws.amazon.com/"),
        L("coforge_n.jpg", "Coforge", "https://www.coforge.com/"),
        L("financial_times.jpg", "Financial Times", "https://www.ft.com/"),
        L("hcltech.jpg", "HCLTech", "https://www.hcltech.com/"),
        L("maitri.jpg", "MAITRI", "https://maitri.maharashtra.gov.in/"),
        L("midc_logo.jpg", "MIDC", "https://www.midcindia.org/"),
    ]),
    ("heading", "Gold Sponsors", [
        L("Acc_Logo.jpg", "Accenture", "https://www.accenture.com/in-en"),
        L("c5i_logo.jpg", "C5i", "https://www.c5i.ai/"),
        L("checkmarx_n.jpg", "Checkmarx", "https://checkmarx.com/"),
        L("ey_logo_new.jpg", "EY", "https://www.ey.com/en_in"),
        L("fidelity_green.jpg", "Fidelity", "https://jobs.fidelity.com/in"),
        L("Fractal.jpg", "Fractal", "https://fractal.ai/"),
        L("incedo-logo.jpg", "Incedo", "https://www.incedoinc.com/"),
        L("Infosys-n.jpg", "Infosys", "https://www.infosys.com/"),
        L("leah_logo.jpg", "Leah", "https://leahai.com/"),
        L("ltm_logo.jpg", "LTIMindtree", "https://www.ltimindtree.com/"),
        L("microsoft_n.jpg", "Microsoft", "https://www.microsoft.com/en-in"),
        L("ProHance.jpg", "ProHance", "https://www.prohance.ai/"),
        L("pwc_logo_new.jpg", "PwC", "https://www.pwc.in/"),
        L("sap_logo.jpg", "SAP", "https://www.sap.com/india/index.html"),
        L("tcs_n.jpg", "TCS", "https://www.tcs.com/"),
        L("tredence_logo.jpg", "Tredence", "https://www.tredence.com/"),
        L("uber_business.jpg", "Uber for Business", "https://www.uber.com/in/en/business/"),
    ]),
    ("heading", "Silver Sponsors", [
        L("FloCareerlogo.jpg", "FloCareer", "https://flocareer.com/"),
        L("kpmg_logo.jpg", "KPMG", "https://kpmg.com/in/en.html"),
        L("kytes_logo.jpg", "Kytes", "https://www.kytes.com/"),
    ]),
    ("labels", [
        ("Skilling Partner", L("future_skills.jpg", "FutureSkills Prime", "https://www.futureskillsprime.in/")),
        ("Badge &amp; Lanyard Sponsor", L("Mindspace.jpg", "Mindspace REIT", "https://www.mindspaceindia.com/")),
        ("Speakers&#8217; Lounge Sponsor", L("ProHance.jpg", "ProHance", "https://www.prohance.ai/")),
    ]),
    ("labels", [
        ("Workshop Sponsor", L("Prismforce.jpg", "Prismforce", "https://prismforce.com/")),
        ("Volunteer Dress Sponsor", L("wissen_technology.jpg", "Wissen Technology", "https://www.wissen.com/")),
        ("Speakers&#8217; Gift Sponsor", L("acxiom.jpg", "Acxiom Technologies", "https://acxtech.co.in/")),
    ]),
    ("labels", [
        ("Dinner Sponsor", L("slasscom.jpg", "SLASSCOM", "https://slasscom.lk/")),
        ("Notepad Sponsor", L("adani_airports.jpg", "Adani Airports", "https://www.adani.com/")),
        ("Mobile App Partner", L("chkdin-n.jpg", "Chkdin", "https://chkdin.com/")),
    ]),
    ("labels", [
        ("Event Engagement Partner", L("premagic.jpg", "Premagic", "https://premagic.com/")),
        ("Connectivity Partner", L("spherebox_n.jpg", "Spherebox", "https://spherebox.in/")),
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


def build(base):
    o = []
    a = o.append

    # ===== HERO 650 x 838: background image with 30% #0A0A0A overlay (baked into hero.jpg) =====
    hero_bg = img("hero.jpg", base)
    a(f"""
          <!-- ===== HERO 650x838 ===== -->
          <tr>
            <td background="{hero_bg}" bgcolor="{PURPLE}" valign="top" class="hero" style="background-color:{PURPLE}; background-image:url('{hero_bg}'); background-size:cover; background-position:center top; background-repeat:no-repeat;">
              <!--[if gte mso 9]>
              <v:rect xmlns:v="urn:schemas-microsoft-com:vml" fill="true" stroke="false" style="width:650px;height:838px;">
                <v:fill type="frame" src="{hero_bg}" color="{PURPLE}" />
                <v:textbox inset="0,0,0,0">
              <![endif]-->
              <div>
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td align="center" style="padding:95px 20px 0 20px; font-size:0; line-height:0;">
                    <a href="https://nasscom.in/" target="_blank"><img src="{img('nasscom-logo-white.png', base)}" width="285" height="42" alt="Nasscom" style="display:block; width:285px; height:auto; border:0; color:{WHITE}; font-family:Arial, Helvetica, sans-serif; font-size:24px;"></a>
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
                  {text_td("Every edition of the Nasscom Technology and Leadership Forum (NTLF) is built around the questions that matter most to the technology industry. For the 35th edition, those questions are shaped by one theme: <strong>The AI Edge: Intelligence. Trust. Agency.</strong><br><br>The flagship forum will bring 1600+ CEOs, CXOs, business leaders, policymakers, investors, entrepreneurs, and technology leaders from across industries.", 20, 30, 500, WHITE, "0", align="left", cls="body20")}
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== TOPICS on #FADDE3 =====
    a(f"""
          <!-- ===== A FIRST LOOK AT THE CONVERSATIONS, #FADDE3 ===== -->
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:20px 20px 34px 20px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("A First Look at<br>the Conversations", 36, 45, 700, PURPLE, "0 0 20px 0", cls="h2")}
                </tr>""")
    for i in range(0, len(TOPICS), 2):
        pad_top = "0" if i == 0 else "40px"
        a(f"""
                <tr>
                  <td style="padding:{pad_top} 0 0 0;" class="row">
                    <!--[if mso]><table role="presentation" width="610" cellpadding="0" cellspacing="0" border="0"><tr><td width="295" valign="top"><![endif]-->""")
        for j, (src, title, desc) in enumerate(TOPICS[i:i + 2]):
            if j == 1:
                a("""
                    <!--[if mso]></td><td width="20" style="font-size:0; line-height:0;">&nbsp;</td><td width="295" valign="top"><![endif]-->""")
            a(f"""
                    <div class="col2" style="display:inline-block; width:295px; vertical-align:top;{' margin-left:16px;' if j == 1 else ''}">
                      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                        <tr>
                          <td style="padding:0 0 16px 0; font-size:0; line-height:0;"><img class="fluid" src="{img('topics/' + src, base)}" width="295" height="200" alt="" style="display:block; width:295px; height:auto; border:0;"></td>
                        </tr>
                        <tr>
                          {text_td(title, 16, 24, 700, MAGENTA, "0 0 8px 0", align="left")}
                        </tr>
                        <tr>
                          {text_td(desc, 16, 24, 400, BLACK, "0", align="left")}
                        </tr>
                      </table>
                    </div>""")
        a("""
                    <!--[if mso]></td></tr></table><![endif]-->
                  </td>
                </tr>""")
    a(f"""
                <tr>
                  {text_td("Across the main stage, parallel stages, CXO roundtables, live debates and demos, and masterclasses.", 20, 30, 700, PURPLE, "20px 0 0 0", cls="body20")}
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
                a("""
                        <td width="20" class="gap" style="width:20px; font-size:0; line-height:0;">&nbsp;</td>""")
            a(f"""
                        <td width="190" valign="top" class="col3" style="width:190px; padding:0 0 30px 0;">
                          <img class="fluid" src="{img('speakers/' + slug(name) + '.jpg', base)}" width="190" height="190" alt="{html.escape(name)}" style="display:block; width:190px; height:auto; border:0; border-radius:10px; background-color:#CBD2E0;">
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
              <a href="{REGISTER_URL}" target="_blank"><img class="fluid" src="{img('early-bird.jpg', base)}" width="647" height="240" alt="Early Bird Offer. Open to all forward-thinking leaders. Register now" style="display:block; width:647px; height:auto; border:0; color:{PURPLE}; font-family:Arial, Helvetica, sans-serif; font-size:24px; font-weight:bold;"></a>
            </td>
          </tr>
          <tr>
            <td bgcolor="{PINK}" style="background-color:{PINK}; padding:20px 54px 40px 55px;" class="pad">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  {text_td("Register now to secure our best available rates and join the leaders shaping the future of AI, business, and innovation.", 18, 27, 700, BLACK, "0 0 20px 0")}
                </tr>
                <tr>
                  {text_td("Early Bird Offer ends on 15 December", 24, 36, 700, RED, "0 0 20px 0", cls="h3")}
                </tr>
                <tr>
                  {text_td(f'Coming as a team, or looking for special pricing for SMEs, startups, women leaders or foreign delegations? <span style="color:{RED};">Write to us at <a href="mailto:events@nasscom.in" style="color:{RED}; text-decoration:underline;">events@nasscom.in</a></span>', 20, 32, 400, BLACK, "0", cls="body20")}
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
        return (f'<td width="{width}" align="center" valign="bottom" class="col3" style="width:{width}px; padding:30px 0 10px 0; '
                f'font-family:{LABEL_FONT}; font-size:18px; line-height:23px; mso-line-height-rule:exactly; font-weight:500; color:{BLACK};">{text}</td>')

    def logo_td(logo, width):
        src, name, url = logo
        return (f'<td width="{width}" align="center" valign="top" class="col3" style="width:{width}px; padding:0 0 15px 0;">'
                f'<a href="{url}" target="_blank"><img class="fluid" src="{img("sponsors/" + src, base)}" width="178" height="119" alt="{name}" '
                f'style="display:block; width:178px; height:auto; border:1px solid #BDB8B8;"></a></td>')

    def gap():
        return '<td width="35" class="gap" style="width:35px; font-size:0; line-height:0;">&nbsp;</td>'

    def row_table(cells):
        """Centre 1-3 cells of 180px with 35px gaps."""
        inner = gap().join(cells)
        n = len(cells)
        width = n * 180 + (n - 1) * 35
        return (f'<table role="presentation" align="center" width="{width}" cellpadding="0" cellspacing="0" border="0" class="sp{n}" style="width:{width}px; margin:0 auto;">'
                f'<tr>{inner}</tr></table>')

    for group in SPONSORS:
        if group[0] == "heading":
            _, title, logos = group
            a(f"""
                <tr>
                  {text_td(title, 20, 30, 700, BLACK, "30px 0 10px 0")}
                </tr>""")
            for k in range(0, len(logos), 3):
                a(f"""
                <tr><td align="center">{row_table([logo_td(l, 180) for l in logos[k:k + 3]])}</td></tr>""")
        else:
            _, pairs = group
            a(f"""
                <tr><td align="center">{row_table([label_td(lbl, 180) for lbl, _ in pairs])}</td></tr>
                <tr><td align="center">{row_table([logo_td(l, 180) for _, l in pairs])}</td></tr>""")
    a(f"""
                <tr>
                  <td align="center" style="padding:35px 0 50px 0;">
                    {button("VISIT NTLF 2027", SITE_URL, 307, False)}
                  </td>
                </tr>
              </table>
            </td>
          </tr>""")

    # ===== SPOCs on #FADDE3 =====
    mail = lambda m: f'<a href="mailto:{m}" style="color:{BLACK}; text-decoration:underline;">{m}</a>'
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
        f'<td style="padding:0 {0 if k == len(SOCIAL) - 1 else 12}px 0 0;" valign="middle"><a href="{url}" target="_blank">'
        f'<img src="{img(src, base)}" width="{size}" height="{size}" alt="{alt}" style="display:block; width:{size}px; height:{size}px; border:0;"></a></td>'
        for k, (src, alt, url, size) in enumerate(SOCIAL))
    a(f"""
          <!-- ===== FOOTER 650x201, #C33531 ===== -->
          <tr>
            <td bgcolor="{RED}" align="center" style="background-color:{RED}; padding:32px 22px 20px 22px;">
              <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td align="center" style="padding:0 0 30px 0; font-size:0; line-height:0;">
                    <a href="https://nasscom.in/" target="_blank"><img src="{img('nasscom-logo-cream.png', base)}" width="260" height="38" alt="Nasscom" style="display:block; width:260px; height:auto; border:0; color:{CREAM}; font-family:Arial, Helvetica, sans-serif; font-size:24px;"></a>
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
    .col2 {{ display: block !important; width: 100% !important; margin: 0 0 32px 0 !important; }}
    .row {{ padding-top: 0 !important; }}
    .col3 {{ width: 31% !important; }}
    .gap {{ width: 3.5% !important; }}
    .sp1, .sp2, .sp3 {{ width: 100% !important; }}
    .sp1 .col3 {{ width: 31% !important; }}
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
        <table role="presentation" class="container" width="650" cellpadding="0" cellspacing="0" border="0" bgcolor="{PINK}" style="width:650px; max-width:650px; background-color:{PINK};">{body}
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
    with open(os.path.join(live, "index.html"), "w") as f:
        f.write(build(LIVE_URL))
    missing = []
    for _, n in [(None, s[0]) for s in SPEAKERS]:
        if not os.path.exists(os.path.join(HERE, "images", "speakers", slug(n) + ".jpg")):
            missing.append("speakers/" + slug(n) + ".jpg")
    for t in TOPICS:
        if not os.path.exists(os.path.join(HERE, "images", "topics", t[0])):
            missing.append("topics/" + t[0])
    for f_ in ("hero.jpg", "early-bird.jpg"):
        if not os.path.exists(os.path.join(HERE, "images", f_)):
            missing.append(f_)
    print("Staging:", STAGING_URL + "/index.html")
    print("Live:   ", LIVE_URL + "/index.html")
    if missing:
        print("Missing images:", ", ".join(missing))


if __name__ == "__main__":
    main()
