"""Grade +  (Mali) + tagline, drawn in Chrome."""
import sys, io, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB'); W, H = im.size
html = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caprasimo&family=Hind+Madurai:wght@600&display=block"><style>body{margin:0;background:transparent}div{position:absolute;width:2400px;text-align:center;line-height:1.2;white-space:nowrap}</style>
<div style="top:130px;font-family:Caprasimo;font-size:310px;letter-spacing:-2px;color:#FFEFCB;text-shadow:0 10px 0 #7A3F16,0 22px 34px rgba(6,20,16,.6)">Filter Coffee</div><div style="top:504px;font-family:'Hind Madurai';font-weight:600;font-size:96px;letter-spacing:3px;color:#F4C877;text-shadow:0 5px 14px rgba(4,18,14,.7)">Sip by sip, fill your day.</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2400, 'height': 3000})
    pg.set_content(html, wait_until='networkidle'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    print(pg.evaluate("[document.fonts.check('400 216px \"Caprasimo\"'),document.fonts.size]"))
    t = np.asarray(Image.open(io.BytesIO(pg.screenshot(omit_background=True)))).astype('f4') / 255; b.close()
t = Image.fromarray((t * 255).astype('uint8'), 'RGBA').resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255
y, x = np.mgrid[0:H, 0:W]; q = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
a = a * (1 - (.32 * np.clip(q - .45, 0, 1) ** 1.4)[..., None]) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')); im.paste(t, (0, 0), t); im.save(out, dpi=(300, 300))
