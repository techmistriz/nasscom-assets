"""Renders the hero and the VISIT button from live HTML into images (needs node + Playwright).

Run after changing the hero text, hero.jpg or the button, then run build.py:
    python3 render_assets.py && python3 build.py
"""
import importlib.util
import os
import subprocess
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(HERE, "build.py"))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

page = os.path.join(tempfile.gettempdir(), "ntlf2027-render.html")
with open(page, "w") as f:
    f.write(b.build("file://" + HERE, baked=False))

js = r"""
const {chromium} = require('playwright');
(async () => {
  const [page, outHero, outBtn] = process.argv.slice(1);
  const br = await chromium.launch();
  const p = await br.newPage({viewport: {width: 700, height: 900}, deviceScaleFactor: 2});
  await p.goto('file://' + page);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  await p.locator('td.hero').screenshot({path: outHero});
  await p.locator('a', {hasText: 'VISIT NTLF 2027'}).screenshot({path: outBtn, omitBackground: false});
  await br.close();
})();
"""
tmp_hero = os.path.join(tempfile.gettempdir(), "ntlf-hero.png")
tmp_btn = os.path.join(tempfile.gettempdir(), "ntlf-btn.png")
subprocess.run(["node", "-e", js, page, tmp_hero, tmp_btn], check=True)

hero = Image.open(tmp_hero).convert("RGB")
assert hero.size == (1300, 1676), hero.size
hero.save(os.path.join(HERE, "images", "hero-full.jpg"), quality=62, optimize=True, progressive=True)

btn = Image.open(tmp_btn).convert("RGB")
print("button", btn.size)
btn = btn.resize((614, 150), Image.LANCZOS).convert("RGBA")  # 307x75 at 2x
# Transparent outside the pill, so dark-mode backgrounds don't show a white box around it.
from PIL import ImageDraw
k = 4
mask = Image.new("L", (614 * k, 150 * k), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 614 * k - 1, 150 * k - 1], radius=75 * k, fill=255)
btn.putalpha(mask.resize((614, 150), Image.LANCZOS))
btn.save(os.path.join(HERE, "images", "btn-visit.png"), optimize=True)
for n in ("hero-full.jpg", "btn-visit.png"):
    print(n, os.path.getsize(os.path.join(HERE, "images", n)) // 1024, "KB")
