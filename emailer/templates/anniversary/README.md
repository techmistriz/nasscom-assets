# Anniversary emailer template

One universal template for every nasscom work-anniversary emailer. It follows the client's Figma design ("Nasscom Website Design_Client" > Emailer > "Milestone 5_Nov24", node 6366-553).

## Figma spec (650px frame)

| Element | Font | Size / line height | Weight | Colour |
|---|---|---|---|---|
| Congratulations! | Lexend | 60 / 72px, letter-spacing -2% | 700 | #FFFFFF, drop shadow 0 4 4 #000 25% |
| Name | Lexend | 36 / 45px | 700 | #FFFFFF, same shadow |
| for achieving N years milestone at | Lexend | 36 / 45px | 400 | #FFFFFF, same shadow |
| Tagline | Lexend | 30 / 37.5px | 400 | #000000 |
| Message text | Lexend | 16 / 24px | 400 | #000000 |
| Signature | Lexend | 16 / 24px | 700 | #C33531 |
| www.nasscom.in | Lexend | 20 / 30px | 700 | #FFFFFF |

Layout: the header is 650×625 with a 30% black overlay. The photo is 274px with an 11px #C33531 outer ring (296px overall) at top 136. The red logo is 300×44 at top 657, and a 1px black divider (610px) sits at 734. Messages start at 850, with one blank line (24px) between paragraphs of a message, 10px between text and signature, and 40px between messages. The footer is 650×257 in #C33531. At desktop width the template matches these positions to the pixel (checked in Chromium).

You don't copy an old folder and edit the HTML any more. You write a small text file with the content, then run one command to generate the HTML.

## Folders

```
emailer/
  assets/anniversary/        shared images, uploaded once (header-1..4.jpg, logos, social icons)
  templates/anniversary/     template.html, build.py, this README
  2026/12/<emailer-name>/    one folder per emailer: content.txt, images/<photo>, index.html (generated)
```

New emailers always go in `emailer/<year>/<month>/<emailer-name>/`, with a two-digit month number (`01` to `12`) and no spaces in the name. Older emailers such as `2026/nov/` stay where they are, because their sent emails load images from those paths.

## Making a new anniversary emailer

1. Create the folder, for example `emailer/2026/12/10year-milestone-firstname-lastname/`.
2. Put the person's photo in `images/` inside it. Use a square photo of at least 500×500 px, cropped around the face and shoulders, saved as a JPG. The script draws the whole header (background, "Congratulations!", the round photo with its red ring, name and years) into one image, `images/header.jpg`, using the Lexend font files in `fonts/`.
3. Create `content.txt` next to it. Copy the text from the client's Word doc into it (format below).
4. From the repo root, run:
   ```
   python emailer/templates/anniversary/build.py emailer/2026/12/10year-milestone-firstname-lastname/content.txt
   ```
   This writes `index.html` in that folder and prints the staging URL.
5. Commit and push. Check the staging URL, then send a test email to a Gmail and an Outlook address before the real send.

To change anything later, edit `content.txt` and run the command again. Don't edit `index.html` by hand.

## After client approval: uploading to nasscom.in

Each build also writes a `live/` folder next to `index.html`. It holds the same emailer with every URL switched from staging to the client's server:

| | Staging (`index.html`) | Live (`live/index.html`) |
|---|---|---|
| Shared images | `https://nasscom.demoserver.co.in/emailer/assets/anniversary/` | `https://nasscom.in/sites/default/files/uploads/mailers/assets/anniversary/` |
| This emailer's images | `https://nasscom.demoserver.co.in/emailer/<year>/<month>/<folder>/images/` | `https://nasscom.in/sites/default/files/uploads/mailers/<year>/<folder>/images/` |

To go live:

1. **Once only:** upload `nasscom-logo-red.png`, `nasscom-logo-white.png` and the four `icon-*.png` files from `emailer/assets/anniversary/` by FTP to `.../uploads/mailers/assets/anniversary/`. The `header-*.jpg` backgrounds don't need uploading, because they're already drawn into each emailer's header.
2. **Per emailer:** upload the contents of `live/` (`index.html` and `images/header.jpg`) to `.../uploads/mailers/<year>/<folder>/`, for example `.../uploads/mailers/2026/5year-milestone-raghukumar/`.
3. Open `https://nasscom.in/sites/default/files/uploads/mailers/<year>/<folder>/index.html` and check that every image loads before sending.

The base URLs are `LIVE_BASE` / `LIVE_ASSETS_URL` at the top of `build.py`.

## content.txt format

```
name: Raghu Kumar P A V
years: 5
photo: images/raghu-kumar.jpg
header: auto
---
First paragraph of the first message.

Second paragraph of the same message.

- Srikanth Srinivasan
---
Next person's message.

- Dr. Chetan Samant
```

- The top part holds the settings. Each message block starts after a line containing only `---`.
- Leave a blank line between paragraphs.
- The last line of each block starts with `- ` and is the signature (shown in red).
- Lines starting with `#` at the top are comments and are ignored.

Optional settings:

| key | default | what it does |
|---|---|---|
| `header` | `auto` | `auto` uses the next background in the 1 → 2 → 3 → 4 rotation, based on the last anniversary emailer built under `emailer/<year>/`. Rebuilding an emailer keeps its own header. Set `1`–`4` to force one. |
| `folder` | `<years>year-milestone-<name>` | Folder name used in the URL. |
| `date` | today | Picks the `<year>/<month>` folder (format `2026-11-23`). |
| `tagline` | A heartfelt thank you for all you do | Line under the logo. |
| `preheader` | Celebrating <name>'s <years> years at nasscom | Grey preview text shown next to the subject in the inbox. |

The script also fixes common spacing slips from the Word doc, such as `years , Over` becoming `years, Over`, and lists what it changed.

## Why it's built this way (email-client safety)

- **Absolute image URLs** (`https://nasscom.demoserver.co.in/...`) so the images still load when the HTML is pasted into a mail tool. The `live/` copy uses the client's nasscom.in URLs (see above).
- **Header is one image.** Outlook (classic, new and Mac) and composers that copy and paste HTML drop CSS and VML background images, so the background, title, photo, name and years are drawn into one JPG. It looks the same everywhere. The alt text carries the same words, for clients that block images.
- **Fixed 600px layout** with an Outlook wrapper, plus one mobile media query (smaller heading and photo below 620px).
- **Images** have `width`/`height` attributes so Outlook doesn't show them at their full size.
- **Lexend font** for clients that support web fonts, falling back to Arial (forced in Outlook).
- **No unused images** in each folder. Shared images are stored once in `assets/anniversary/`.

- **Divider** is a `border-top` on the tagline cell. A 1px spacer cell rendered as a thick bar in Outlook.
- **www.nasscom.in link** sets colour and `text-decoration:none` on both the `<a>` and an inner `<span>`, because Outlook otherwise shows its default blue underline.
- **Spacing** uses table-cell padding, not margins, because classic Outlook's margin support is buggy.

### Outlook versions

| Client | Engine | What it gets |
|---|---|---|
| Classic Outlook 2016 / 2019 / 2021 / 365 on Windows | Microsoft Word | The header image, a fixed 650px width and Arial for live text. No media queries (desktop only). |
| New Outlook for Windows, Outlook.com, Outlook on the web | Web (same as Outlook.com) | Full CSS: Lexend (falling back to Arial) and the mobile layout. |
| Outlook for Mac, iOS and Android | WebKit-based | Full CSS and the mobile layout. |

A static check with `doiuse-email` (caniemail data) shows no unsupported feature without a fallback. This still isn't a substitute for a real test send. Before each send, email it to a classic Outlook and a new Outlook mailbox, or run it through Litmus or Email on Acid.

## Requirements

Python 3.8 or newer, plus Pillow for the round photo. On Windows, install Python from python.org and tick "Add to PATH", then run once:

```
python -m pip install pillow
```
